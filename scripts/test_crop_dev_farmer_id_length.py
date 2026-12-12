"""New Dev Crop mints 10-digit farmer IDs through its environment file, and staging sets no ID type.

The chart itself lives in the cropsown-regsitry repository; only the environment files are checked here.
"""
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


def id_generator(env):
    text = (ROOT / 'environments' / env / 'values' / 'cropsown.yaml').read_text(encoding='utf-8')
    return yaml.safe_load(text).get('registry', {}).get('idgenerator', {}).get('idGenerator', {})


class CropDevFarmerIdLengthTests(unittest.TestCase):
    def test_dev_overlay_sets_only_the_farmer_type(self):
        self.assertEqual(id_generator('dev')['appConfig'], {'idTypes': {'farmer': {'idLength': 10}}})

    def test_change_is_dev_only(self):
        self.assertNotIn('appConfig', id_generator('staging'))


if __name__ == '__main__':
    unittest.main()
