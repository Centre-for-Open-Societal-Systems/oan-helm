"""The staff portal tile icon Job recognises the icon the bundled charts register their tiles with.

The Job's trigger replaces that icon by its md5 (staffPortalTileIcons.defaultIconMd5). A bundled chart that starts to
send another icon would bring it back on the portal unnoticed.
"""
import hashlib
import json
import re
import tarfile
import unittest
from pathlib import Path

import yaml

CHART = Path(__file__).resolve().parents[1] / "charts/openg2p-commons-services"
CONFIG = yaml.safe_load((CHART / "values.yaml").read_text(encoding="utf-8"))["staffPortalTileIcons"]


def registered_icons():
    """{chart archive: md5 of the icon in its IAM registration payload}"""
    found = {}
    for archive in sorted((CHART / "charts").glob("*.tgz")):
        with tarfile.open(archive) as tar:
            for member in tar.getmembers():
                if re.fullmatch(r"[^/]+/files/iam-registration/payload\.json", member.name):
                    icon = json.load(tar.extractfile(member)).get("icon_base64") or ""
                    found[archive.name] = hashlib.md5(icon.encode()).hexdigest()
    return found


class TileIcons(unittest.TestCase):
    def test_every_bundled_chart_sends_the_icon_the_trigger_replaces(self):
        icons = registered_icons()
        self.assertTrue(any(name.startswith("openg2p-master-data-") for name in icons), icons)
        self.assertEqual({name: CONFIG["defaultIconMd5"] for name in icons}, icons)

    def test_the_job_passes_the_md5_to_the_script(self):
        template = (CHART / "templates/staff-portal-tile-icons.yaml").read_text(encoding="utf-8")
        self.assertIn("name: DEFAULT_ICON_MD5, value: {{ $c.defaultIconMd5", template)


if __name__ == "__main__":
    unittest.main()
