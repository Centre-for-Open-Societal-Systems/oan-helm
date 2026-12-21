"""Verify Livestock and Crop staff search match_fields include Fayda FAN and exclude FIN."""
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_MATCH_FIELDS = [
    "foundational_id",
    "link_foundational_id",
    "fayda_fan_id",
]


def _load(rel_path: str) -> dict:
    return yaml.safe_load((ROOT / rel_path).read_text(encoding="utf-8"))


class AggregationStaffMatchFieldsTests(unittest.TestCase):
    def test_chart_default_and_staging_configure_fan_only_match_fields(self):
        for rel_path in (
            "charts/openg2p-commons-services/values.yaml",
            "environments/staging/values/commons-services.yaml",
        ):
            registries = _load(rel_path)["aggregation-api"]["catalog"]["registries"]
            for code in ("LIVESTOCK_REGISTRY", "CROPSOWN_REGISTRY"):
                with self.subTest(file=rel_path, registry=code):
                    match_fields = registries[code]["staff_api"]["match_fields"]
                    self.assertEqual(match_fields, EXPECTED_MATCH_FIELDS)
                    self.assertNotIn("fayda_fin", match_fields)

    def test_dev_overlay_inherits_chart_default_staff_api_match_fields(self):
        registries = _load("environments/dev/values/commons-services.yaml")[
            "aggregation-api"
        ]["catalog"]["registries"]
        for code in ("LIVESTOCK_REGISTRY", "CROPSOWN_REGISTRY"):
            with self.subTest(registry=code):
                self.assertNotIn("staff_api", registries[code])


if __name__ == "__main__":
    unittest.main()
