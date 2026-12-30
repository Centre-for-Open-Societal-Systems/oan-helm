"""scripts/ci/deliver_uat_app.sh with stand-ins for helm, kubectl, curl and the installers (no cluster): nothing is
installed on the wrong cluster, without a verified backup, over a pending or failed release or backwards, and only the
releases whose pin moved are touched. Also: the jobs, credentials and access files the Jenkinsfile names exist."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = "scripts/ci/deliver_uat_app.sh"
UID = "e58de696-0005-4ed7-971b-82a2b88596d8"
SHA = "a" * 64
CHARTS = {
    "farmer-app": {"farmer-app": "oan-farmer-app-service", "farmer-app-gateway": "oan-farmer-app-gateway"},
    "da-app": {"da-services": "oan-da-services", "da-services-gateway": "oan-da-services-gateway",
               "da-app-ui": "oan-da-app-ui"},
}
OLD, NEW = "0.0.1-rc.9", "0.0.1-rc.10"
STUBS = {
    # The state after the install once an installer has run.
    "helm": 'if [ -e "$T/installed" ]; then cat "$T/after.json"; else cat "$T/before.json"; fi',
    "kubectl": r'''echo "kubectl $1" >> "$T/calls"
case "$*" in
  *kube-system*) printf '%s' "$CLUSTER" ;;
  exec*) [ "$BACKUP" = ok ] && echo "backup verified" ;;
  "get deployments"*gateway*) ;;
  "get deployments"*) echo deployment.apps/one ;;
  *jsonpath*) printf 'registry:5000/app:%s@sha256:0' "$IMAGE" ;;
esac''',
    "curl": 'printf "%s" "$API"',
    "python3": 'exec "$REAL_PYTHON" "$@"',
}
# Lists what the real installers list; $ONLY as da-app.sh.
INSTALLER = r'''#!/bin/sh
[ -z "${HELM:-}${REMOTE:-}" ] || { echo "stray HELM/REMOTE" >&2; exit 9; }
if [ "${DRY:-0}" = 1 ]; then
  echo "dry ${ONLY:-all}" >> "$T/calls"
  [ "$PLAN" = ok ] || exit 0
  case ${ONLY:-all} in da-services|all) echo "      1 Deployment da-services-frappe-gunicorn"; echo "      1 Deployment farmer-app-frappe-gunicorn" ;; esac
  case ${ONLY:-all} in da-services-gateway|all) echo "      1 ApisixRoute service-v1" ;; esac
  case ${ONLY:-all} in da-app-ui|all) echo "      1 Deployment da-app-ui" ;; esac
else
  echo "install ${ONLY:-all}" >> "$T/calls"
  [ "$INSTALL" = ok ] || exit 1
  touch "$T/installed"
fi
'''


@unittest.skipUnless(shutil.which("bash"), "needs bash")
class DeliverUatApp(unittest.TestCase):
    def deliver(self, app="farmer-app", running=OLD, pins=NEW, after=None, status="deployed", first=True, **env):
        """running, pins, after: one version for every release, or {release: version}. status: of the first release."""
        charts = CHARTS[app]
        version = lambda versions, release: versions if isinstance(versions, str) else versions[release]
        after = pins if after is None else after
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
            self.write(tree / ("environments/ati/install/%s.sh" % app), INSTALLER)
            for release, chart in charts.items():
                self.write(tree / ("environments/ati/%s.chart" % chart), "%s %s\n" % (version(pins, release), SHA))
            for name, versions in (("before", running), ("after", after)):
                rows = [{"name": r, "status": "deployed", "chart": "%s-%s" % (c, version(versions, r))} for r, c in charts.items()]
                if name == "before":
                    rows[0]["status"] = status
                    rows = rows if first else rows[1:]
                self.write(tmp / (name + ".json"), json.dumps(rows))
            settings = dict(CLUSTER=UID, BACKUP="ok", IMAGE=NEW, API="401", PLAN="ok", INSTALL="ok", POLL_SECONDS="0",
                            T=tmp.as_posix(), REAL_PYTHON=Path(sys.executable).as_posix(), HELM="stray", REMOTE="stray", ONLY="stray")
            settings.update(env)
            done = subprocess.run([shutil.which("bash"), SCRIPT, app], cwd=str(tree), capture_output=True, text=True,
                                  env=dict(os.environ, PATH=str(tmp / "bin") + os.pathsep + os.environ["PATH"], **settings))
            calls = tmp / "calls"
            lines = calls.read_text().splitlines() if calls.exists() else []
            self.steps = [c for c in lines if c.startswith(("dry", "install")) or c == "kubectl exec"]
            return done

    @staticmethod
    def write(path, text):
        path.write_text(text, encoding="utf-8", newline="\n")
        path.chmod(0o755)

    def delivered(self, steps, **kwargs):
        done = self.deliver(**kwargs)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(self.steps, steps)
        return done.stdout

    def refused(self, message, installed=False, **kwargs):
        done = self.deliver(**kwargs)
        self.assertNotEqual(done.returncode, 0, done.stdout)
        self.assertIn(message, done.stderr)
        self.assertEqual(any(s.startswith("install") for s in self.steps), installed)

    def test_farmer_app_is_dry_run_backed_up_then_installed(self):
        out = self.delivered(["dry all", "kubectl exec", "install all"])
        self.assertIn("https://farmer-app-service-oan.ati.gov.et/v1/auth/me -> 401", out)

    def test_da_releases_are_installed_one_by_one_in_order(self):
        names = ["da-services", "da-services-gateway", "da-app-ui"]
        self.delivered(["dry " + n for n in names] + ["kubectl exec"] + ["install " + n for n in names], app="da-app")

    def test_a_da_ui_release_leaves_the_services_and_their_older_pin_alone(self):
        running = {"da-services": "0.0.11-staging.19", "da-services-gateway": "0.0.11-staging.19", "da-app-ui": "0.0.1-staging.11"}
        self.delivered(["dry da-app-ui", "install da-app-ui"], app="da-app", running=running, pins=dict(running, **{"da-app-ui": NEW}))

    def test_nothing_is_done_when_uat_already_runs_the_pins(self):
        self.assertIn("nothing to deliver", self.delivered([], running=NEW))

    def test_a_dry_run_neither_backs_up_nor_installs(self):
        self.delivered(["dry all"], DRY="1")

    def test_a_dry_run_works_before_the_first_release_candidate(self):
        self.delivered(["dry all"], app="da-app", running="0.0.11-staging.19", pins="0.0.11-staging.19", DRY="1")

    def test_a_failed_release_is_retried_only_by_a_person(self):
        self.refused("is failed", status="failed")
        self.delivered(["dry all", "kubectl exec", "install all"], status="failed", RETRY_FAILED="1")

    def test_wrong_cluster_or_state(self):
        self.refused("not for oan-cluster", CLUSTER="another")
        self.refused("another install is running", status="pending-upgrade", RETRY_FAILED="1")
        self.refused("first install is by hand", first=False)

    def test_wrong_pin(self):
        self.refused("installs release candidates", pins="0.0.1-staging.6")
        self.refused("do not run backwards", pins="0.0.1-rc.8")

    def test_no_install_without_a_dry_run_and_a_backup(self):
        self.refused("did not render", PLAN="no")
        self.refused("the database backup failed", BACKUP="no")

    def test_a_bad_install_fails_the_build(self):
        self.refused("the install failed", installed=True, INSTALL="no")
        self.refused("does not run its pin", installed=True, after=OLD)

    def test_a_bad_result_fails_the_build(self):
        self.refused("runs image tag", installed=True, IMAGE=OLD)
        self.refused("does not answer", installed=True, API="503")


class JenkinsJobs(unittest.TestCase):
    def test_every_application_has_its_job_access_file_installer_and_pins(self):
        text = (ROOT / "ci/jenkins/uat-app.Jenkinsfile").read_text(encoding="utf-8")
        found = {name: (job, re.findall("'([^']+)'", charts))
                 for job, name, charts in re.findall(r"'(oan-helm-uat-[a-z-]+)'\s*: \[name: '([a-z-]+)', charts: \[([^]]+)\]", text)}
        self.assertEqual({name: charts for name, (_, charts) in found.items()}, {a: list(c.values()) for a, c in CHARTS.items()})
        for name, (job, charts) in found.items():
            definition = (ROOT / ("ci/jenkins/jobs/%s.xml" % job)).read_text(encoding="utf-8")
            self.assertIn("<scriptPath>ci/jenkins/uat-app.Jenkinsfile</scriptPath>", definition)
            self.assertIn("<id>%s</id>" % job, definition)
            access = (ROOT / ("environments/ati/rbac/%s-deployer-rbac.yaml" % name)).read_text(encoding="utf-8")
            self.assertIn("uat-%s-deployer-kubeconfig" % name, access)
            self.assertTrue((ROOT / ("environments/ati/install/%s.sh" % name)).is_file())
            for chart in charts:
                self.assertTrue((ROOT / ("environments/ati/%s.chart" % chart)).is_file())


if __name__ == "__main__":
    unittest.main()
