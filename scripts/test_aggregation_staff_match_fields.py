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
    def test_chart_default_configures_fan_only_match_fields(self):
        registries = _load("charts/openg2p-commons-services/values.yaml")[
            "aggregation-api"
        ]["catalog"]["registries"]
        for code in ("LIVESTOCK_REGISTRY", "CROPSOWN_REGISTRY"):
            with self.subTest(registry=code):
                match_fields = registries[code]["staff_api"]["match_fields"]
                self.assertEqual(match_fields, EXPECTED_MATCH_FIELDS)
                self.assertNotIn("fayda_fin", match_fields)

    def test_new_dev_does_not_override_chart_default_match_fields(self):
        registries = _load("environments/dev/values/commons-services.yaml")[
            "aggregation-api"
        ]["catalog"]["registries"]
        for code in ("LIVESTOCK_REGISTRY", "CROPSOWN_REGISTRY"):
            with self.subTest(registry=code):
                self.assertNotIn("staff_api", registries[code])


if __name__ == "__main__":
    unittest.main()
