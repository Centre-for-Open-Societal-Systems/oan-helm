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
PARTNER_AWE_PREFIX = "REGISTRY_PARTNER_API_AWE_"
PARTNER_AWE = {
    PARTNER_AWE_PREFIX + "ENABLED": "{{ .Values.global.aweEnabled }}",
    PARTNER_AWE_PREFIX + "BASE_URL": "http://commons-services-awe.commons.svc.cluster.local",
    PARTNER_AWE_PREFIX + "DEFAULT_CALLBACK_URL": (
        "http://{{ .Release.Name }}-staff-portal-api.{{ .Release.Namespace }}"
        ".svc.cluster.local/awe/webhooks/decision"
    ),
    PARTNER_AWE_PREFIX + "CALLBACK_SECRET_ID": "{{ tpl .Values.global.aweCallbackSecretId $ }}",
    PARTNER_AWE_PREFIX + "HTTP_TIMEOUT_SECONDS": "{{ .Values.global.aweHttpTimeoutSeconds }}",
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
    def test_new_dev_enables_awe_in_the_partner_api_process(self):
        partner = farmer_values("dev")["registry"]["partnerApi"]["envVars"]
        awe = {name: value for name, value in partner.items() if "_AWE_" in name}
        self.assertEqual(awe, PARTNER_AWE)
        self.assertFalse(any(name.startswith("REGISTRY_CORE_AWE_") for name in partner))

    def test_new_dev_keeps_approvals_and_worker_concurrency(self):
        worker = farmer_values("dev")["registry"]["celeryWorker"]["envVars"]
        for name, value in WORKER_AWE.items():
            with self.subTest(name=name):
                self.assertEqual(worker[name], value)
        self.assertIn("--concurrency=4", worker["CELERY_OPTS"].split())

    def test_new_dev_keeps_notifications_off_until_novu_is_installed(self):
        values = farmer_values("dev")
        self.assertIs(values["global"]["notificationEnabled"], False)
        self.assertEqual(values["global"]["notificationProviderUrl"], "")
        for workload in ("staffApi", "partnerApi", "celeryWorker", "celeryBeat"):
            with self.subTest(workload=workload):
                config = values["registry"][workload]["envVars"]
                self.assertEqual(config["NOTIFICATION_ENABLED"], "false")
                self.assertEqual(config["NOTIFICATION_PROVIDER_URL"], "")
                self.assertNotIn("NOTIFICATION_PROVIDER_API_KEY", config)
                self.assertNotIn("NOTIFICATION_PROVIDER_API_KEY",
                                 values["registry"][workload].get("envVarsFrom", {}))

    def test_new_dev_keeps_authenticated_dashboard_api(self):
        dashboard = farmer_values("dev")["dashboardApi"]
        self.assertIs(dashboard["enabled"], True)
        self.assertEqual(dashboard["env"], DASHBOARD_AUTH)
        self.assertEqual(dashboard["image"]["tag"], "1.0.5-develop.89")
        self.assertEqual(
            dashboard["image"]["digest"],
            "sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97",
        )

    def test_staging_keeps_approvals_in_the_worker(self):
        # Without these the product leaves AWE off and ODK records get no approval.
        worker = farmer_values("staging")["registry"]["celeryWorker"]
        for name, value in WORKER_AWE.items():
            with self.subTest(name=name):
                self.assertEqual(worker["envVars"].get(name), value)
        self.assertEqual(
            worker.get("envVarsFrom", {}).get(AWE_PREFIX + "CLIENT_SECRET"),
            {"secretKeyRef": {"name": "{{ .Release.Name }}-staff-portal", "key": "client_secret"}},
        )

    def test_staging_farmer_does_not_use_new_dev_worker_concurrency(self):
        worker = farmer_values("staging")["registry"]["celeryWorker"]["envVars"]
        self.assertNotIn("--concurrency=4", worker.get("CELERY_OPTS", "").split())
