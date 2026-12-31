import base64
import hashlib
import io
import os
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent / "ci"))
import commons_promotion as cp  # noqa: E402

CHART_YAML = """annotations:
  oan.org/owner: OpenAgriNet (OAN)
apiVersion: v2
dependencies:
- name: partner-management
  version: 0.0.0-develop.38
name: openg2p-commons-services
version: 1.0.0-dev.7
"""


def fake_repository(root, version="1.0.0-dev.7", chart_yaml=CHART_YAML, listed=True):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as bundle:
        for name, text in (("openg2p-commons-services/Chart.yaml", chart_yaml),
                           ("openg2p-commons-services/values.yaml", "a: 1\n"),
                           ("openg2p-commons-services/charts/sub-1.0.0.tgz", "binary")):
            data = text.encode()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            info.mtime = 1700000000
            bundle.addfile(info, io.BytesIO(data))
    repository = Path(root) / "repository"
    repository.mkdir(parents=True)
    name = "openg2p-commons-services-%s.tgz" % version
    (repository / name).write_bytes(buffer.getvalue())
    digest = hashlib.sha256(buffer.getvalue()).hexdigest()
    (repository / "SHA256SUMS").write_text(("%s  %s\n" % (digest, name)) if listed else "")
    return digest


def members(path):
    with tarfile.open(str(path), "r:gz") as bundle:
        return {m.name: bundle.extractfile(m).read() for m in bundle.getmembers() if m.isfile()}


class VersionTest(unittest.TestCase):
    def test_the_release_candidate_keeps_the_dev_number(self):
        self.assertEqual(cp.rc_version("1.0.0-dev.89"), "1.0.0-rc.89")

    def test_only_dev_builds_are_promoted(self):
        for version in ("1.0.0-rc.89", "1.0.0", "1.0.0-develop.3"):
            with self.assertRaises(ValueError):
                cp.rc_version(version)


class CutTest(unittest.TestCase):
    def test_only_chart_yaml_changes(self):
        with tempfile.TemporaryDirectory() as root:
            digest = fake_repository(root)
            path = cp.cut_rc("1.0.0-dev.7", Path(root) / "out", root=root, source_commit="a" * 40)
            self.assertEqual(path.name, "openg2p-commons-services-1.0.0-rc.7.tgz")
            before = members(Path(root) / "repository" / "openg2p-commons-services-1.0.0-dev.7.tgz")
            after = members(path)
            self.assertEqual(set(before), set(after))
            changed = [name for name in before if before[name] != after[name]]
            self.assertEqual(changed, ["openg2p-commons-services/Chart.yaml"])
            chart = after["openg2p-commons-services/Chart.yaml"].decode()
            self.assertIn("\nversion: 1.0.0-rc.7\n", chart)
            self.assertIn("  version: 0.0.0-develop.38\n", chart)  # a dependency's version is left alone
            self.assertIn("  oan.org/promoted-from: '1.0.0-dev.7'\n", chart)
            self.assertIn("  oan.org/promoted-from-sha256: '%s'\n" % digest, chart)
            self.assertIn("  oan.org/source-commit: '%s'\n" % ("a" * 40), chart)
            self.assertIn("  oan.org/owner: OpenAgriNet (OAN)\n", chart)

    def test_a_rerun_writes_the_same_bytes(self):
        with tempfile.TemporaryDirectory() as root:
            fake_repository(root)
            first = cp.cut_rc("1.0.0-dev.7", Path(root) / "a", root=root).read_bytes()
            second = cp.cut_rc("1.0.0-dev.7", Path(root) / "b", root=root).read_bytes()
            self.assertEqual(first, second)

    def test_an_archive_that_does_not_match_its_checksum_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fake_repository(root)
            archive = Path(root) / "repository" / "openg2p-commons-services-1.0.0-dev.7.tgz"
            archive.write_bytes(archive.read_bytes() + b"x")
            with self.assertRaises(ValueError):
                cp.cut_rc("1.0.0-dev.7", Path(root) / "out", root=root)

    def test_an_unlisted_archive_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fake_repository(root, listed=False)
            with self.assertRaises(ValueError):
                cp.cut_rc("1.0.0-dev.7", Path(root) / "out", root=root)

    def test_the_published_release_candidate_goes_to_main(self):
        import publish_chart
        self.assertEqual(publish_chart.target_path("openg2p-commons-services-1.0.0-rc.7.tgz", True)[0],
                         "repository/main/openg2p-commons-services-1.0.0-rc.7.tgz")


class DecideTest(unittest.TestCase):
    def test_staging_takes_newer_dev_builds_only(self):
        self.assertIsNone(cp.decide("staging", "1.0.0-dev.90", "1.0.0-dev.89"))
        self.assertIsNotNone(cp.decide("staging", "1.0.0-dev.89", "1.0.0-dev.89"))
        self.assertIsNotNone(cp.decide("staging", "1.0.0-dev.88", "1.0.0-dev.89"))
        self.assertIsNotNone(cp.decide("staging", "1.0.0-rc.90", "1.0.0-dev.89"))

    def test_prod_takes_release_candidates_only(self):
        self.assertIsNone(cp.decide("ati", "1.0.0-rc.89", "1.0.0-dev.58"))  # the first one replaces a dev pin
        self.assertIsNone(cp.decide("ati", "1.0.0-rc.90", "1.0.0-rc.89"))
        self.assertIsNotNone(cp.decide("ati", "1.0.0-dev.90", "1.0.0-rc.89"))
        self.assertIsNotNone(cp.decide("ati", "1.0.0-rc.88", "1.0.0-rc.89"))


