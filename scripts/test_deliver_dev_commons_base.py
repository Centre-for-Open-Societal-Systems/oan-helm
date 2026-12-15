"""New Dev Commons base delivery: the shared base script, the one-time Novu workflows opt-in and the API key copy.

The scripts run for real, in bash, against fake helm, kubectl and curl that log their arguments, so what is checked is
what would be sent to a cluster, never a cluster."""
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SENTINEL = 'SENTINEL-API-KEY-VALUE'
FAKE_HELM = '''#!/bin/sh
echo "helm $*" >> "$LOG"
case "$1" in
  list) echo '[{"chart":"openg2p-commons-base-2.3.4","revision":"7"}]' ;;
esac
'''
FAKE_KUBECTL = '''#!/bin/sh
echo "kubectl $*" >> "$LOG"
case "$1 $2" in
  "get configmap") cat "$RECORD" 2>/dev/null ;;
  "create configmap") echo "$*" ;;
  "apply --server-side"*) cat >> "$APPLIED"; echo >> "$APPLIED" ;;
  "apply -f") cat > "$RECORDED" ;;
  "get secret")
    case "$*" in
      *go-template*) echo yes ;;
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
class DeliverDevCommonsBase(unittest.TestCase):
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
        for name in ('deliver_commons_base.sh', 'deliver_dev_commons_base.sh', 'deliver_staging_commons_base.sh', 'copy_dev_novu_api_key.sh'):
            shutil.copy(ROOT / 'scripts/ci' / name, self.repo / 'scripts/ci' / name)
        for env in ('dev', 'staging'):
            (self.repo / 'environments' / env / 'values').mkdir(parents=True)
            (self.repo / 'environments' / env / 'values/commons-base.yaml').write_bytes(b'novu:\n  workflowsJob:\n    enabled: false\n')
            sha = hashlib.sha256(b'archive\n').hexdigest()
            (self.repo / 'environments' / env / 'commons-base.chart').write_bytes(f'2.3.4 {sha}\n'.encode())
        shutil.copy(ROOT / 'environments/dev/commons-novu-api-key.namespaces', self.repo / 'environments/dev/')
        self.log = self.tmp / 'log'
        self.env = {**os.environ, 'PATH': f'{self.bin}{os.pathsep}{os.environ["PATH"]}', 'LOG': str(self.log),
                    'RECORD': str(self.tmp / 'record'), 'RECORDED': str(self.tmp / 'recorded'),
                    'APPLIED': str(self.tmp / 'applied'), 'KEY': SENTINEL}
        self.env.pop('SEED_NOVU_WORKFLOWS', None)

    def run_script(self, name, **env):
        return subprocess.run([shutil.which('bash'), str(self.repo / 'scripts/ci' / name)], env={**self.env, **env},
                              capture_output=True, text=True, cwd=self.tmp)

    def upgrades(self):
        return [line for line in self.log.read_text().splitlines() if line.startswith('helm upgrade') and '--dry-run' not in line]

    def test_normal_run_keeps_saved_values_and_never_turns_the_workflows_job_on(self):
        done = self.run_script('deliver_dev_commons_base.sh')
        self.assertEqual(done.returncode, 0, done.stderr)
        (upgrade,) = self.upgrades()
        self.assertIn('--reuse-values', upgrade)
        self.assertNotIn('--reset-values', upgrade)
        self.assertIn('--atomic', upgrade)
        self.assertNotIn('--set', upgrade)
        self.assertNotIn('kubectl wait', self.log.read_text())
        self.assertNotIn('novu-workflows', (self.tmp / 'recorded').read_text())
        self.assertIn('delivered commons openg2p-commons-base-2.3.4 to New Dev', done.stdout)

    def test_the_opt_in_turns_the_job_on_for_that_run_only_and_the_next_normal_run_delivers_again(self):
        done = self.run_script('deliver_dev_commons_base.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertEqual(done.returncode, 0, done.stderr)
        (upgrade,) = self.upgrades()
        # --set comes after -f, so it wins over the overlay for this run; the overlay itself stays false.
        self.assertLess(upgrade.index('-f '), upgrade.index('--set novu.workflowsJob.enabled=true'))
        self.assertIn('wait --for=condition=complete job/commons-novu-workflows-7', self.log.read_text())
        seeded = (self.tmp / 'recorded').read_text()
        self.assertIn('novu-workflows=seed', seeded)
        self.assertIn('enabled: false', (self.repo / 'environments/dev/values/commons-base.yaml').read_text())
        # The same request again is already done; a normal run finds a different record and delivers.
        delivered = seeded.split('delivered=', 1)[1].split(' --from-literal=commit=', 1)[0]
        (self.tmp / 'record').write_text(delivered)
        again = self.run_script('deliver_dev_commons_base.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertIn('nothing to deliver', again.stdout)
        normal = self.run_script('deliver_dev_commons_base.sh')
        self.assertIn('delivering commons', normal.stdout)
        self.assertNotIn('--set', self.upgrades()[-1])
        # Re-seeding: after the normal run recorded itself, a seeded run differs from the record and loads the workflows again.
        normal_record = (self.tmp / 'recorded').read_text().split('delivered=', 1)[1].split(' --from-literal=commit=', 1)[0]
        self.assertNotIn('novu-workflows', normal_record)
        (self.tmp / 'record').write_text(normal_record)
        reseed = self.run_script('deliver_dev_commons_base.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertIn('delivering commons', reseed.stdout)
        self.assertIn('--set novu.workflowsJob.enabled=true', self.upgrades()[-1])

    def test_a_chart_version_change_is_refused_and_the_opt_in_is_for_new_dev_only(self):
        pin = self.repo / 'environments/dev/commons-base.chart'
        pin.write_bytes(pin.read_bytes().replace(b'2.3.4', b'2.3.5'))
        refused = self.run_script('deliver_dev_commons_base.sh')
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn('cannot change the chart version', refused.stderr)
        self.assertEqual(self.upgrades() if self.log.exists() and 'upgrade' in self.log.read_text() else [], [])
        staging = self.run_script('deliver_staging_commons_base.sh', SEED_NOVU_WORKFLOWS='true')
        self.assertNotEqual(staging.returncode, 0)
        self.assertIn('New Dev only', staging.stderr)
        invalid = self.run_script('deliver_dev_commons_base.sh', SEED_NOVU_WORKFLOWS='yes')
        self.assertNotEqual(invalid.returncode, 0)

    def test_staging_still_delivers_with_reuse_values_and_no_workflows_flag(self):
        done = self.run_script('deliver_staging_commons_base.sh')
        self.assertEqual(done.returncode, 0, done.stderr)
        (upgrade,) = self.upgrades()
        self.assertIn('--reuse-values', upgrade)
        self.assertNotIn('--set', upgrade)
        self.assertIn('delivered commons openg2p-commons-base-2.3.4 to staging', done.stdout)

    def test_api_key_copy_carries_only_the_key_and_never_prints_it(self):
        done = self.run_script('copy_dev_novu_api_key.sh')
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertNotIn(SENTINEL, done.stdout + done.stderr + self.log.read_text())
        manifests = [json.loads(line) for line in (self.tmp / 'applied').read_text().splitlines() if line]
        namespaces = [m['metadata']['namespace'] for m in manifests]
        self.assertEqual(namespaces, ['farmer', 'crop', 'livestock', 'da-registry'])
        for manifest in manifests:
            self.assertEqual(manifest['metadata']['name'], 'commons-novu')
            self.assertEqual(list(manifest['data']), ['api-key'])
            self.assertNotIn('labels', manifest['metadata'])
        script = (ROOT / 'scripts/ci/copy_dev_novu_api_key.sh').read_text(encoding='utf-8')
        self.assertNotIn('set -x', script.replace('set +x', ''))

    def test_api_key_copy_waits_for_the_key_and_fails_without_it(self):
        fake(self.bin, 'kubectl', '#!/bin/sh\ncase "$*" in *go-template*) ;; esac\n')
        done = self.run_script('copy_dev_novu_api_key.sh', NOVU_KEY_TIMEOUT='0')
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('has no api-key yet', done.stderr)


class DevCommonsBaseFiles(unittest.TestCase):
    def test_the_overlay_keeps_the_workflows_job_off_and_the_pin_is_a_version_and_hash(self):
        overlay = (ROOT / 'environments/dev/values/commons-base.yaml').read_text(encoding='utf-8')
        self.assertRegex(overlay, r'workflowsJob:\n    enabled: false')
        version, sha = (ROOT / 'environments/dev/commons-base.chart').read_text(encoding='utf-8').split()
        self.assertRegex(version, r'^\d+\.\d+\.\d+')
        self.assertRegex(sha, r'^[0-9a-f]{64}$')

    def test_pipeline_runs_base_then_key_copy_then_services_and_the_opt_in_defaults_off(self):
        pipeline = (ROOT / 'ci/jenkins/dev-commons.Jenkinsfile').read_text(encoding='utf-8')
        order = [pipeline.index(s) for s in ('deliver_dev_commons_base.sh', 'copy_dev_novu_api_key.sh', 'deliver_dev_commons.sh "')]
        self.assertEqual(order, sorted(order))
        self.assertIn("booleanParam(name: 'SEED_NOVU_WORKFLOWS', defaultValue: false", pipeline)

    def test_every_listed_namespace_has_its_role_and_binding(self):
        names = [line for line in (ROOT / 'environments/dev/commons-novu-api-key.namespaces').read_text(encoding='utf-8').splitlines()
                 if line and not line.startswith('#')]
        rbac = (ROOT / 'environments/dev/rbac/commons-novu-api-key-rbac.yaml').read_text(encoding='utf-8')
        for name in names:
            self.assertEqual(rbac.count(f'  namespace: {name}\n'), 3, name)  # Role, RoleBinding, empty Secret
        self.assertEqual(rbac.count('resourceNames: ["commons-novu"]'), len(names))
        # No create on Secrets: the admin makes the empty ones, so the deployer cannot mint a token Secret.
        self.assertNotIn('"create"', rbac)
        self.assertNotIn('"list"', rbac)

    def test_base_release_cluster_read_rights_are_named_and_read_only(self):
        rbac = (ROOT / 'environments/dev/rbac/commons-deployer-base-cluster-rbac.yaml').read_text(encoding='utf-8')
        self.assertEqual(rbac.count('verbs: ["get"]'), 2)
        self.assertEqual(rbac.count('resourceNames:'), 2)
        for name in ('manage-crds-commons-commons', 'allow-crds-for-commons-commons'):
            self.assertIn(name, rbac)

    def test_docs_pin_new_dev_base_at_the_pinned_version(self):
        version = (ROOT / 'environments/dev/commons-base.chart').read_text(encoding='utf-8').split()[0]
        versions = (ROOT / 'docs/release/versions.md').read_text(encoding='utf-8')
        self.assertIn(f'`openg2p-commons-base-{version}` (pin in `environments/dev/commons-base.chart`', versions)


if __name__ == '__main__':
    unittest.main()
