"""scripts/ci/deliver_uat_farmer_app.sh with stand-ins for helm, kubectl, curl and the installer (no cluster): nothing is
installed on the wrong cluster, without a verified backup, over a pending release or backwards."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = "scripts/ci/deliver_uat_farmer_app.sh"
UID = "e58de696-0005-4ed7-971b-82a2b88596d8"
SHA = "a" * 64
OLD = [("farmer-app", "deployed", "oan-farmer-app-service-0.0.1-rc.9"),
       ("farmer-app-gateway", "deployed", "oan-farmer-app-gateway-0.0.1-rc.9")]
NEW = [("farmer-app", "deployed", "oan-farmer-app-service-0.0.1-rc.10"),
       ("farmer-app-gateway", "deployed", "oan-farmer-app-gateway-0.0.1-rc.10")]
STUBS = {
    # The state after the install once the installer has run.
    "helm": 'if [ -e "$T/installed" ]; then cat "$T/after.json"; else cat "$T/before.json"; fi',
    "kubectl": r'''echo "kubectl $1" >> "$T/calls"
case "$*" in
  *kube-system*) printf '%s' "$CLUSTER" ;;
  exec*) [ "$BACKUP" = ok ] && echo "backup verified" ;;
  "get deployments"*) echo deployment.apps/farmer-app-frappe-gunicorn ;;
  *jsonpath*) printf 'registry:5000/app:%s@sha256:0' "$IMAGE" ;;
esac''',
    "curl": 'printf "%s" "$API"',
    "python3": 'exec "$REAL_PYTHON" "$@"',
}
INSTALLER = r'''#!/bin/sh
[ -z "${HELM:-}${REMOTE:-}" ] || { echo "stray HELM/REMOTE" >&2; exit 9; }
if [ "${DRY:-0}" = 1 ]; then
  echo dry >> "$T/calls"
  [ "$PLAN" = ok ] || exit 0
  echo "      1 Deployment farmer-app-frappe-gunicorn"; echo "      1 ApisixRoute service-v1"
else
  echo install >> "$T/calls"
  [ "$INSTALL" = ok ] || exit 1
  touch "$T/installed"
fi
'''


@unittest.skipUnless(shutil.which("bash"), "needs bash")
class DeliverUatFarmerApp(unittest.TestCase):
    def deliver(self, before=OLD, after=NEW, pin="0.0.1-rc.10", **env):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "bin").mkdir()
            for name, body in STUBS.items():
                self.write(tmp / "bin" / name, "#!/usr/bin/env bash\n" + body + "\n")
            tree = tmp / "tree"
            for folder in ("scripts/ci", "environments/ati/install", "environments/ati/values"):
                (tree / folder).mkdir(parents=True)
            shutil.copy(ROOT / SCRIPT, tree / SCRIPT)
            shutil.copy(ROOT / "environments/ati/values/domain.yaml", tree / "environments/ati/values/domain.yaml")
            self.write(tree / "environments/ati/install/farmer-app.sh", INSTALLER)
            for chart in ("service", "gateway"):
                self.write(tree / ("environments/ati/oan-farmer-app-%s.chart" % chart), "%s %s\n" % (pin, SHA))
            for name, rows in (("before", before), ("after", after)):
                self.write(tmp / (name + ".json"), json.dumps([dict(zip(("name", "status", "chart"), r)) for r in rows]))
            settings = dict(CLUSTER=UID, BACKUP="ok", IMAGE="0.0.1-rc.10", API="401", PLAN="ok", INSTALL="ok", POLL_SECONDS="0",
                            T=tmp.as_posix(), REAL_PYTHON=Path(sys.executable).as_posix(), HELM="stray", REMOTE="stray")
            settings.update(env)
            done = subprocess.run([shutil.which("bash"), SCRIPT], cwd=str(tree), capture_output=True, text=True,
                                  env=dict(os.environ, PATH=str(tmp / "bin") + os.pathsep + os.environ["PATH"], **settings))
            calls = tmp / "calls"
            self.calls = calls.read_text().splitlines() if calls.exists() else []
            return done

    @staticmethod
    def write(path, text):
        path.write_text(text, encoding="utf-8", newline="\n")
        path.chmod(0o755)

    def refused(self, message, installed=False, **kwargs):
        done = self.deliver(**kwargs)
        self.assertNotEqual(done.returncode, 0, done.stdout)
        self.assertIn(message, done.stderr)
        self.assertEqual("install" in self.calls, installed)

    def test_a_moved_pin_is_dry_run_backed_up_then_installed(self):
        done = self.deliver()
        self.assertEqual(done.returncode, 0, done.stderr)
        steps = [c for c in self.calls if c in ("dry", "kubectl exec", "install")]
        self.assertEqual(steps, ["dry", "kubectl exec", "install"])
        self.assertIn("farmer-app-service-oan.ati.gov.et/v1/auth/me -> 401", done.stdout)

    def test_nothing_is_done_when_uat_already_runs_the_pins(self):
        done = self.deliver(before=NEW)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("nothing to deliver", done.stdout)
        self.assertEqual([c for c in self.calls if c in ("dry", "install", "kubectl exec")], [])

    def test_a_dry_run_neither_backs_up_nor_installs(self):
        done = self.deliver(DRY="1")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("dry", self.calls)
        self.assertNotIn("kubectl exec", self.calls)
        self.assertNotIn("install", self.calls)

    def test_a_failed_release_can_be_installed_again(self):
        self.assertEqual(self.deliver(before=[("farmer-app", "failed", NEW[0][2]), OLD[1]]).returncode, 0)

    def test_the_first_release_candidate_may_follow_a_staging_version(self):
        before = [("farmer-app", "deployed", "oan-farmer-app-service-0.0.1-staging.6"), OLD[1]]
        self.assertEqual(self.deliver(before=before).returncode, 0)

    def test_refusals_before_the_install(self):
        self.refused("not for oan-cluster", CLUSTER="another")
        self.refused("the database backup failed", BACKUP="no")
        self.refused("did not render both releases", PLAN="no")
        self.refused("must be", pin="0.0.1-staging.6")
        self.refused("do not run backwards", pin="0.0.1-rc.8")
        self.refused("a release is pending", before=[("farmer-app", "pending-upgrade", OLD[0][2]), OLD[1]])
        self.refused("first install is by hand", before=[])

    def test_a_bad_result_fails_the_build(self):
        self.refused("the install failed", installed=True, INSTALL="no")
        self.refused("do not run the pins", installed=True, after=OLD)
        self.refused("runs image tag", installed=True, IMAGE="0.0.1-rc.9")
        self.refused("the API does not answer", installed=True, API="503")


if __name__ == "__main__":
    unittest.main()
