import importlib.util
import io
import json
import shutil
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

import publish_channels

CI = Path(__file__).resolve().parent / "ci" / "publish_chart.py"
spec = importlib.util.spec_from_file_location("publish_chart", CI)
publish_chart = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publish_chart)


def write_archive(path, name, version):
    path.parent.mkdir(parents=True, exist_ok=True)
    body = yaml.safe_dump({"apiVersion": "v2", "name": name, "version": version, "annotations": {
        "oan.org/source-repository": "example/repo", "oan.org/source-commit": "a" * 40,
        "oan.org/source-subject": "Change the form", "oan.org/release-name": "farmer-registry",
        "oan.org/release-namespace": "farmer"}}).encode()
    values = yaml.safe_dump({"registry": {"staffApi": {"image": {
        "repository": "ecr/openg2p/farmer-registry/staff-api", "tag": f"{version}@sha256:{'b' * 64}"}}},
        "dashboards": {"repository": "https://github.com/x/y.git", "tag": "v1"}, "unset": {"repository": "", "tag": ""}}).encode()
    with tarfile.open(path, "w:gz") as tar:
        for file_name, content in (("Chart.yaml", body), ("values.yaml", values)):
            info = tarfile.TarInfo(f"{name}/{file_name}")
            info.size = len(content)
            tar.addfile(info, io.BytesIO(content))


class PublishChannelsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "releases").mkdir()
        self.changelog = []
        for patcher in (
            mock.patch.object(publish_channels, "ROOT", self.root),
            mock.patch.object(publish_channels, "PUBLIC", self.root / "repository"),
            mock.patch.object(publish_channels, "SEALS", self.root / "releases/channels.json"),
            mock.patch.object(publish_channels, "HISTORY", self.root / "releases/history"),
            mock.patch.object(publish_channels, "CURRENT", self.root / "releases/channels-current.yaml"),
            mock.patch.object(publish_channels, "write_changelog", self.changelog.append),
        ):
            patcher.start()
            self.addCleanup(patcher.stop)
        self.addCleanup(self.tmp.cleanup)

    def archive(self, channel, version, name="farmer"):
        path = self.root / "repository" / channel / f"{name}-{version}.tgz"
        write_archive(path, name, version)
        return path

    def test_empty_channels_get_an_index(self):
        self.assertEqual(publish_channels.main(), [])
        for channel in publish_channels.CHANNELS:
            self.assertTrue((self.root / "repository" / channel / "index.yaml").exists())

    def test_new_archive_is_indexed_sealed_and_logged(self):
        self.archive("develop", "0.0.0-develop.7")
        published = publish_channels.main()
        self.assertEqual(len(published), 1)
        index = yaml.safe_load((self.root / "repository/develop/index.yaml").read_text())
        self.assertEqual(index["entries"]["farmer"][0]["urls"], ["farmer-0.0.0-develop.7.tgz"])
        seals = json.loads((self.root / "releases/channels.json").read_text())
        self.assertIn("develop/farmer-0.0.0-develop.7.tgz", seals)
        self.assertIn("Change the form (example/repo@aaaaaaaaaaaa)", self.changelog[0])

    def test_history_records_images_and_the_way_back(self):
        self.archive("develop", "0.0.0-develop.7")
        publish_channels.main()
        text = (self.root / "releases/history/develop/farmer.md").read_text()
        self.assertIn("`registry.staffApi.image` | `ecr/openg2p/farmer-registry/staff-api:0.0.0-develop.7@sha256:", text)
        self.assertNotIn("github.com/x/y", text)
        self.assertIn("helm upgrade farmer-registry https://raw.githubusercontent.com/", text)
        self.assertIn("repository/develop/farmer-0.0.0-develop.7.tgz -n farmer --reset-values "
                      "-f helm/environments/dev/values.yaml", text)

    def test_history_is_newest_first_with_a_compare_link(self):
        self.archive("develop", "0.0.0-develop.7")
        publish_channels.main()
        self.archive("develop", "0.0.0-develop.10")
        publish_channels.main()
        text = (self.root / "releases/history/develop/farmer.md").read_text()
        self.assertLess(text.index("## 0.0.0-develop.10"), text.index("## 0.0.0-develop.7"))
        self.assertEqual(text.count("# farmer: develop history"), 1)
        self.assertIn("Changes since 0.0.0-develop.7: https://github.com/example/repo/compare/", text)

    def test_current_lists_the_highest_version_per_channel(self):
        self.archive("develop", "0.0.0-develop.9")
        self.archive("develop", "0.0.0-develop.10")
        publish_channels.main()
        current = yaml.safe_load((self.root / "releases/channels-current.yaml").read_text())
        self.assertEqual(current["develop"], {"farmer": "0.0.0-develop.10"})

    def test_a_staging_version_is_newer_than_every_rc_of_the_same_release(self):
        self.archive("staging", "1.0.0-rc.553")
        self.archive("staging", "1.0.0-staging.1")
        publish_channels.main()
        current = yaml.safe_load((self.root / "releases/channels-current.yaml").read_text())
        self.assertEqual(current["staging"], {"farmer": "1.0.0-staging.1"})

    def test_a_main_build_has_its_own_channel(self):
        self.archive("main", "1.0.15-main.3")
        publish_channels.main()
        current = yaml.safe_load((self.root / "releases/channels-current.yaml").read_text())
        self.assertEqual(current["main"], {"farmer": "1.0.15-main.3"})
        text = (self.root / "releases/history/main/farmer.md").read_text()
        self.assertIn("repository/main/farmer-1.0.15-main.3.tgz -n farmer --reset-values "
                      "-f helm/environments/prod/values.yaml", text)

    def test_an_application_release_candidate_is_indexed_in_main(self):
        self.archive("main", "0.0.1-rc.2")
        publish_channels.main()
        current = yaml.safe_load((self.root / "releases/channels-current.yaml").read_text())
        self.assertEqual((current["main"], current["staging"]), ({"farmer": "0.0.1-rc.2"}, {}))

    def test_open_agri_stack_archive_is_indexed_and_kept_out_of_develop_and_staging(self):
        self.archive("agristack", "1.0.15-agristack.37")
        publish_channels.main()
        current = yaml.safe_load((self.root / "releases/channels-current.yaml").read_text())
        self.assertEqual(current["agristack"], {"farmer": "1.0.15-agristack.37"})
        self.assertEqual(current["develop"], {})
        self.assertEqual(current["staging"], {})
        self.assertTrue((self.root / "repository/agristack/index.yaml").exists())
        self.assertTrue((self.root / "repository/agristack/SHA256SUMS").exists())
        text = (self.root / "releases/history/agristack/farmer.md").read_text()
        self.assertIn("repository/agristack/farmer-1.0.15-agristack.37.tgz", text)
        self.assertIn("This chart is not for New Dev, staging or ATI", text)
        self.assertIn("-f <values file of the Open Agri Stack server>", text)
        self.assertNotIn("environments/", text)

    def test_agristack_version_is_refused_in_every_other_channel(self):
        for channel in ("develop", "staging", "main", "release"):
            with self.subTest(channel=channel):
                self.archive(channel, "1.0.15-agristack.37")
                with self.assertRaisesRegex(AssertionError, "does not belong"):
                    publish_channels.main()
                shutil.rmtree(self.root / "repository" / channel)

    def test_second_run_changes_nothing(self):
        self.archive("staging", "1.0.0-rc.9")
        publish_channels.main()
        index = (self.root / "repository/staging/index.yaml").read_bytes()
        self.assertEqual(publish_channels.main(), [])
        self.assertEqual((self.root / "repository/staging/index.yaml").read_bytes(), index)

    def test_version_must_belong_to_its_channel(self):
        self.archive("release", "1.0.0-rc.9")
        with self.assertRaisesRegex(AssertionError, "does not belong"):
            publish_channels.main()

    def test_file_name_must_match_the_chart(self):
        path = self.archive("develop", "0.0.0-develop.7")
        shutil.move(path, path.with_name("farmer-0.0.0-develop.8.tgz"))
        with self.assertRaisesRegex(AssertionError, "holds chart"):
            publish_channels.main()

    def test_published_archive_cannot_change_or_disappear(self):
        path = self.archive("release", "1.0.0")
        publish_channels.main()
        path.write_bytes(b"other")
        with self.assertRaisesRegex(AssertionError, "changed after"):
            publish_channels.main()
        path.unlink()
        with self.assertRaisesRegex(AssertionError, "must not disappear"):
            publish_channels.main()