class FakeGitHub:
    def __init__(self, pin, branches=(), pulls=()):
        self.pin, self.branches, self.pulls, self.calls = pin, set(branches), list(pulls), []

    def __call__(self, method, path, body=None):
        self.calls.append((method, path, body))
        if path.startswith("contents/"):
            return {"content": base64.b64encode(self.pin.encode()).decode()}
        if path.startswith("git/ref/heads/"):
            name = path[len("git/ref/heads/"):]
            if name == "main":
                return {"object": {"sha": "head"}}
            if name in self.branches:
                return {}
            raise cp_not_found(path)
        if path.startswith("git/commits"):
            return {"tree": {"sha": "tree"}} if method == "GET" else {"sha": "commit"}
        if path in ("git/blobs", "git/trees"):
            return {"sha": "sha"}
        if path == "pulls":
            return {"number": 12, "html_url": "https://example/pull/12"}
        if path.startswith("pulls?state=open"):
            return self.pulls
        return {}


def cp_not_found(path):
    import vendor_subchart
    return vendor_subchart.NotFound(path)


class ProposeTest(unittest.TestCase):
    def test_proposes_and_closes_older_proposals_for_the_same_environment(self):
        api = FakeGitHub("1.0.0-dev.89\n", pulls=[
            {"number": 5, "head": {"ref": "pin/staging-commons-services-1.0.0-dev.90"}},
            {"number": 6, "head": {"ref": "pin/ati-commons-services-1.0.0-rc.89"}}])
        with mock.patch.dict(os.environ, {"DRY_RUN": ""}):
            self.assertEqual(cp.propose_pin(api, "staging", "1.0.0-dev.91"), 0)
        tree = [body for method, path, body in api.calls if path == "git/trees"][0]
        self.assertEqual(tree["tree"][0]["path"], "environments/staging/commons-services.chart")
        refs = [body["ref"] for method, path, body in api.calls if path == "git/refs"]
        self.assertEqual(refs, ["refs/heads/pin/staging-commons-services-1.0.0-dev.91"])
        closed = [path for method, path, body in api.calls if method == "PATCH"]
        self.assertEqual(closed, ["pulls/5"])  # the prod proposal is left alone
        self.assertNotIn("merge", " ".join(path for method, path, body in api.calls))

    def test_nothing_to_do_when_already_pinned_or_proposed(self):
        self.assertEqual(cp.propose_pin(FakeGitHub("1.0.0-rc.89\n"), "ati", "1.0.0-rc.89"), 4)
        api = FakeGitHub("1.0.0-dev.58\n", branches={"pin/ati-commons-services-1.0.0-rc.89"})
        self.assertEqual(cp.propose_pin(api, "ati", "1.0.0-rc.89"), 4)
        self.assertFalse([call for call in api.calls if call[0] == "POST"])


ROOT = Path(__file__).resolve().parent.parent


class ProdPipelineTest(unittest.TestCase):
    def test_an_admin_approves_after_the_dry_run_and_before_the_delivery(self):
        pipeline = (ROOT / "ci/jenkins/prod-commons.Jenkinsfile").read_text(encoding="utf-8")
        dry, approve, deliver = (pipeline.index("DRY_RUN=1 bash scripts/ci/deliver_prod_commons.sh"),
                                 pipeline.index("submitter: 'admin'"),
                                 pipeline.index("sh 'bash scripts/ci/deliver_prod_commons.sh'"))
        self.assertLess(dry, approve)
        self.assertLess(approve, deliver)
        self.assertIn("name: 'PROD_BACKUP_REF'", pipeline)
        # Every stage that reaches ATI runs on the controller ATI allows; nothing on the build agents.
        self.assertEqual(pipeline.count("credentialsId: 'prod-commons-kubeconfig'"), 2)
        self.assertNotIn("oan-ci-deploy", pipeline)
        self.assertEqual(pipeline.count("agent { label 'ati-prod-deploy' }"), 4)

    def test_prod_runs_only_release_candidates_from_main(self):
        script = (ROOT / "scripts/ci/deliver_prod_commons.sh").read_text(encoding="utf-8")
        self.assertIn("-rc\\.[0-9]+$", script)
        self.assertIn('archive="repository/main/$name"', script)
        self.assertIn("--reset-values", script)
        upgrade = script.index('helm upgrade "$release" "$archive" "${flags[@]}" --atomic --wait')
        self.assertLess(script.index("PROD_BACKUP_REF to the backup"), upgrade)
        self.assertLess(script.index('kubectl create configmap pm-db-migration-done'), upgrade)
        self.assertLess(upgrade, script.index('kubectl create configmap "$record"'))
        # helm template has no --reset-values flag (found by the ATI dry run): it gets only the value files.
        for line in script.splitlines():
            if line.lstrip().startswith("helm template"):
                self.assertNotIn("${flags[@]}", line)
        # A LOCAL_TOOLS wrapper must not call itself (HELM_BIN="helm ..." recursed until bash crashed).
        self.assertIn('helm() { command ${HELM_BIN:-helm} "$@"; }', script)
        job = (ROOT / "ci/jenkins/jobs/oan-helm-prod-commons.xml").read_text(encoding="utf-8")
        self.assertIn("<scriptPath>ci/jenkins/prod-commons.Jenkinsfile</scriptPath>", job)
        self.assertIn("<includes>main</includes>", job)


if __name__ == "__main__":
    unittest.main()
