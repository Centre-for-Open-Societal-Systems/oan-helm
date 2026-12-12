"""Isolated template contracts; candidate promotion gates remain unconditional."""
from pathlib import Path
import tempfile
import unittest
import yaml
from validate import fingerprint

ROOT = Path(__file__).resolve().parents[1]


class RefactorContracts(unittest.TestCase):
    def test_chart_seal_rejects_windows_only_source_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            chart=Path(tmp)
            source=chart/'Chart.yaml'
            source.write_bytes(b'apiVersion: v2\r\nname: verification\r\n')
            with self.assertRaisesRegex(AssertionError,'repository LF line endings'):
                fingerprint(chart)
            source.write_bytes(b'apiVersion: v2\nname: verification\n')
            self.assertEqual(len(fingerprint(chart)),64)

    def test_master_data_images_are_pinned_and_seed_is_off(self):
        values = yaml.safe_load((ROOT/'charts/openg2p-commons-services/values.yaml').read_text(encoding='utf-8'))['master-data']
        for component, tag in (('masterDataAPI','0.0.0-develop.118'),('masterDataUi','0.0.0-develop.121')):
            self.assertEqual(values[component]['image']['tag'],tag)
            self.assertRegex(values[component]['image']['digest'],r'^sha256:[0-9a-f]{64}$')
        self.assertFalse(values['geoSeed']['enabled'])
        self.assertFalse(values['geoSeed']['load']['samples'])
        self.assertFalse(values['geoSeed']['autoPublish'])

    def test_only_staging_loads_the_pack_sample_people(self):
        load = lambda env: yaml.safe_load((ROOT/f'environments/{env}/values/commons-services.yaml').read_text(
            encoding='utf-8'))['master-data']['geoSeed']['load']
        self.assertTrue(load('staging')['samples'])
        self.assertFalse(load('dev')['samples'])
        # New Dev never loads geography on upgrade. Staging does only for a one-time cutover into an
        # empty master_data (11 Nov 2026; 8 Dec 2026, Gen1 codes); a follow-up sets it back to false.
        self.assertFalse(load('dev')['geo'])

    def test_seed_image_is_the_recorded_eth_oan_build(self):
        # The newest release-train manifest that records the seed image.
        manifests = sorted(ROOT.glob('releases/1.0.0-dev.*.yaml'),key=lambda p:int(p.stem.rsplit('.',1)[1]),reverse=True)
        recorded = next(c['masterDataSeedImage'] for m in manifests
                        for c in yaml.safe_load(m.read_text(encoding='utf-8'))['charts']
                        if c['name']=='openg2p-commons-services' and 'masterDataSeedImage' in c)
        values = yaml.safe_load((ROOT/'charts/openg2p-commons-services/values.yaml').read_text(encoding='utf-8'))['master-data']
        self.assertEqual(values['geoSeed']['image']['repository'],recorded['repository'])
        self.assertEqual(values['geoSeed']['image']['tag'],recorded['tag']+'@'+recorded['digest'])
        self.assertEqual(values['geoSeed']['countryPack'],recorded['countryPack'])
        # The seed loader must come from the same Master Data build as the API.
        base = recorded['base'].split('@')[0]
        self.assertEqual(base.rsplit(':',1)[1],values['masterDataAPI']['image']['tag'])

if __name__=='__main__': unittest.main()


if __name__=='__main__': unittest.main()
