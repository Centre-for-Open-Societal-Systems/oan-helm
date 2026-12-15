"""Tests for scripts/ci/deliver_ati.sh and scripts/ci/ati_smoke.py, with stand-ins for helm, kubectl, curl and the ATI
install scripts that log every call. Nothing reaches a cluster."""
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/ci/deliver_ati.sh"
spec = importlib.util.spec_from_file_location("ati_smoke", ROOT / "scripts/ci/ati_smoke.py")
smoke = importlib.util.module_from_spec(spec)
spec.loader.exec_module(smoke)

ATI = "https://rancher.ati.gov.et/k8s/clusters/c-m-jxz2kvq4"
MANIFEST = """---
# Source: x/templates/deploy.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: consent-manager-api
  labels:
    app: x
spec:
  template:
    metadata:
      name: not-this-one
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: keycloak
  namespace: commons
---
apiVersion: networking.istio.io/v1beta1
kind: VirtualService
metadata:
  name: consent
spec:
  gateways:
  - istio-system/oan
  hosts:
  - "consent-oan.ati.gov.et"
  - '*.ati.gov.et'
  http:
  - route: []
---
apiVersion: networking.istio.io/v1beta1
kind: Gateway
metadata:
  name: gw
spec:
  servers:
  - hosts:
    - istio-system/keycloak-oan.ati.gov.et
    port: {number: 443}
"""

HELM = r"""#!/bin/bash
echo "helm $*" >> "$STATE/calls"
case "$1" in
  history) cat "$STATE/history" ;;
  get) cat "$STATE/manifest" ;;
  rollback) echo '[{"revision": 9, "status": "deployed"}]' > "$STATE/history"; [ -e "$STATE/rollback-fails" ] && exit 1; exit 0 ;;
esac
"""
KUBECTL = r"""#!/bin/bash
echo "kubectl $*" >> "$STATE/calls"
case "$1" in
  config) cat "$STATE/server" ;;
  -n) [ -e "$STATE/rollout-fails" ] && [ ! -e "$STATE/rolled-back" ] && exit 1; exit 0 ;;
esac
"""
CURL = r"""#!/bin/bash
echo "curl $*" >> "$STATE/calls"
printf '%s' "$(cat "$STATE/http")"
"""
INSTALL = r"""#!/bin/sh
echo "install $(basename "$0") $* DRY=${DRY:-} DIFF=${DIFF:-}" >> "$STATE/calls"
[ -e "$STATE/install-fails" ] && exit 1
[ -z "${DRY:-}${DIFF:-}" ] && echo '[{"revision": 13, "status": "deployed"}]' > "$STATE/history"
exit 0
"""