class PublishChartTest(unittest.TestCase):
    def test_channel_follows_from_the_version(self):
        for file_name, expected in (
            ("openg2p-farmer-registry-0.0.0-develop.812.tgz", "repository/develop/"),
            ("openg2p-farmer-registry-1.0.2-rc.812.tgz", "repository/staging/"),
            ("openg2p-farmer-registry-1.0.0-staging.12.tgz", "repository/staging/"),
            ("openg2p-farmer-registry-1.0.15-main.3.tgz", "repository/main/"),
            ("openg2p-farmer-registry-1.0.2.tgz", "repository/release/"),
        ):
            self.assertEqual(publish_chart.target_path(file_name)[0], expected + file_name)

    def test_feature_versions_are_not_published(self):
        for file_name in ("x-0.0.0-fix-form.12.tgz", "x-1.0.0-dev.5.tgz", "readme.txt"):
            with self.assertRaises(ValueError):
                publish_chart.target_path(file_name)

    def test_missing_token_stops_before_any_request(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "x-1.0.0.tgz"
            archive.write_bytes(b"chart")
            with mock.patch.dict("os.environ", {}, clear=True), mock.patch("sys.stderr", io.StringIO()):
                self.assertEqual(publish_chart.main(["publish_chart.py", str(archive)]), 3)


if __name__ == "__main__":
    unittest.main()
