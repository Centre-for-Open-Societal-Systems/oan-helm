"""scripts/ci/deliver_uat_app.sh with stand-ins for helm, kubectl, curl and the installers (no cluster): nothing is
installed on the wrong cluster, without a verified backup, over a pending or failed release or backwards, and only the
releases whose pin moved are touched. Also: the jobs, credentials and access files the Jenkinsfile names exist."""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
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
# Installed by the main builds of their repositories only: no job of ci/jenkins/uat-app.Jenkinsfile.
NO_JOB = {"identitygovernance": {"identitygovernance": "oan-identitygovernance-service",
                                 "identitygovernance-gateway": "oan-identitygovernance-gateway",
                                 "identitygovernance-ui": "oan-identitygovernance-ui"}}
OLD, NEW = "0.0.1-rc.9", "0.0.1-rc.10"
FARMER_STEPS = ["dry farmer-app", "dry farmer-app-gateway", "kubectl exec", "install farmer-app", "install farmer-app-gateway"]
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
# Lists what the real installers list for $ONLY.
INSTALLER = r'''#!/bin/sh
[ -z "${HELM:-}${REMOTE:-}" ] || { echo "stray HELM/REMOTE" >&2; exit 9; }
if [ "${DRY:-0}" = 1 ]; then
  echo "dry ${ONLY:-all}" >> "$T/calls"
  [ "$PLAN" = ok ] || exit 0
  case ${ONLY:-all} in da-services|all) echo "      1 Deployment da-services-frappe-gunicorn" ;; esac
  case ${ONLY:-all} in farmer-app|all) echo "      1 Deployment farmer-app-frappe-gunicorn" ;; esac
  case ${ONLY:-all} in *-gateway|all) echo "      1 ApisixRoute service-v1" ;; esac
  case ${ONLY:-all} in da-app-ui|all) echo "      1 Deployment da-app-ui" ;; esac
  case ${ONLY:-all} in identitygovernance|all) echo "      1 Deployment identitygovernance-oan-identitygovernance-service" ;; esac
  case ${ONLY:-all} in identitygovernance-gateway|all) echo "      1 ApisixRoute rbac" ;; esac
  case ${ONLY:-all} in identitygovernance-ui|all) echo "      1 Deployment identitygovernance-ui" ;; esac
else
  echo "install ${ONLY:-all}" >> "$T/calls"
  [ "$INSTALL" = ok ] || exit 1
  touch "$T/installed"
fi
'''


