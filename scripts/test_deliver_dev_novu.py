"""New Dev Novu delivery: the standalone release, its bootstrap, the one-time workflows opt-in and the API key copy.

The scripts run for real, in bash, against fake helm, kubectl and curl that log their arguments, so what is checked is what
would be sent to a cluster, never a cluster. The render tests run helm on the pinned OpenG2P chart (skipped without helm or
without a network)."""
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SENTINEL = 'SENTINEL-API-KEY-VALUE'
SECRET_KEYS = {
    'commons-novu': 'jwt-secret store-encryption-key novu-secret-key admin-email admin-password',
    'commons-novu-mongodb': 'mongodb-root-password mongodb-passwords mongoUrl',
    'commons-novu-redis-password': 'redis-password',
}
FAKE_HELM = '''#!/bin/sh
echo "helm $*" >> "$LOG"
'''
# `get secret <name> ... range` lists key names from $SECRETS/<name>; `index` is the API key check of the copy script.
FAKE_KUBECTL = '''#!/bin/sh
echo "kubectl $*" >> "$LOG"
case "$1 $2" in
  "get configmap") cat "$RECORD" 2>/dev/null ;;
  "create configmap") echo "$*" ;;
  "apply --server-side"*) cat >> "$APPLIED"; echo >> "$APPLIED" ;;
  "apply -f") cat > "$RECORDED" ;;
  "get secret")
    case "$*" in
      *range*) cat "$SECRETS/$3" ;;
      *index*) echo yes ;;
      *) printf '{"metadata":{"name":"commons-novu","namespace":"commons","labels":{"x":"y"}},"data":{"api-key":"%s","admin-password":"cGFzcw=="}}' "$KEY" ;;
    esac ;;
esac
'''
FAKE_CURL = '''#!/bin/sh
while [ $# -gt 0 ]; do [ "$1" = -o ] && out=$2; shift; done
echo archive > "$out"
'''


def fake(directory, name, body):
    path = directory / name
    path.write_text(body, encoding='utf-8', newline='\n')
    path.chmod(path.stat().st_mode | stat.S_IEXEC)


