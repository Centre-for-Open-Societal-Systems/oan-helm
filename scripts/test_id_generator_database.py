"""Each registry's ID generator database, as its environment file sets it.

The chart names the database <release>_idgenerator with user <release>_idgenerator_user. Only New Dev Farmer
runs on an older name, so it is pinned; every other registry and environment keeps the chart default.
The chart tests in each registry repository assert the rendered DB_NAME.
"""
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRIES = ('farmer', 'cropsown', 'livestock', 'da')
PINNED = {('dev', 'farmer'): {'idGeneratorDB': 'farmer_registry_idgen', 'idGeneratorDBUser': 'farmer_registry_idgen_user'}}


def id_generator_global(env, registry):
    text = (ROOT / 'environments' / env / 'values' / (registry + '.yaml')).read_text(encoding='utf-8')
    return (yaml.safe_load(text).get('registry', {}).get('idgenerator', {}).get('global') or {})


class IdGeneratorDatabaseTests(unittest.TestCase):
    def test_every_registry_and_environment_sets_exactly_what_is_expected(self):
        for env in ('dev', 'staging'):
            for registry in REGISTRIES:
                with self.subTest(env=env, registry=registry):
                    self.assertEqual(id_generator_global(env, registry), PINNED.get((env, registry), {}))

    def test_dev_farmer_uses_the_chart_default_image(self):
        path = ROOT / 'environments/dev/values/farmer.yaml'
        values = yaml.safe_load(path.read_text(encoding='utf-8'))
        self.assertNotIn('image', values['registry']['idgenerator']['idGenerator'])


if __name__ == '__main__':
    unittest.main()
