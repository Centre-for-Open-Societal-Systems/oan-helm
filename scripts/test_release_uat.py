"""Tests for scripts/ci/release_uat.py."""

import hashlib
import importlib.util
import io
from pathlib import Path
import tarfile
import unittest
from unittest import mock
import urllib.error

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("release_uat_under_test", ROOT / "scripts/ci/release_uat.py")
release_uat = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release_uat)

COMMIT = "a" * 40
MAIN = "m" * 40
VERSION = "0.0.1-rc.7"


def archive(chart, commit=COMMIT):
    data = io.BytesIO()
    text = ("name: %s\nannotations:\n  oan.org/source-commit: %s\n" % (chart, commit)).encode("utf-8")
    with tarfile.open(fileobj=data, mode="w:gz") as bundle:
        member = tarfile.TarInfo("%s/Chart.yaml" % chart)
        member.size = len(text)
        bundle.addfile(member, io.BytesIO(text))
    return data.getvalue()


def refused(code):
    return urllib.error.HTTPError("https://example.test", code, "refused", {}, None)


class GitHub:
    """Answers release_uat.api and keeps the calls."""

    def __init__(self, open_pulls=(), branch_exists=False):
        self.open_pulls, self.branch_exists, self.calls = list(open_pulls), branch_exists, []

    def __call__(self, token, method, path, body=None):
        self.calls.append((method, path.split("?")[0], body))
        if method == "GET" and path.startswith("pulls"):
            return self.open_pulls
        if path == "git/refs" and self.branch_exists:
            raise refused(422)
        if path == "pulls":
            return {"html_url": "https://example.test/pull/1"}
        return {"sha": "new", "tree": {"sha": "base"}}

    def body(self, path):
        return [body for method, called, body in self.calls if method == "POST" and called == path]


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.files = {
            "repository/staging/app-%s.tgz" % VERSION: archive("app"),
            "repository/staging/gw-%s.tgz" % VERSION: archive("gw"),
            "environments/ati/app.chart": b"0.0.1-staging.6 old\n",
        }

    def pin(self, chart):
        data = self.files["repository/staging/%s-%s.tgz" % (chart, VERSION)]
        return "%s %s" % (VERSION, hashlib.sha256(data).hexdigest())

    def release(self, github=None, env=None, version=VERSION, tree="tree"):
        self.github = github or GitHub()
        with mock.patch.object(release_uat, "read", side_effect=lambda commit, path: self.files.get(path)), \
                mock.patch.object(release_uat, "api", self.github), \
                mock.patch("sys.stdout", new_callable=io.StringIO) as out:
            code = release_uat.release(
                ["app", "gw"], version, "repo main " + COMMIT, "Then run install.sh.",
                {"GH_TOKEN": "secret-token"} if env is None else env, MAIN, tree, {COMMIT: "tree"}.get,
            )
        self.output = out.getvalue()
        return code

    def test_one_pull_request_moves_every_pin(self):
        self.assertEqual(self.release(), 0)
        tree = self.github.body("git/trees")[0]
        self.assertEqual({item["path"]: item["content"] for item in tree["tree"]}, {
            "environments/ati/app.chart": self.pin("app") + "\n", "environments/ati/gw.chart": self.pin("gw") + "\n"})
        self.assertEqual(self.github.body("git/commits")[0]["parents"], [MAIN])
        pull = self.github.body("pulls")[0]
        self.assertEqual((pull["title"], pull["head"], pull["base"]),
                         ("release(uat): app 0.0.1-rc.7", "uat/app-0.0.1-rc.7", "main"))
        self.assertIn("- app: 0.0.1-staging.6 -> 0.0.1-rc.7\n- gw: nothing -> 0.0.1-rc.7", pull["body"])
        self.assertTrue(pull["body"].endswith("Then run install.sh."))
        self.assertNotIn("secret-token", self.output)

    def test_nothing_to_do_when_uat_is_already_there(self):
        for chart in ("app", "gw"):
            self.files["environments/ati/%s.chart" % chart] = (self.pin(chart) + "\n").encode("utf-8")
        self.assertEqual(self.release(), 0)
        self.assertEqual(self.github.calls, [])

    def test_a_chart_of_another_source_tree_is_refused(self):
        with self.assertRaisesRegex(ValueError, "another source tree"):
            self.release(tree="other")
        self.assertEqual(self.github.calls, [])

    def test_a_chart_without_a_source_commit_is_refused(self):
        self.files["repository/staging/gw-%s.tgz" % VERSION] = archive("gw", "unknown")
        with self.assertRaisesRegex(ValueError, "another source tree"):
            self.release()

    def test_an_unpublished_chart_is_refused(self):
        del self.files["repository/staging/gw-%s.tgz" % VERSION]
        with self.assertRaisesRegex(ValueError, "publish the chart first"):
            self.release()

    def test_only_a_release_candidate_goes_to_uat(self):
        for version in ("0.0.1-staging.7", "0.0.1", "0.0.1-rc.7x"):
            with self.subTest(version=version), self.assertRaisesRegex(ValueError, "not a release candidate"):
                self.release(version=version)

    def test_an_open_pull_request_is_not_opened_twice(self):
        self.assertEqual(self.release(GitHub(open_pulls=[{"html_url": "https://example.test/pull/9"}])), 0)
        self.assertIn("pull/9", self.output)
        self.assertEqual([call for call in self.github.calls if call[0] == "POST"], [])

    def test_a_branch_left_by_a_stopped_run_still_gets_its_pull_request(self):
        self.assertEqual(self.release(GitHub(branch_exists=True)), 0)
        self.assertEqual(len(self.github.body("pulls")), 1)

    def test_dry_run_needs_no_token_and_writes_nothing(self):
        self.assertEqual(self.release(env={"DRY_RUN": "1"}), 0)
        self.assertEqual(self.github.calls, [])

    def test_no_token_gives_3(self):
        self.assertEqual(self.release(env={}), 3)
        self.assertEqual(self.github.calls, [])


class ReadTests(unittest.TestCase):
    def test_only_a_missing_file_reads_as_none(self):
        with mock.patch.object(release_uat.urllib.request, "urlopen", side_effect=refused(404)):
            self.assertIsNone(release_uat.read(MAIN, "x"))
        with mock.patch.object(release_uat.urllib.request, "urlopen", side_effect=refused(503)):
            with self.assertRaises(urllib.error.HTTPError):
                release_uat.read(MAIN, "x")


if __name__ == "__main__":
    unittest.main()
