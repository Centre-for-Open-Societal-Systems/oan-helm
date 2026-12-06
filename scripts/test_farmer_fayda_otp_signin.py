"""Verify with Fayda offers a one-time code on New Dev and staging, and keeps the PIN.

The farmer chart's registrant-auth hook writes `registrantAuth.acrValues` to the shared eSignet client
(esignet.client_detail.acr_values). eSignet maps mosip:idp:acr:generated-code to OTP and
mosip:idp:acr:static-code to PIN, and its sign-in page offers the client's methods in that order.
The chart default is the PIN alone, so each environment overlay sets both.
"""
from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
CHART_VALUES = ROOT / 'charts' / 'openg2p-farmer-registry' / 'values.yaml'
OVERLAYS = {
    'dev': ROOT / 'environments' / 'dev' / 'values' / 'farmer.yaml',
    'staging': ROOT / 'environments' / 'staging' / 'values' / 'farmer.yaml',
}
OTP = 'mosip:idp:acr:generated-code'
PIN = 'mosip:idp:acr:static-code'


def load(path):
    return yaml.safe_load(path.read_text(encoding='utf-8')) or {}


class FaydaOtpSignIn(unittest.TestCase):
    def test_chart_template_writes_the_acr_values(self):
        template = (ROOT / 'charts' / 'openg2p-farmer-registry' / 'templates' / 'registrant-auth.yaml').read_text(encoding='utf-8')
        self.assertIn('toJson $v.acrValues', template)
        self.assertIn('acr_values = EXCLUDED.acr_values', template)

    def test_each_environment_offers_the_code_first_and_keeps_the_pin(self):
        for env, path in OVERLAYS.items():
            with self.subTest(env=env):
                auth = load(path)['registrantAuth']
                self.assertTrue(auth['enabled'])
                self.assertEqual(auth['acrValues'], [OTP, PIN])

    def test_chart_default_is_unchanged(self):
        self.assertEqual(load(CHART_VALUES)['registrantAuth']['acrValues'], [PIN])


if __name__ == '__main__':
    unittest.main()
