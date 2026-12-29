"""Verify the Garage S3 route in the pinned New Dev commons-services chart."""

import subprocess
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEV = ROOT / 'environments/dev'


class DevGarageRoute(unittest.TestCase):
    def test_garage_and_existing_minio_hosts_use_the_development_gateway(self):
        version = (DEV / 'commons-services.chart').read_text(encoding='utf-8').strip()
        archive = ROOT / 'repository' / f'openg2p-commons-services-{version}.tgz'
        manifest = subprocess.check_output([
            'helm', 'template', 'commons-services', str(archive),
            '--namespace', 'commons', '--values', str(DEV / 'values/commons-services.yaml'),
            '--show-only', 'templates/object-store/virtualservice.yaml',
        ], text=True, encoding='utf-8')
        route = yaml.safe_load(manifest)
        self.assertEqual(route['kind'], 'VirtualService')
        self.assertEqual(route['metadata']['name'], 'commons-services-object-store-api')
        self.assertEqual(route['spec']['gateways'], ['istio-system/development'])
        self.assertEqual(route['spec']['hosts'], [
            'minio-farmer.development.oanstaging.com',
            'garage.development.oanstaging.com',
        ])
        self.assertEqual(route['spec']['http'][0]['route'][0]['destination'], {
            'host': 'commons-garage',
            'port': {'number': 3900},
        })