@unittest.skipUnless(shutil.which("bash"), "needs bash")
class DeliverUatApp(unittest.TestCase):
    def deliver(self, app="farmer-app", running=OLD, pins=NEW, after=None, status="deployed", first=True, only=(), **env):
        """running, pins, after: one version for every release, or {release: version}. status: of the first release.
        A release without an entry in pins has no pin file. only: the releases named on the command line."""
        charts = dict(CHARTS, **NO_JOB)[app]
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
                if isinstance(pins, str) or release in pins:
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
            done = subprocess.run([shutil.which("bash"), SCRIPT, app, *only], cwd=str(tree), capture_output=True, text=True,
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
        out = self.delivered(FARMER_STEPS)
        self.assertIn("https://farmer-app-service-oan.ati.gov.et/v1/auth/me -> 401", out)

    def test_da_releases_are_installed_one_by_one_in_order(self):
        names = ["da-services", "da-services-gateway", "da-app-ui"]
        self.delivered(["dry " + n for n in names] + ["kubectl exec"] + ["install " + n for n in names], app="da-app")

    def test_a_da_ui_release_leaves_the_services_and_their_older_pin_alone(self):
        running = {"da-services": "0.0.11-staging.19", "da-services-gateway": "0.0.11-staging.19", "da-app-ui": OLD}
        self.delivered(["dry da-app-ui", "install da-app-ui"], app="da-app", running=running, pins=dict(running, **{"da-app-ui": NEW}))

    def test_a_da_services_build_ignores_the_ui_and_its_older_pin(self):
        # UAT runs a UI whose release pull request is still open, so this branch still has the older UI pin.
        running = {"da-services": OLD, "da-services-gateway": OLD, "da-app-ui": "0.0.1-rc.14"}
        pins = {"da-services": NEW, "da-services-gateway": NEW, "da-app-ui": "0.0.1-rc.13"}
        names = ["da-services", "da-services-gateway"]
        kwargs = dict(app="da-app", running=running, pins=pins, after=dict(pins, **{"da-app-ui": "0.0.1-rc.14"}))
        out = self.delivered(["dry " + n for n in names] + ["kubectl exec"] + ["install " + n for n in names], only=names, **kwargs)
        self.assertEqual(out.count("https://da-services-oan.ati.gov.et/v1/auth/me -> 401"), 1)
        self.assertNotIn("https://da-app-oan", out)
        self.refused("do not run backwards", **kwargs)

    def test_a_da_ui_build_ignores_the_services(self):
        running = {"da-services": "0.0.11-rc.3", "da-services-gateway": "0.0.11-rc.3", "da-app-ui": OLD}
        pins = {"da-services": "0.0.11-rc.2", "da-services-gateway": "0.0.11-rc.2", "da-app-ui": NEW}
        out = self.delivered(["dry da-app-ui", "install da-app-ui"], app="da-app", running=running, pins=pins,
                             after=dict(running, **{"da-app-ui": NEW}), only=["da-app-ui"])
        self.assertIn("https://da-app-oan.ati.gov.et/ -> 401", out)
        self.assertNotIn("https://da-services-oan", out)

    def test_a_dry_run_of_named_releases_leaves_the_others(self):
        self.delivered(["dry da-app-ui"], app="da-app", running=NEW, only=["da-app-ui"], DRY="1")

    def test_identity_service_is_installed_without_a_backup_or_a_ui_pin(self):
        names = ["identitygovernance", "identitygovernance-gateway"]
        ui = {"identitygovernance-ui": "0.0.0-staging.6"}
        pins = dict.fromkeys(names, NEW)
        out = self.delivered(["dry " + n for n in names] + ["install " + n for n in names], app="identitygovernance", only=names,
                             running=dict(dict.fromkeys(names, OLD), **ui), pins=pins, after=dict(pins, **ui), API="200")
        self.assertIn("https://identitygovernance-service-oan.ati.gov.et/ping -> 200", out)
        self.assertNotIn("https://identitygovernance-oan", out)

    def test_identity_ui_is_installed_alone(self):
        running = {"identitygovernance": OLD, "identitygovernance-gateway": OLD, "identitygovernance-ui": OLD}
        out = self.delivered(["dry identitygovernance-ui", "install identitygovernance-ui"], app="identitygovernance",
                             only=["identitygovernance-ui"], running=running, pins={"identitygovernance-ui": NEW},
                             after=dict(running, **{"identitygovernance-ui": NEW}), API="307")
        self.assertIn("https://identitygovernance-oan.ati.gov.et/ -> 307", out)

    def test_identity_stops_at_a_missing_route_and_at_the_first_candidate(self):
        ui = dict(app="identitygovernance", only=["identitygovernance-ui"])
        self.refused("does not answer", installed=True, API="404", **ui)
        self.refused("install it by hand", running="0.0.1-staging.6", **ui)

    def test_an_unknown_release_is_refused(self):
        self.refused("has no release da-app", app="da-app", only=["da-app"])

    def test_a_farmer_gateway_release_does_not_reinstall_the_service(self):
        self.delivered(["dry farmer-app-gateway", "install farmer-app-gateway"], pins={"farmer-app": OLD, "farmer-app-gateway": NEW})

    def test_a_farmer_service_release_is_backed_up_and_leaves_the_gateway(self):
        self.delivered(["dry farmer-app", "kubectl exec", "install farmer-app"], pins={"farmer-app": NEW, "farmer-app-gateway": OLD})

    def test_nothing_is_done_when_uat_already_runs_the_pins(self):
        self.assertIn("nothing to deliver", self.delivered([], running=NEW))

    def test_a_dry_run_neither_backs_up_nor_installs(self):
        out = self.delivered(["dry farmer-app", "dry farmer-app-gateway"], DRY="1")
        self.assertIn("NOT ON UAT YET: farmer-app oan-farmer-app-service 0.0.1-rc.10", out)

    def test_a_dry_run_works_before_the_first_release_candidate(self):
        self.delivered(["dry all"], app="da-app", running="0.0.11-staging.19", pins="0.0.11-staging.19", DRY="1")

    def test_a_failed_release_is_retried_only_by_a_person(self):
        self.refused("is failed", status="failed")
        self.delivered(FARMER_STEPS, status="failed", RETRY_FAILED="1")

    def test_wrong_cluster_or_state(self):
        self.refused("not for oan-cluster", CLUSTER="another")
        self.refused("another install is running", status="pending-upgrade", RETRY_FAILED="1")
        self.refused("first install is by hand", first=False)

    def test_wrong_pin(self):
        self.refused("installs release candidates", pins="0.0.1-staging.6")
        self.refused("do not run backwards", pins="0.0.1-rc.8")
        self.refused("do not run backwards", running="0.0.1", pins=NEW)

    def test_a_candidate_is_installed_only_when_it_is_known_not_to_be_older(self):
        function = re.search(r"(?ms)^not_older\(\) \{.*?^\}", (ROOT / SCRIPT).read_text(encoding="utf-8")).group(0)
        allowed = [("0.0.1-rc.9", "0.0.1-rc.10"), ("0.0.1-rc.9", "0.0.1-rc.9"), ("0.0.9-rc.50", "0.0.10-rc.1"), ("1.9.9", "2.0.0-rc.1"),
                   ("0.0.11-staging.19", "0.0.12-rc.1"), ("0.0.1-develop.40", "0.1.0-rc.1"), ("0.0.08-rc.08", "0.0.8-rc.9")]
        refused = [("0.0.1-rc.10", "0.0.1-rc.9"), ("0.0.1", "0.0.1-rc.10"), ("0.0.2", "0.0.1-rc.10"), ("0.0.2-staging.1", "0.0.1-rc.10"),
                   ("0.0.11-staging.19", "0.0.11-rc.20"), ("0.0.1-develop.1", "0.0.1-rc.2"), ("0.0.10-rc.1", "0.0.9-rc.50"),
                   ("1.0.0-main.7", "1.0.0-rc.8"), ("unknown", "0.0.1-rc.1"), ("", "0.0.1-rc.1"), ("0.0.1-rc.1+x", "0.0.1-rc.2")]
        lines = ["not_older '%s' '%s' && echo yes || echo no" % pair for pair in allowed + refused]
        done = subprocess.run([shutil.which("bash"), "-c", "set -u\n" + function + "\n" + "\n".join(lines)], capture_output=True, text=True)
        self.assertEqual(done.stderr, "")
        self.assertEqual(done.stdout.split(), ["yes"] * len(allowed) + ["no"] * len(refused))

    def test_no_install_without_a_dry_run_and_a_backup(self):
        self.refused("did not render", PLAN="no")
        self.refused("the database backup failed", BACKUP="no")

    def test_a_bad_install_fails_the_build(self):
        self.refused("the install failed", installed=True, INSTALL="no")
        self.refused("does not run its pin", installed=True, after=OLD)

    def test_a_bad_result_fails_the_build(self):
        self.refused("runs image tag", installed=True, IMAGE=OLD)
        self.refused("does not answer", installed=True, API="503")


@unittest.skipUnless(shutil.which("bash"), "needs bash")
class FarmerInstallerOnly(unittest.TestCase):
    """The real environments/ati/install/farmer-app.sh with stand-ins for helm, kubectl and curl."""
    STUBS = {
        "helm": 'echo "$1 $2 $3" >> "$T/helm"; [ "$1" != template ] || echo "host: farmer-app-service-oan.ati.gov.et"',
        "kubectl": ":",
        # curl ... -o <file> <url>: serves <url>'s last part from $T/web.
        "curl": 'while [ "$1" != -o ]; do shift; done; cp "$T/web/${3##*/}" "$2"',
    }

    def upgraded(self, only):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "web").mkdir()
            (tmp / "bin").mkdir()
            shutil.copytree(ROOT / "environments/ati/install", tmp / "ati/install")
            shutil.copytree(ROOT / "environments/ati/values", tmp / "ati/values")
            for name, body in self.STUBS.items():
                DeliverUatApp.write(tmp / "bin" / name, "#!/usr/bin/env bash\n" + body + "\n")
            for chart in CHARTS["farmer-app"].values():
                meta = ("annotations:\n  oan.org/source-repository: o/r\n  oan.org/source-commit: %s\n" % ("c" * 40)).encode()
                archive = tmp / "web" / ("%s-%s.tgz" % (chart, NEW))
                with tarfile.open(archive, "w:gz") as bundle:
                    member = tarfile.TarInfo(chart + "/Chart.yaml")
                    member.size = len(meta)
                    bundle.addfile(member, io.BytesIO(meta))
                DeliverUatApp.write(tmp / "ati" / (chart + ".chart"), "%s %s\n" % (NEW, hashlib.sha256(archive.read_bytes()).hexdigest()))
                DeliverUatApp.write(tmp / "web" / (chart + ".yaml"), "storageClass: harvester-rwx\n")
            env = dict(os.environ, PATH=str(tmp / "bin") + os.pathsep + os.environ["PATH"], T=tmp.as_posix(), ONLY=only)
            for name in ("DRY", "HELM", "KUBECTL", "REMOTE"):
                env.pop(name, None)
            done = subprocess.run([shutil.which("bash"), "ati/install/farmer-app.sh"], cwd=str(tmp), env=env, capture_output=True, text=True)
            calls = (tmp / "helm").read_text().splitlines() if (tmp / "helm").exists() else []
            return done, [c.split()[-1] for c in calls if c.startswith("upgrade ")], calls

    def test_only_touches_one_release(self):
        done, upgraded, calls = self.upgraded("farmer-app-gateway")
        self.assertEqual((done.returncode, upgraded), (0, ["farmer-app-gateway"]), done.stderr)
        self.assertFalse([c for c in calls if c.split()[1:] in (["farmer-app", "-n"], ["--install", "farmer-app"])], calls)
        done, upgraded, _ = self.upgraded("farmer-app")
        self.assertEqual((done.returncode, upgraded), (0, ["farmer-app"]), done.stderr)

    def test_without_only_both_are_upgraded_and_a_wrong_name_is_refused(self):
        done, upgraded, _ = self.upgraded("")
        self.assertEqual((done.returncode, upgraded), (0, ["farmer-app", "farmer-app-gateway"]), done.stderr)
        done, upgraded, _ = self.upgraded("farmer")
        self.assertNotEqual(done.returncode, 0)
        self.assertEqual(upgraded, [])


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
