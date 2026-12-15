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
DEV_FARMER_VALUES = ROOT / 'environments/dev/values/farmer.yaml'
DEV_FARMER_IMAGE = {
    'repository': 'registry.gitlab.com/openg2p/platform-services/id-generator/openg2p-id-generator',
    'tag': '0.0.0-develop.42',
    'pullPolicy': 'IfNotPresent',
}


def id_generator_global(env, registry):
    text = (ROOT / 'environments' / env / 'values' / (registry + '.yaml')).read_text(encoding='utf-8')
    return (yaml.safe_load(text).get('registry', {}).get('idgenerator', {}).get('global') or {})


class IdGeneratorDatabaseTests(unittest.TestCase):
    def test_every_registry_and_environment_sets_exactly_what_is_expected(self):
        for env in ('dev', 'staging'):
            for registry in REGISTRIES:
                with self.subTest(env=env, registry=registry):
                    self.assertEqual(id_generator_global(env, registry), PINNED.get((env, registry), {}))

    def test_only_dev_farmer_pins_the_live_image(self):
        def image(path):
            values = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
            registry = values.get('registry')
            if not isinstance(registry, dict):
                return {}
            return registry.get('idgenerator', {}).get('idGenerator', {}).get('image', {})

        self.assertEqual(image(DEV_FARMER_VALUES), DEV_FARMER_IMAGE)
        for path in sorted((ROOT / 'environments').glob('*/values/**/*.yaml')):
            if path != DEV_FARMER_VALUES:
                with self.subTest(values=path.relative_to(ROOT)):
                    pin = image(path)
                    self.assertNotEqual(
                        (pin.get('repository'), pin.get('tag')),
                        (DEV_FARMER_IMAGE['repository'], DEV_FARMER_IMAGE['tag']),
                    )


if __name__ == '__main__':
    unittest.main()
