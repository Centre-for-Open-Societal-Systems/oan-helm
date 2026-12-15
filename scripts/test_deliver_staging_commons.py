"""Commons staging delivery: the pinned chart exists and is sealed, and the guard names every saved key that would drop."""
import hashlib
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts/ci'))
import commons_values_guard as guard


class DeliverStagingCommons(unittest.TestCase):
    def test_pinned_chart_is_in_the_repository_and_sealed(self):
        version = (ROOT / 'environments/staging/commons-services.chart').read_text(encoding='utf-8').strip()
        archive = f'openg2p-commons-services-{version}.tgz'
        sums = dict(line.split('  ', 1)[::-1] for line in
                    (ROOT / 'repository/SHA256SUMS').read_text(encoding='utf-8').splitlines() if '  ' in line)
        self.assertIn(archive, sums)
        self.assertEqual(hashlib.sha256((ROOT / 'repository' / archive).read_bytes()).hexdigest(), sums[archive])

    def test_guard_names_saved_keys_no_file_sets(self):
        saved = {'keymanager': {'p12KeystorePass': 'x'}, 'master-data': {'geoSeed': {'load': {'samples': False}}}}
        overlay = {'master-data': {'geoSeed': {'load': {'samples': True}}}}
        self.assertEqual(guard.missing(saved, overlay), ['keymanager.p12KeystorePass'])
        self.assertEqual(guard.missing(saved, {**overlay, 'keymanager': {'p12KeystorePass': 'y'}}), [])
        self.assertEqual(guard.missing(None, overlay), [])

    def test_guard_lets_only_retired_keys_drop(self):
        saved = {'aggregationApi': {'enabled': True, 'virtualService': {'gateway': 'g'}}, 'keymanager': {'p': 'x'}}
        given = {'aggregation-api': {'enabled': True}}
        self.assertEqual(guard.missing(saved, given, ['aggregationApi']), ['keymanager.p'])
        self.assertEqual(guard.missing(saved, given, ['aggregation']), ['aggregationApi.enabled', 'aggregationApi.virtualService.gateway', 'keymanager.p'])
        self.assertIsInstance(guard.retired_keys(ROOT / 'environments/staging/commons-services.retired-keys'), list)
        self.assertIn('commons-services.retired-keys', (ROOT / 'scripts/ci/deliver_staging_commons.sh').read_text(encoding='utf-8'))

    def test_delivery_never_reuses_saved_values(self):
        script = (ROOT / 'scripts/ci/deliver_staging_commons.sh').read_text(encoding='utf-8')
        self.assertIn('--reset-values', script)
        self.assertIn('--atomic', script)
        self.assertNotIn('--reuse-values', script)
        self.assertIn('commons_values_guard.py', script)
        # The guard and the record need only helm, kubectl and the standard library on the deploy agent.
        self.assertNotIn('import yaml', (ROOT / 'scripts/ci/commons_values_guard.py').read_text(encoding='utf-8'))
        # Delivery is decided from the cluster's record, not the changeset, and recorded only after the upgrade.
        self.assertIn('commons-services-delivery', script)
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        self.assertNotIn('changeset', pipeline.split('pipeline {', 1)[1])


    def test_base_pin_names_a_version_and_its_archive_hash(self):
        version, sha = (ROOT / 'environments/staging/commons-base.chart').read_text(encoding='utf-8').split()
        self.assertRegex(version, r'^\d+\.\d+\.\d+')
        self.assertRegex(sha, r'^[0-9a-f]{64}$')

    def test_base_delivery_keeps_saved_values_and_never_changes_the_chart_version(self):
        script = (ROOT / 'scripts/ci/deliver_commons_base.sh').read_text(encoding='utf-8')
        self.assertIn('deliver_commons_base.sh" staging', (ROOT / 'scripts/ci/deliver_staging_commons_base.sh').read_text(encoding='utf-8'))
        # The base release's saved values hold its passwords and cannot be rebuilt from git.
        (flags,) = [line for line in script.splitlines() if line.startswith('flags=')]
        self.assertIn('--reuse-values', flags)
        self.assertNotIn('--reset-values', flags)
        self.assertIn('--atomic', script)
        self.assertIn('sha256sum -c', script)
        self.assertIn('commons-base-delivery', script)
        # A chart version change is refused before anything is downloaded or upgraded.
        self.assertLess(script.index('--reuse-values cannot change the chart'), script.index('helm upgrade "$release"'))
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        self.assertLess(pipeline.index('deliver_staging_commons_base.sh'), pipeline.index('deliver_staging_commons.sh "'))

    def test_oan_dashboards_delivery_follows_main_after_commons_services(self):
        script = (ROOT / 'scripts/ci/deliver_staging_oan_dashboards.sh').read_text(encoding='utf-8')
        self.assertIn('oan-dashboards-delivery', script)
        self.assertIn('--reset-values', script)
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        self.assertLess(pipeline.index('deliver_staging_commons.sh "'), pipeline.index('deliver_staging_oan_dashboards.sh'))
        values = (ROOT / 'environments/staging/values/oan-dashboards.yaml').read_text(encoding='utf-8')
        # A2C has no qa gateway; the develop one is the only A2C dashboard API.
        self.assertIn('A2C_DASHBOARD_API_URL: https://a2c-develop-gateway.oanstaging.com', values)

    def test_commons_partners_delivery_follows_main_after_commons_services(self):
        script = (ROOT / 'scripts/ci/deliver_staging_commons_partners.sh').read_text(encoding='utf-8')
        self.assertIn('record=commons-partners-delivery', script)
        self.assertIn('addons/commons-partners', script)
        self.assertIn('--reset-values', script)
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        # Partner Management and Keycloak run in Commons services, so the partners come after them.
        self.assertLess(pipeline.index('deliver_staging_commons.sh "'), pipeline.index('deliver_staging_commons_partners.sh'))
        values = (ROOT / 'environments/staging/values/commons-partners.yaml').read_text(encoding='utf-8')
        self.assertIn('partnerId: PARTNER_STAFF_PORTAL', values)
        self.assertIn('https://keycloak.qa.oanstaging.com/realms/staff/', values)
        # Partner Management onboards no partner without a public key (PM-KEY-400).
        self.assertIn('keyId: staff-portal-2026-11', values)
        self.assertIn('-----BEGIN PUBLIC KEY-----', values)
        self.assertNotIn('PRIVATE KEY', values)
        # A failed hook Job stays until the next delivery and its log is printed before the script fails.
        self.assertIn('kubectl logs "job/$release"', script)
        job = (ROOT / 'addons/commons-partners/templates/job.yaml').read_text(encoding='utf-8')
        self.assertNotIn('hook-succeeded', job)

    def test_odk_bootstrap_delivery_follows_main_after_commons_services(self):
        script = (ROOT / 'scripts/ci/deliver_staging_commons_odk_bootstrap.sh').read_text(encoding='utf-8')
        self.assertIn('record=odk-bootstrap-delivery', script)
        self.assertIn('addons/odk-bootstrap', script)
        self.assertIn('environments/staging/values/odk-bootstrap.yaml', script)
        self.assertNotIn('environments/dev', script)
        # Hand-applied leftovers are handed to the release before helm runs, and an owned object is left alone.
        self.assertLess(script.index('adopting $kind/$release'), script.index('helm upgrade --install "$release"'))
        self.assertIn('meta.helm.sh/release-name', script)
        self.assertIn('[ -z "$owner" ]', script)
        self.assertIn('--reset-values', script)
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        # ODK Central and Keycloak run in Commons services, so the bootstrap comes after them.
        self.assertLess(pipeline.index('deliver_staging_commons.sh "'), pipeline.index('deliver_staging_commons_odk_bootstrap.sh'))
        values = (ROOT / 'environments/staging/values/odk-bootstrap.yaml').read_text(encoding='utf-8')
        self.assertIn('publicUrl: https://odk-central.qa.oanstaging.com', values)
        for project in ('Farmer Registry', 'Crop Sown Registry', 'Gen2 Livestock Registry'):
            self.assertIn(f'project: {project}', values)
        for form in ('farmer_profile', 'crop_sown_registry_plan', 'livestock_registry'):
            self.assertIn(form, values)
        self.assertNotIn('development.oanstaging.com', values)
        # A failed hook Job stays until the next delivery and its log is printed before the script fails.
        self.assertIn('kubectl logs "job/$release"', script)

    def test_superuser_rotation_runs_between_base_and_services_and_never_exposes_the_value(self):
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        rotate = pipeline.index('deliver_staging_commons_postgres_superuser_rotation.sh')
        self.assertLess(pipeline.index('deliver_staging_commons_base.sh'), rotate)
        self.assertLess(rotate, pipeline.index('deliver_staging_commons.sh "'))
        script = (ROOT / 'scripts/ci/deliver_staging_commons_postgres_superuser_rotation.sh').read_text(encoding='utf-8')
        self.assertIn('commons-postgres-superuser-rotation-delivery', script)
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        chart = ROOT / 'addons/commons-postgres-superuser-rotation'
        job = (chart / 'templates/job.yaml').read_text(encoding='utf-8')
        # Nothing renders without an id; the password moves on an in-memory volume and through stdin or patch files.
        self.assertTrue(job.startswith('{{- if .Values.rotation.id }}'))
        self.assertTrue((chart / 'templates/rbac.yaml').read_text(encoding='utf-8').startswith('{{- if .Values.rotation.id }}'))
        self.assertIn('medium: Memory', job)
        self.assertIn('--patch-file /work/patch.json', job)
        self.assertNotIn(" -p '{", job)
        self.assertIn("SET pgaudit.log = 'none';", job)
        self.assertIn('kubectl auth can-i patch', job)
        self.assertLess(job.index('kubectl auth can-i patch'), job.index('echo "ALTER ROLE'))
        self.assertIn('check: old password refused', job)
        rbac = (ROOT / 'environments/staging/rbac/commons-postgres-superuser-copies-rbac.yaml').read_text(encoding='utf-8')
        self.assertEqual(rbac.count('resourceNames: ["commons-postgresql"]'), rbac.count('kind: Role\n'))
        self.assertEqual(set(re.findall(r'verbs: (\[.*\])', rbac)), {'["get", "patch"]'})
        self.assertNotIn('ClusterRole', rbac)

    def test_ecr_pull_secret_is_delivered_first_and_kept_fresh(self):
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        self.assertLess(pipeline.index("sh 'bash scripts/ci/deliver_staging_commons_ecr_pull_secret.sh'"),
                        pipeline.index("sh 'bash scripts/ci/deliver_staging_commons_base.sh'"))
        refresh = (ROOT / 'addons/commons-ecr-pull-secret/templates/refresh.yaml').read_text(encoding='utf-8')
        self.assertIn('kind: CronJob', refresh)
        self.assertIn('resourceNames: [{{ $.Values.name | quote }}]', refresh)
        values = (ROOT / 'environments/staging/values/commons-ecr-pull-secret.yaml').read_text(encoding='utf-8')
        self.assertIn('name: ecr-pull-secret', values)
        farmer = (ROOT / 'environments/staging/values/farmer-connector.yaml').read_text(encoding='utf-8')
        self.assertLess(farmer.index('farmer-registry-ecr-pull-secret'), farmer.index('- name: ecr-pull-secret'))

    def test_commons_deliveries_use_their_own_deployer_in_commons_only(self):
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        self.assertNotIn('staging-rke2-kubeconfig', pipeline.split('pipeline {', 1)[1])
        self.assertEqual(pipeline.count("credentialsId: 'staging-commons-deployer-kubeconfig'"), 9)
        rbac = (ROOT / 'environments/staging/rbac/commons-deployer-rbac.yaml').read_text(encoding='utf-8')
        body = '\n'.join(line for line in rbac.splitlines() if not line.startswith('#'))
        self.assertNotIn('ClusterRole', body)
        self.assertEqual(set(re.findall(r'namespace: (\S+)', body)), {'commons'})
        self.assertNotIn('"*"', body)

    def test_oan_messaging_delivery_comes_last_with_staging_values_promoted_from_new_dev(self):
        script = (ROOT / 'scripts/ci/deliver_staging_oan_messaging.sh').read_text(encoding='utf-8')
        self.assertIn('record=oan-messaging-delivery', script)
        self.assertIn('environments/staging/values/oan-messaging.yaml', script)
        self.assertNotIn('environments/dev', script)
        self.assertIn('--reset-values', script)
        self.assertLess(script.index('--atomic --wait'), script.index('kubectl create configmap'))
        pipeline = (ROOT / 'ci/jenkins/staging-commons.Jenkinsfile').read_text(encoding='utf-8')
        self.assertLess(pipeline.index('deliver_staging_oan_dashboards.sh'), pipeline.index('deliver_staging_oan_messaging.sh'))
        staging = (ROOT / 'environments/staging/values/oan-messaging.yaml').read_text(encoding='utf-8')
        dev = (ROOT / 'environments/dev/values/oan-messaging.yaml').read_text(encoding='utf-8')
        pins = lambda text: re.findall(r'tag: (\S+@sha256:[0-9a-f]{64})', text)
        self.assertEqual(len(pins(staging)), 2)  # one digest pin per image, as on New Dev
        self.assertIn('host: messaging.qa.oanstaging.com', staging)
        self.assertIn('grantUsers: [admin, alex.carter, nina.patel]', staging)

    def test_the_rancher_repository_right_is_one_clusterrepo_and_no_delete(self):
        rbac = (ROOT / 'environments/staging/rbac/commons-deployer-rancher-repo-rbac.yaml').read_text(encoding='utf-8')
        body = '\n'.join(line for line in rbac.splitlines() if not line.startswith('#'))
        self.assertEqual(set(re.findall(r'resources: \[(.*?)\]', body)), {'clusterrepos'})
        self.assertEqual(set(re.findall(r'resourceNames: \[(.*?)\]', body)), {'oan-staging'})
        verbs = re.findall(r'verbs: \[(.*?)\]', body)
        self.assertEqual(verbs, ['create', 'get, update, patch'])
        self.assertNotIn('*', body)
        repo = (ROOT / 'environments/staging/rancher/oan-staging-clusterrepo.yaml').read_text(encoding='utf-8')
        self.assertIn('name: oan-staging', repo)
        script = (ROOT / 'scripts/ci/deliver_staging_rancher_repo.sh').read_text(encoding='utf-8')
        self.assertIn('--dry-run=server', script)
        self.assertNotIn('delete', script)


if __name__ == '__main__':
    unittest.main()
