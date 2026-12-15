"""The New Dev Farmer values carry the installed Registry runtime settings."""

from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1] / "environments"
AWE_PREFIX = "REGISTRY_CELERY_WORKERS_AWE_"
WORKER_AWE = {
    AWE_PREFIX + "ENABLED": "{{ .Values.global.aweEnabled }}",
    AWE_PREFIX + "CLIENT_ID": "{{ tpl .Values.global.authClientId $ }}",
    AWE_PREFIX + "CALLBACK_SECRET_ID": "{{ tpl .Values.global.aweCallbackSecretId $ }}",
    AWE_PREFIX + "HTTP_TIMEOUT_SECONDS": "{{ .Values.global.aweHttpTimeoutSeconds }}",
}
DASHBOARD_AUTH = {
    "AUTH_ENABLED": "true",
    "AUTH_AUDIENCE": "farmer-registry-dashboard-api",
    "AUTH_IAM_URL": "http://commons-services-iam-staff-portal-api.commons.svc.cluster.local",
    "AUTH_ROLE": "charts:read",
}


def farmer_values(environment):
    return yaml.safe_load((ROOT / environment / "values" / "farmer.yaml").read_text(encoding="utf-8"))


class FarmerDevSettingsTests(unittest.TestCase):
    def test_new_dev_keeps_approvals_and_worker_concurrency(self):
        worker = farmer_values("dev")["registry"]["celeryWorker"]["envVars"]
        for name, value in WORKER_AWE.items():
            with self.subTest(name=name):
                self.assertEqual(worker[name], value)
        self.assertIn("--concurrency=4", worker["CELERY_OPTS"].split())

    def test_new_dev_enables_novu_for_registry_workloads(self):
        values = farmer_values("dev")
        provider_url = "http://commons-novu-api:3000"
        self.assertIs(values["global"]["notificationEnabled"], True)
        self.assertEqual(values["global"]["notificationProviderUrl"], provider_url)
        for workload in ("staffApi", "partnerApi", "celeryWorker", "celeryBeat"):
            with self.subTest(workload=workload):
                config = values["registry"][workload]["envVars"]
                self.assertEqual(config["NOTIFICATION_ENABLED"], "true")
                self.assertEqual(config["NOTIFICATION_PROVIDER_URL"], provider_url)
                self.assertNotIn("NOTIFICATION_PROVIDER_API_KEY", config)

    def test_new_dev_keeps_authenticated_dashboard_api(self):
        dashboard = farmer_values("dev")["dashboardApi"]
        self.assertIs(dashboard["enabled"], True)
        self.assertEqual(dashboard["env"], DASHBOARD_AUTH)
        self.assertEqual(dashboard["image"]["tag"], "1.0.5-develop.89")
        self.assertIsNone(dashboard["image"]["digest"])

    def test_staging_farmer_does_not_use_new_dev_worker_settings(self):
        worker = farmer_values("staging")["registry"]["celeryWorker"]["envVars"]
        self.assertNotEqual({name: worker.get(name) for name in WORKER_AWE}, WORKER_AWE)
        self.assertNotIn("--concurrency=4", worker.get("CELERY_OPTS", "").split())