class DeliverAti(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.state = Path(self.dir.name)
        bin_, install = self.state / "bin", self.state / "install"
        bin_.mkdir()
        install.mkdir()
        for name, body in (("helm", HELM), ("kubectl", KUBECTL), ("curl", CURL)):
            (bin_ / name).write_text(body)
            (bin_ / name).chmod(0o755)
        for name in ("commons.sh", "ati-platform.sh"):
            (install / name).write_text(INSTALL)
            (install / name).chmod(0o755)
        (self.state / "server").write_text(ATI)
        (self.state / "history").write_text('[{"revision": 12, "status": "deployed"}]')
        (self.state / "manifest").write_text(MANIFEST)
        (self.state / "http").write_text("200")
        (self.state / "calls").write_text("")
        self.env = {**os.environ, "PATH": "%s:%s" % (bin_, os.environ["PATH"]), "STATE": str(self.state),
                    "ATI_INSTALL": str(install), "KUBECONFIG": str(self.state / "kubeconfig")}
        self.env.pop("BACKUP_REF", None)
        self.env.pop("ROLLBACK_REVISION", None)
        self.dist = ROOT / "dist"
        self.had_dist = self.dist.exists()

    def tearDown(self):
        for record in self.dist.glob("ati-*.json"):
            record.unlink()
        if not self.had_dist and self.dist.exists() and not any(self.dist.iterdir()):
            self.dist.rmdir()
        self.dir.cleanup()

    def run_ati(self, target, action, **env):
        result = subprocess.run(["bash", str(SCRIPT), target, action], env={**self.env, **env},
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        return result.returncode, result.stdout, (self.state / "calls").read_text().splitlines()

    def test_plan_is_the_install_scripts_dry_run(self):
        code, out, calls = self.run_ati("commons-services", "plan")
        self.assertEqual(code, 0, out)
        self.assertIn("install commons.sh services DRY=1 DIFF=", calls)
        self.assertFalse(any(c.startswith("helm rollback") for c in calls))
        code, out, calls = self.run_ati("ati-platform", "plan")
        self.assertIn("install ati-platform.sh  DRY= DIFF=1", calls)

    def test_another_cluster_is_refused_before_anything(self):
        (self.state / "server").write_text("https://staging.example/k8s")
        code, out, calls = self.run_ati("commons-services", "deploy", BACKUP_REF="b1")
        self.assertEqual(code, 1)
        self.assertIn("not ATI", out)
        self.assertFalse(any(c.startswith(("install", "helm")) for c in calls))

    def test_commons_deploy_needs_a_backup(self):
        code, out, calls = self.run_ati("commons-base", "deploy")
        self.assertEqual(code, 1)
        self.assertIn("BACKUP_REF", out)
        self.assertFalse(any(c.startswith("install") for c in calls))

    def test_a_release_that_is_not_deployed_is_left_alone(self):
        (self.state / "history").write_text('[{"revision": 12, "status": "failed"}]')
        code, out, calls = self.run_ati("commons-services", "deploy", BACKUP_REF="b1")
        self.assertEqual(code, 1)
        self.assertFalse(any(c.startswith("install") for c in calls))

    def test_a_missing_release_is_not_installed_by_ci(self):
        (self.state / "history").write_text("[]")
        code, out, calls = self.run_ati("ati-platform", "deploy")
        self.assertEqual(code, 1)
        self.assertIn("first install is by hand", out)

    def test_deploy_installs_and_smoke_checks(self):
        code, out, calls = self.run_ati("commons-services", "deploy", BACKUP_REF="b1", SMOKE_TIMEOUT="1m")
        self.assertEqual(code, 0, out)
        self.assertIn("install commons.sh services DRY= DIFF=", calls)
        self.assertIn("kubectl -n commons rollout status Deployment/consent-manager-api --timeout 1m", calls)
        self.assertIn("kubectl -n commons rollout status StatefulSet/keycloak --timeout 1m", calls)
        self.assertTrue(any("https://consent-oan.ati.gov.et/" in c for c in calls))
        self.assertTrue(any("https://keycloak-oan.ati.gov.et/" in c for c in calls))
        self.assertFalse(any(c.startswith("helm rollback") for c in calls))
        record = json.loads((self.dist / "ati-commons-services.json").read_text())
        self.assertEqual((record["revisionBefore"], record["revisionAfter"], record["result"]), (12, 13, "delivered"))

    def test_a_failed_install_rolls_back_to_the_revision_before(self):
        (self.state / "install-fails").write_text("")
        code, out, calls = self.run_ati("commons-services", "deploy", BACKUP_REF="b1")
        self.assertEqual(code, 1)
        self.assertIn("helm rollback commons-services 12 -n commons --wait --timeout 30m", calls)
        self.assertEqual(json.loads((self.dist / "ati-commons-services.json").read_text())["result"], "rolled-back")

    def test_a_failed_smoke_check_rolls_back(self):
        (self.state / "http").write_text("503")
        code, out, calls = self.run_ati("ati-platform", "deploy")
        self.assertEqual(code, 1)
        self.assertIn("helm rollback ati-platform 12 -n infra --wait --timeout 30m", calls)

    def test_smoke_http_can_be_skipped(self):
        (self.state / "http").write_text("000")
        code, out, calls = self.run_ati("commons-services", "smoke", SMOKE_HTTP="0")
        self.assertEqual(code, 0, out)
        self.assertFalse(any(c.startswith("curl") for c in calls))

    def test_rollback_goes_to_the_previous_revision_by_default(self):
        code, out, calls = self.run_ati("commons-base", "rollback")
        self.assertEqual(code, 0, out)
        self.assertIn("helm rollback commons 11 -n commons --wait --timeout 30m", calls)

    def test_rollback_refuses_a_revision_that_is_not_earlier(self):
        code, out, calls = self.run_ati("commons-base", "rollback", ROLLBACK_REVISION="12")
        self.assertEqual(code, 1)
        self.assertFalse(any(c.startswith("helm rollback") for c in calls))

    def test_unknown_target_or_action_stops(self):
        self.assertEqual(self.run_ati("farmer", "deploy")[0], 1)
        self.assertEqual(self.run_ati("commons-base", "upgrade")[0], 1)


class Smoke(unittest.TestCase):
    def test_workloads(self):
        self.assertEqual(smoke.workloads(MANIFEST, "commons"),
                         ["Deployment commons consent-manager-api", "StatefulSet commons keycloak"])

    def test_hosts(self):
        self.assertEqual(smoke.hosts(MANIFEST), ["consent-oan.ati.gov.et", "keycloak-oan.ati.gov.et"])


class Job(unittest.TestCase):
    def test_job_runs_the_ati_jenkinsfile_on_main_only(self):
        xml = (ROOT / "ci/jenkins/jobs/oan-helm-ati.xml").read_text()
        self.assertIn("<scriptPath>ci/jenkins/ati.Jenkinsfile</scriptPath>", xml)
        self.assertIn("<includes>main</includes>", xml)

    def test_jenkinsfile_delivers_only_by_a_person_with_approval(self):
        text = (ROOT / "ci/jenkins/ati.Jenkinsfile").read_text()
        self.assertIn("hudson.model.Cause$UserIdCause", text)
        self.assertIn("submitter: 'admin'", text)
        self.assertIn("require_green_checks.sh", text)
        self.assertIn('bash scripts/ci/deliver_ati.sh "$TARGET" "$ACTION"', text)
        self.assertNotIn("helm upgrade", text)


if __name__ == "__main__":
    unittest.main()
