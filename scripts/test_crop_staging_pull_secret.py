"""Staging Crop's Deployments name cropsown-ecr at pod level, so that is the secret the release must refresh."""
from pathlib import Path
import unittest

import yaml

OVERLAY = Path(__file__).resolve().parents[1] / 'environments' / 'staging' / 'values' / 'cropsown.yaml'


class CropStagingPullSecretTests(unittest.TestCase):
    def test_release_refreshes_the_secret_the_deployments_name(self):
        pull = yaml.safe_load(OVERLAY.read_text(encoding='utf-8'))['ecrPullSecret']
        self.assertTrue(pull['enabled'])
        self.assertEqual(pull.get('name'), 'cropsown-ecr')


if __name__ == '__main__':
    unittest.main()