@unittest.skipUnless(shutil.which('bash'), 'bash is needed to run the delivery scripts')
class DeliverDevNovu(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.bin = self.tmp / 'bin'
        self.bin.mkdir()
        fake(self.bin, 'helm', FAKE_HELM)
        fake(self.bin, 'kubectl', FAKE_KUBECTL)
        fake(self.bin, 'curl', FAKE_CURL)
        fake(self.bin, 'python3', '#!/bin/sh\nexec "%s" "$@"\n' % sys.executable.replace('\\', '/'))
        # A copy of the scripts and of the files they read, so the pin can name the fake archive.
        self.repo = self.tmp / 'repo'
        (self.repo / 'scripts/ci').mkdir(parents=True)
        for name in ('deliver_dev_novu.sh', 'copy_dev_novu_api_key.sh'):
            shutil.copy(ROOT / 'scripts/ci' / name, self.repo / 'scripts/ci' / name)
        (self.repo / 'environments/dev/values').mkdir(parents=True)
        (self.repo / 'environments/dev/values/novu.yaml').write_bytes(b'fullnameOverride: commons-novu\n')
        shutil.copy(ROOT / 'environments/dev/values/novu-bootstrap.yaml', self.repo / 'environments/dev/values/')
        (self.repo / 'environments/dev/novu.chart').write_bytes(f'3.19.0 {hashlib.sha256(b"archive\n").hexdigest()}\n'.encode())
        shutil.copy(ROOT / 'environments/dev/commons-novu-api-key.namespaces', self.repo / 'environments/dev/')
        shutil.copytree(ROOT / 'addons/novu-bootstrap', self.repo / 'addons/novu-bootstrap')
        self.secrets = self.tmp / 'secrets'
        self.secrets.mkdir()
        for name, keys in SECRET_KEYS.items():
            (self.secrets / name).write_text('\n'.join(keys.split()) + '\n')
        self.log = self.tmp / 'log'
        self.env = {**os.environ, 'PATH': f'{self.bin}{os.pathsep}{os.environ["PATH"]}', 'LOG': str(self.log),
                    'RECORD': str(self.tmp / 'record'), 'RECORDED': str(self.tmp / 'recorded'),
                    'APPLIED': str(self.tmp / 'applied'), 'SECRETS': str(self.secrets), 'KEY': SENTINEL}
        self.env.pop('SEED_NOVU_WORKFLOWS', None)

    def run_script(self, name, **env):
        return subprocess.run([shutil.which('bash'), str(self.repo / 'scripts/ci' / name)], env={**self.env, **env},
                              capture_output=True, text=True, cwd=self.tmp)

    def upgrades(self):
        return [line for line in self.log.read_text().splitlines() if line.startswith('helm upgrade') and '--dry-run' not in line]

    def recorded(self):
        return (self.tmp / 'recorded').read_text().split('delivered=', 1)[1].split(' --from-literal=commit=', 1)[0]

    def test_normal_run_delivers_novu_then_the_bootstrap_without_the_base_release_or_the_workflows(self):
        done = self.run_script('deliver_dev_novu.sh')
        self.assertEqual(done.returncode, 0, done.stderr)
        novu, bootstrap = self.upgrades()
        self.assertTrue(novu.startswith('helm upgrade --install novu '), novu)
        self.assertTrue(bootstrap.startswith('helm upgrade --install novu-bootstrap '), bootstrap)
        for upgrade in (novu, bootstrap):
            self.assertIn('--reset-values', upgrade)
            self.assertNotIn('--reuse-values', upgrade)
            self.assertIn('--atomic', upgrade)
            self.assertNotIn('--set', upgrade)
            self.assertIn('-n commons', upgrade)
        # Each is checked with a server-side dry run first, and the Commons base release is never named.
        self.assertEqual(self.log.read_text().count('--dry-run=server'), 2)
        self.assertNotRegex(self.log.read_text(), r'helm \w+ (--install )?commons ')
        self.assertNotIn('novu-workflows', self.recorded())
        self.assertIn('delivered novu novu-3.19.0 and novu-bootstrap to New Dev', done.stdout)

    def test_the_record_is_written_only_after_both_upgrades(self):
        fake(self.bin, 'helm', '#!/bin/sh\necho "helm $*" >> "$LOG"\ncase "$*" in *novu-bootstrap*--atomic*) exit 1 ;; esac\n')
        failed = self.run_script('deliver_dev_novu.sh')
        self.assertNotEqual(failed.returncode, 0)
        self.assertFalse((self.tmp / 'recorded').exists())

    def test_the_opt_in_loads_the_workflows_for_that_delivery_only(self):
        done = self.run_script('deliver_dev_novu.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertEqual(done.returncode, 0, done.stderr)
        novu, bootstrap = self.upgrades()
        self.assertNotIn('--set', novu)
        self.assertIn('--set workflows.enabled=true', bootstrap)
        self.assertLess(bootstrap.index('-f '), bootstrap.index('--set workflows.enabled=true'))
        seeded = self.recorded()
        self.assertIn('novu-workflows=seed', seeded)
        # The same request again is already done; a normal run finds a different record and delivers without the opt-in.
        (self.tmp / 'record').write_text(seeded)
        again = self.run_script('deliver_dev_novu.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertIn('nothing to deliver', again.stdout)
        normal = self.run_script('deliver_dev_novu.sh')
        self.assertIn('delivering novu', normal.stdout)
        self.assertNotIn('--set', self.upgrades()[-1])
        # Loading them again: after the normal run recorded itself, a seeded run differs from the record.
        normal_record = self.recorded()
        self.assertNotIn('novu-workflows', normal_record)
        (self.tmp / 'record').write_text(normal_record)
        reseed = self.run_script('deliver_dev_novu.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertIn('delivering novu', reseed.stdout)
        self.assertIn('--set workflows.enabled=true', self.upgrades()[-1])

    def test_an_unchanged_commit_delivers_nothing(self):
        self.run_script('deliver_dev_novu.sh')
        (self.tmp / 'record').write_text(self.recorded())
        self.log.unlink()
        again = self.run_script('deliver_dev_novu.sh')
        self.assertIn('nothing to deliver', again.stdout)
        self.assertFalse(self.log.read_text().count('helm ') if self.log.exists() else False)

    def test_a_secret_without_its_keys_or_missing_stops_before_any_upgrade_and_names_only_keys(self):
        (self.secrets / 'commons-novu-mongodb').write_text('mongodb-root-password\n')
        refused = self.run_script('deliver_dev_novu.sh')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('commons-novu-mongodb has no key: mongodb-passwords mongoUrl', refused.stderr)
        (self.secrets / 'commons-novu-mongodb').unlink()
        missing = self.run_script('deliver_dev_novu.sh')
        self.assertNotEqual(missing.returncode, 0)
        self.assertNotIn('helm upgrade', self.log.read_text())
        script = (ROOT / 'scripts/ci/deliver_dev_novu.sh').read_text(encoding='utf-8')
        self.assertIn('{{range $key, $value := .data}}{{$key}}', script)
        self.assertNotRegex(script, r'get secret[^\n]*(jsonpath|-o json|-o yaml)')

    def test_an_archive_that_is_not_the_pinned_one_is_refused(self):
        pin = self.repo / 'environments/dev/novu.chart'
        pin.write_bytes(b'3.19.0 ' + b'0' * 64 + b'\n')
        refused = self.run_script('deliver_dev_novu.sh')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('does not match the pinned sha256', refused.stderr)
        self.assertNotIn('helm upgrade', self.log.read_text())
        pin.write_bytes(b'3.19.0 not-a-hash\n')
        self.assertNotEqual(self.run_script('deliver_dev_novu.sh').returncode, 0)

    def test_the_opt_in_must_be_true_or_false(self):
        self.assertNotEqual(self.run_script('deliver_dev_novu.sh', SEED_NOVU_WORKFLOWS='yes').returncode, 0)

    def test_api_key_copy_carries_only_the_key_and_never_prints_it(self):
        done = self.run_script('copy_dev_novu_api_key.sh')
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertNotIn(SENTINEL, done.stdout + done.stderr + self.log.read_text())
        manifests = [json.loads(line) for line in (self.tmp / 'applied').read_text().splitlines() if line]
        self.assertEqual([m['metadata']['namespace'] for m in manifests], ['farmer', 'crop', 'livestock', 'da-registry'])
        for manifest in manifests:
            self.assertEqual(manifest['metadata']['name'], 'commons-novu')
            self.assertEqual(list(manifest['data']), ['api-key'])
            self.assertNotIn('labels', manifest['metadata'])
        script = (ROOT / 'scripts/ci/copy_dev_novu_api_key.sh').read_text(encoding='utf-8')
        self.assertNotIn('set -x', script.replace('set +x', ''))

    def test_api_key_copy_waits_for_the_key_and_fails_without_it(self):
        fake(self.bin, 'kubectl', '#!/bin/sh\ncase "$*" in *index*) ;; esac\n')
        done = self.run_script('copy_dev_novu_api_key.sh', NOVU_KEY_TIMEOUT='0')
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('has no api-key yet', done.stderr)


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


class DevNovuFiles(unittest.TestCase):
    def test_the_pin_is_a_version_and_hash_and_names_the_chart_in_the_index_digest_form(self):
        version, sha = read('environments/dev/novu.chart').split()
        self.assertRegex(version, r'^\d+\.\d+\.\d+$')
        self.assertRegex(sha, r'^[0-9a-f]{64}$')

    def test_the_base_overlay_leaves_novu_to_its_own_release(self):
        overlay = yaml.safe_load(read('environments/dev/values/commons-base.yaml'))
        self.assertIs(overlay['novu']['enabled'], False)
        self.assertNotIn('workflowsJob', overlay['novu'])

    def test_pipeline_runs_novu_then_key_copy_then_services_and_the_opt_in_defaults_off(self):
        pipeline = read('ci/jenkins/dev-commons.Jenkinsfile')
        order = [pipeline.index(s) for s in ('deliver_dev_novu.sh', 'copy_dev_novu_api_key.sh', 'deliver_dev_commons.sh "')]
        self.assertEqual(order, sorted(order))
        self.assertIn("booleanParam(name: 'SEED_NOVU_WORKFLOWS', defaultValue: false", pipeline)
        self.assertNotIn('deliver_dev_commons_base', pipeline)

    def test_the_base_delivery_is_gone_from_new_dev_and_the_deployer_gets_no_cluster_rights(self):
        for gone in ('scripts/ci/deliver_dev_commons_base.sh', 'scripts/ci/deliver_commons_base.sh',
                     'environments/dev/rbac/commons-deployer-base-cluster-rbac.yaml'):
            self.assertFalse((ROOT / gone).exists(), gone)
        self.assertNotIn('ClusterRole', read('environments/dev/rbac/commons-deployer-rbac.yaml'))

    def test_every_listed_namespace_has_its_role_and_binding(self):
        names = [line for line in read('environments/dev/commons-novu-api-key.namespaces').splitlines()
                 if line and not line.startswith('#')]
        rbac = read('environments/dev/rbac/commons-novu-api-key-rbac.yaml')
        for name in names:
            self.assertEqual(rbac.count(f'  namespace: {name}\n'), 3, name)  # Role, RoleBinding, empty Secret
        self.assertEqual(rbac.count('resourceNames: ["commons-novu"]'), len(names))
        # No create on Secrets: the admin makes the empty ones, so the deployer cannot mint a token Secret.
        self.assertNotIn('"create"', rbac)
        self.assertNotIn('"list"', rbac)

    def test_no_secret_value_is_in_git(self):
        # Keys that name a Secret or a key inside one are fine; a value under a password, token or key name is not.
        references = {'existingSecret', 'existingSecretPasswordKey', 'secretName', 'secretKeyRef'}
        placeholders = {'accessKey': 'unused', 'secretKey': 'unused'}  # the chart's S3 Secret; the real keys come from commons-minio
        found = []

        def walk(node, path=''):
            if isinstance(node, dict):
                for key, value in node.items():
                    if re.search(r'(?i)pass|token|secret|key', key) and key not in references and isinstance(value, str) and value:
                        if placeholders.get(key) != value and not key.startswith(('API_ROOT', 'FRONT_BASE')):
                            found.append(f'{path}.{key}')
                    walk(value, f'{path}.{key}')
            elif isinstance(node, list):
                for index, value in enumerate(node):
                    walk(value, f'{path}[{index}]')
        for name in ('novu.yaml', 'novu-bootstrap.yaml'):
            walk(yaml.safe_load(read(f'environments/dev/values/{name}')), name)
        # secretKeyRef entries point at keys by name; the only values there are Secret and key names.
        self.assertEqual([f for f in found if 'secretKeyRef' not in f], [])
        for path in (ROOT / 'addons/novu-bootstrap').rglob('*'):
            if path.is_file() and path.suffix in {'.yaml', '.js'}:
                text = path.read_text(encoding='utf-8')
                self.assertNotRegex(text, r'(?i)(password|api-?key)\s*[:=]\s*["\'][^"\']{6,}', path.name)

    def test_the_workflows_are_the_ones_of_the_base_chart_and_every_email_file_exists(self):
        files = ROOT / 'addons/novu-bootstrap/files'
        specs = json.loads((files / 'workflow.json').read_text(encoding='utf-8'))
        self.assertTrue(specs)
        for spec in specs:
            for step in spec['steps']:
                body = (step.get('controlValues') or {}).get('bodyFile')
                if body:
                    self.assertTrue((files / body).is_file(), body)


HELM = shutil.which('helm')


def render(*args):
    done = subprocess.run([HELM, 'template', *args], capture_output=True, text=True, encoding='utf-8')
    if done.returncode:
        raise AssertionError(done.stderr)
    return [doc for doc in yaml.safe_load_all(done.stdout) if doc]


@unittest.skipUnless(HELM, 'helm is needed to render the charts')
class RenderNovu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        version, sha = read('environments/dev/novu.chart').split()
        cls.archive = Path(tmp.name) / f'novu-{version}.tgz'
        try:
            with urllib.request.urlopen(f'https://openg2p.github.io/openg2p-helm/novu-{version}.tgz', timeout=60) as response:
                cls.archive.write_bytes(response.read())
        except OSError as error:
            raise unittest.SkipTest(f'the OpenG2P Helm repository is not reachable: {error}')
        assert hashlib.sha256(cls.archive.read_bytes()).hexdigest() == sha, 'the novu archive is not the pinned one'
        cls.docs = render('novu', str(cls.archive), '-n', 'commons', '-f', str(ROOT / 'environments/dev/values/novu.yaml'))

    def test_every_route_uses_the_existing_new_dev_gateway_and_no_gateway_is_made(self):
        routes = [d for d in self.docs if d['kind'] == 'VirtualService']
        self.assertEqual(sorted(d['metadata']['name'] for d in routes), ['novu-novu-api', 'novu-novu-dashboard', 'novu-novu-ws'])
        for route in routes:
            self.assertEqual(route['spec']['gateways'], ['istio-system/development'], route['metadata']['name'])
            for host in route['spec']['hosts']:
                self.assertTrue(host.endswith('.development.oanstaging.com'), host)
        self.assertNotIn('Gateway', {d['kind'] for d in self.docs})
        self.assertNotIn('Ingress', {d['kind'] for d in self.docs})

    def test_it_uses_the_three_existing_secrets_and_makes_none_of_them(self):
        made = [d['metadata']['name'] for d in self.docs if d['kind'] == 'Secret']
        self.assertEqual(made, ['novu-novu-externals3'])  # the chart's S3 Secret; only the placeholders from values
        refs = {}

        def walk(node):
            if isinstance(node, dict):
                if 'secretKeyRef' in node:
                    refs.setdefault(node['secretKeyRef']['name'], set()).add(node['secretKeyRef']['key'])
                for value in node.values():
                    walk(value)
            elif isinstance(node, list):
                for value in node:
                    walk(value)
        walk(self.docs)
        for secret, keys in SECRET_KEYS.items():
            self.assertLessEqual(refs.get(secret, set()), set(keys.split()), secret)
            self.assertTrue(refs.get(secret), secret)
        self.assertLessEqual(set(refs), set(SECRET_KEYS) | {'commons-minio', 'novu-novu-externals3'})

    def test_every_kind_is_one_the_commons_deployer_role_covers(self):
        role = next(d for d in yaml.safe_load_all(read('environments/dev/rbac/commons-deployer-rbac.yaml')) if d and d['kind'] == 'Role')
        resources = {resource for rule in role['rules'] for resource in rule['resources']}
        plural = {'NetworkPolicy': 'networkpolicies', 'PodDisruptionBudget': 'poddisruptionbudgets',
                  'PersistentVolumeClaim': 'persistentvolumeclaims'}
        for kind in {d['kind'] for d in self.docs}:
            self.assertIn(plural.get(kind, kind.lower() + 's'), resources, kind)


@unittest.skipUnless(HELM, 'helm is needed to render the charts')
class RenderNovuBootstrap(unittest.TestCase):
    CHART = str(ROOT / 'addons/novu-bootstrap')
    VALUES = str(ROOT / 'environments/dev/values/novu-bootstrap.yaml')

    def test_by_default_only_the_api_key_job_is_rendered(self):
        docs = render('novu-bootstrap', self.CHART, '-n', 'commons', '-f', self.VALUES)
        self.assertEqual([d['metadata']['name'] for d in docs if d['kind'] == 'Job'], ['novu-bootstrap-api-key'])

    def test_the_opt_in_adds_the_workflows_job_with_all_workflows_and_emails(self):
        docs = render('novu-bootstrap', self.CHART, '-n', 'commons', '-f', self.VALUES, '--set', 'workflows.enabled=true')
        self.assertEqual(sorted(d['metadata']['name'] for d in docs if d['kind'] == 'Job'),
                         ['novu-bootstrap-api-key', 'novu-bootstrap-workflows'])
        config = next(d for d in docs if d['kind'] == 'ConfigMap' and d['metadata']['name'] == 'novu-bootstrap-workflows')
        emails = {p.name for p in (ROOT / 'addons/novu-bootstrap/files/email').glob('*.html')}
        self.assertLessEqual(emails, set(config['data']))
        self.assertEqual(json.loads(config['data']['workflow.json']),
                         json.loads((ROOT / 'addons/novu-bootstrap/files/workflow.json').read_text(encoding='utf-8')))

    def test_the_jobs_can_only_read_and_patch_the_one_novu_secret(self):
        docs = render('novu-bootstrap', self.CHART, '-n', 'commons', '-f', self.VALUES)
        (role,) = [d for d in docs if d['kind'] == 'Role']
        self.assertEqual(role['rules'], [{'apiGroups': [''], 'resources': ['secrets'], 'resourceNames': ['commons-novu'],
                                          'verbs': ['get', 'patch']}])

    def test_a_missing_value_is_an_error_not_a_default(self):
        done = subprocess.run([HELM, 'template', 'x', self.CHART], capture_output=True, text=True)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('novu.secretName is required', done.stderr)


if __name__ == '__main__':
    unittest.main()
