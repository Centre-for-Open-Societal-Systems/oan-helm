"""New Dev Crop mints 10-digit farmer IDs; every other ID type and the pool settings are unchanged.

Crop's id generator gets its `farmer` type (12 digits) from the id-generator subchart default, not from
the Crop chart. Helm deep-merges maps in the order: id-generator subchart defaults, the openg2p-registry
chart values, the Crop chart values, then the environment overlay passed with -f. This reproduces that
merge from the vendored archive and the files in the repository, so no cluster or helm binary is needed.
"""
import copy
import io
from pathlib import Path
import tarfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
CROP_CHART = ROOT / 'charts' / 'openg2p-cropsown-registry'
DEV_OVERLAY = ROOT / 'environments' / 'dev' / 'values' / 'cropsown.yaml'
STAGING_OVERLAY = ROOT / 'environments' / 'staging' / 'values' / 'cropsown.yaml'


def merge(base, over):
    """Helm's coalescing for maps: the override wins key by key, nested maps merge."""
    out = copy.deepcopy(base)
    for key, value in over.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = merge(out[key], value)
        else:
            out[key] = copy.deepcopy(value)
    return out


def load(path):
    return yaml.safe_load(path.read_text(encoding='utf-8')) or {}


def registry_archive():
    return next((CROP_CHART / 'charts').glob('openg2p-registry-*.tgz')).read_bytes()


def idgenerator_layers():
    """The `idGenerator` values of Crop's id generator at each Helm layer, lowest precedence first."""
    with tarfile.open(fileobj=io.BytesIO(registry_archive()), mode='r:gz') as tar:
        def read(suffix):
            member = next(m for m in tar.getmembers() if m.name.endswith(suffix))
            return yaml.safe_load(tar.extractfile(member).read())
        registry_values = read('openg2p-registry/values.yaml')
        subchart_values = read('openg2p-registry/charts/openg2p-id-generator/values.yaml')
    return [
        subchart_values['idGenerator'],
        registry_values['idgenerator']['idGenerator'],
        load(CROP_CHART / 'values.yaml')['registry']['idgenerator']['idGenerator'],
    ]


def effective(overlay=None):
    result = {}
    for layer in idgenerator_layers():
        result = merge(result, layer)
    if overlay is not None:
        result = merge(result, load(overlay)['registry']['idgenerator']['idGenerator'])
    return result


class CropDevFarmerIdLengthTests(unittest.TestCase):
    def test_default_precedence_gives_crop_a_twelve_digit_farmer(self):
        types = effective()['appConfig']['idTypes']
        self.assertEqual(types['farmer']['idLength'], 12)

    def test_dev_overlay_sets_only_the_farmer_type(self):
        overlay_types = load(DEV_OVERLAY)['registry']['idgenerator']['idGenerator']['appConfig']
        self.assertEqual(overlay_types, {'idTypes': {'farmer': {'idLength': 10}}})

    def test_new_dev_crop_farmer_is_ten_digits(self):
        self.assertEqual(effective(DEV_OVERLAY)['appConfig']['idTypes']['farmer']['idLength'], 10)

    def test_other_id_types_are_unchanged(self):
        before = effective()['appConfig']['idTypes']
        after = effective(DEV_OVERLAY)['appConfig']['idTypes']
        self.assertEqual(set(before), set(after))
        for name in before:
            if name != 'farmer':
                self.assertEqual(after[name], before[name], name)
        for name in ('cropsown', 'production', 'cluster', 'infestation'):
            self.assertEqual(after[name]['idLength'], 5, name)
        self.assertEqual(after['household']['idLength'], 10)

    def test_pool_and_filter_settings_are_unchanged(self):
        before = effective()['appConfig']
        after = effective(DEV_OVERLAY)['appConfig']
        for key in set(before) | set(after):
            if key != 'idTypes':
                self.assertEqual(after.get(key), before.get(key), key)
        for key in ('poolMinThreshold', 'poolGenerationBatchSize', 'poolCheckIntervalSeconds'):
            self.assertIn(key, after)

    def test_change_is_dev_only(self):
        staging = load(STAGING_OVERLAY)
        generator = staging.get('registry', {}).get('idgenerator', {}).get('idGenerator', {})
        self.assertNotIn('appConfig', generator)
        farmer_chart = load(ROOT / 'charts' / 'openg2p-farmer-registry' / 'values.yaml')
        types = farmer_chart['registry']['idgenerator']['idGenerator']['appConfig']['idTypes']
        self.assertEqual(types['farmer']['idLength'], 12)

    def test_overlay_adds_no_twelve_digit_override_and_keeps_lf(self):
        overlay_text = DEV_OVERLAY.read_text(encoding='utf-8')
        self.assertNotIn('idLength: 12', overlay_text)
        self.assertNotIn(chr(13), overlay_text)


if __name__ == '__main__':
    unittest.main()
