"""Exercise the partner onboarding job against a fake Partner Management, without a live cluster."""
import base64
import importlib.util
import json
import re
import sys
import threading
import unittest
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "addons/commons-partners/files/onboard_partners.py"
spec = importlib.util.spec_from_file_location("onboard_partners", source)
onboard = importlib.util.module_from_spec(spec)
previous_bytecode_setting = sys.dont_write_bytecode
try:
    sys.dont_write_bytecode = True
    spec.loader.exec_module(onboard)
finally:
    sys.dont_write_bytecode = previous_bytecode_setting


KEY = {"public_key": "-----BEGIN PUBLIC KEY-----\nfixture\n-----END PUBLIC KEY-----", "kid": "staff-portal-2026-11",
       "algorithm": "RS256"}


class FakePartnerManager:
    """The answers Partner Management gives (shapes taken from a live staff-portal-api)."""

    def __init__(self):
        self.partners = {}
        self.requests = {}
        self.calls = []
        self.keys = {}
        self.unavailable = 0
        self.race = False
        self.policies = {}


class OnboardingTests(unittest.TestCase):
    def setUp(self):
        pm = self.pm = FakePartnerManager()
        owner = self

        class Fixture(BaseHTTPRequestHandler):
            def log_message(self, *_args):
                pass

            def reply(self, status, payload):
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(payload).encode())

            def do_GET(self):
                url = urlsplit(self.path)
                pm.calls.append(("GET", url.path))
                owner.assertEqual(self.headers["Authorization"], "Bearer fixture-token")
                if pm.unavailable:
                    pm.unavailable -= 1
                    return self.reply(503, {})
                if url.path == "/partners/requests":
                    query = {k: v[0] for k, v in parse_qs(url.query).items()}
                    found = [r for r in pm.requests.values()
                             if all(r.get(k) == v for k, v in query.items())]
                    return self.reply(200, {"count": len(found), "requests": found})
                partner_id = url.path.removeprefix("/partners/")
                if partner_id.endswith("/keys"):
                    return self.reply(200, pm.keys.get(partner_id[:-len("/keys")], []))
                if partner_id.endswith("/policies"):
                    return self.reply(200, pm.policies.get(partner_id[:-len("/policies")], []))
                if partner_id in pm.partners:
                    return self.reply(200, pm.partners[partner_id])
                self.reply(404, {"errors": [{"code": "PM-PRT-404", "message": "not found"}]})

            def do_POST(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                pm.calls.append(("POST", self.path))
                if self.path == "/token":
                    form = parse_qs(body.decode())
                    owner.assertEqual(form["client_id"], ["commons-services-staff-portal"])
                    owner.assertEqual(form["client_secret"], ["fixture-secret"])
                    return self.reply(200, {"access_token": "fixture-token"})
                owner.assertEqual(self.headers["Authorization"], "Bearer fixture-token")
                if self.path == "/partners/requests/onboarding":
                    wanted = json.loads(body)
                    owner.assertEqual(wanted["keys"], [KEY])
                    if pm.race:
                        pm.partners[wanted["partner_id"]] = {"partner_id": wanted["partner_id"], "status": "active"}
                    if wanted["partner_id"] in pm.partners:
                        return self.reply(400, {"errors": [{"code": "PM-PRT-409", "message": "already exists"}]})
                    request_id = str(uuid.uuid4())
                    pm.partners[wanted["partner_id"]] = {"partner_id": wanted["partner_id"], "status": "created"}
                    pm.requests[request_id] = {"id": request_id, "partner_id": wanted["partner_id"],
                                               "request_type": "onboarding", "status": "created",
                                               "policies": wanted.get("policies", [])}
                    return self.reply(201, pm.requests[request_id])
                if self.path == "/partners/requests/policy":
                    wanted = json.loads(body)
                    request_id = str(uuid.uuid4())
                    pm.requests[request_id] = {"id": request_id, "partner_id": wanted["partner_id"],
                                               "request_type": "policy", "status": "created",
                                               "policies": wanted["policies"]}
                    return self.reply(201, pm.requests[request_id])
                if self.path == "/partners/requests/key-update":
                    wanted = json.loads(body)
                    owner.assertEqual(wanted["keys"], [KEY])
                    request_id = str(uuid.uuid4())
                    pm.requests[request_id] = {"id": request_id, "partner_id": wanted["partner_id"],
                                               "request_type": "key-update", "status": "created",
                                               "keys": wanted["keys"]}
                    return self.reply(201, pm.requests[request_id])
                if self.path.startswith("/partners/requests/") and self.path.endswith("/approve"):
                    request = pm.requests[self.path.split("/")[3]]
                    request["status"] = "approved"
                    pm.partners[request["partner_id"]]["status"] = "active"
                    if request["request_type"] == "key-update":
                        pm.keys.setdefault(request["partner_id"], []).extend(
                            {"kid": key["kid"], "status": "active"} for key in request["keys"])
                    if request["request_type"] in ("policy", "onboarding"):
                        pm.policies.setdefault(request["partner_id"], []).extend(
                            {**policy, "status": "active"} for policy in request.get("policies", []))
                    return self.reply(200, request)
                owner.fail("unexpected call " + self.path)

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Fixture)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        base = f"http://127.0.0.1:{self.server.server_port}"
        self.config = {
            "partnerManagerUrl": base, "tokenUrl": base + "/token", "clientId": "commons-services-staff-portal",
            "attempts": 3, "retrySeconds": 0,
            "partners": [{"partner_id": "PARTNER_STAFF_PORTAL", "name": "Staff Portal (file import)",
                          "org_name": "OpenAgriNet", "description": "Sender of staff portal file imports",
                          "keys": [KEY]}],
        }
        self.lines = []

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def run_job(self):
        onboard.run(self.config, "fixture-secret", out=self.lines.append)

    def writes(self):
        return [path for method, path in self.pm.calls if method == "POST" and path != "/token"]

    def test_missing_partner_is_onboarded_and_approved(self):
        self.run_job()
        self.assertEqual(self.pm.partners["PARTNER_STAFF_PORTAL"]["status"], "active")
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: onboarded and approved"])

    def test_second_run_changes_nothing(self):
        self.run_job()
        before = len(self.writes())
        self.run_job()
        self.assertEqual(len(self.writes()), before)
        self.assertEqual(self.lines[-1], "PARTNER_STAFF_PORTAL: already active")

    def test_hand_made_active_partner_is_accepted(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active",
                                                    "name": "Staff Portal (DA bulk import)"}
        self.run_job()
        self.assertEqual(self.writes(), [])

    def test_missing_key_of_an_active_partner_is_left_alone_by_default(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.run_job()
        self.assertEqual(self.writes(), [])

    def test_ensure_key_adds_the_declared_key_once(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.pm.keys["PARTNER_STAFF_PORTAL"] = [{"kid": "older", "status": "active"}]
        self.config["partners"][0]["ensure_key"] = True
        self.run_job()
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: key staff-portal-2026-11 added"])
        before = len(self.writes())
        self.run_job()
        self.assertEqual(len(self.writes()), before)
        self.assertEqual(self.lines[-1], "PARTNER_STAFF_PORTAL: already active")

    def test_ensure_key_does_not_revive_a_withdrawn_key(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.pm.keys["PARTNER_STAFF_PORTAL"] = [{"kid": KEY["kid"], "status": "revoked"}]
        self.config["partners"][0]["ensure_key"] = True
        with self.assertRaisesRegex(onboard.Refused, "revoked"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_ensure_key_refuses_a_key_listing_it_cannot_read(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.config["partners"][0]["ensure_key"] = True
        for listing in (None, {"keys": []}, ["x"], [{"kid": KEY["kid"]}], [{"status": "active"}]):
            self.pm.keys["PARTNER_STAFF_PORTAL"] = listing
            with self.subTest(listing=listing), self.assertRaisesRegex(onboard.Refused, "unreadable"):
                self.run_job()
        self.assertEqual(self.writes(), [])

    def test_unapproved_onboarding_from_an_earlier_run_is_approved(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "created"}
        self.pm.requests["r1"] = {"id": "r1", "partner_id": "PARTNER_STAFF_PORTAL",
                                  "request_type": "onboarding", "status": "created"}
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/r1/approve"])

    def test_disabled_partner_stops_the_job(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "disabled"}
        with self.assertRaisesRegex(onboard.Refused, "disabled"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_partner_created_meanwhile_is_accepted(self):
        self.pm.race = True
        self.run_job()
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: already active"])

    POLICY = {"data_controller": "farmer-registry", "allowed_data_scopes": ["farmer-registry.farmer_reference"],
              "allowed_purposes": ["registry_intake"], "allow_partner_consents": True}

    def test_a_new_partner_is_onboarded_with_its_policy(self):
        self.config["partners"][0]["policy"] = self.POLICY
        self.run_job()
        self.assertEqual(self.pm.policies["PARTNER_STAFF_PORTAL"], [{**self.POLICY, "status": "active"}])
        self.assertEqual(len(self.writes()), 2)  # one request, one approval

    def test_a_policy_is_added_once_and_a_different_one_stops_the_job(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.config["partners"][0]["policy"] = self.POLICY
        self.run_job()
        self.run_job()
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: policy added",
                                      "PARTNER_STAFF_PORTAL: policy already active"])
        self.pm.policies["PARTNER_STAFF_PORTAL"][0]["allowed_purposes"] = ["wider-purpose"]
        before = len(self.writes())
        with self.assertRaisesRegex(onboard.Refused, "differs from the values file in allowed_purposes"):
            self.run_job()
        self.assertEqual(len(self.writes()), before)

    def test_agristack_partners_fit_what_crop_and_livestock_send(self):
        import yaml

        def values(name):
            return yaml.safe_load((ROOT / f"environments/agristack/values/{name}.yaml").read_text(encoding="utf-8"))

        partners = {partner["partnerId"]: partner for partner in values("commons-partners")["partners"]}
        for partner in partners.values():
            der = base64.b64decode("".join(partner["publicKey"].splitlines()[1:-1]), validate=True)
            ed25519 = bytes.fromhex("302a300506032b6570032100")  # the fixed start of such a key; 32 bytes follow
            if partner.get("algorithm") == "EdDSA":
                self.assertEqual((der[:12], len(der)), (ed25519, 44))
            else:  # RSA of 2048 bits: the length it states is the length it has
                self.assertEqual((der[:2], int.from_bytes(der[2:4], "big")), (b"\x30\x82", len(der) - 4))
        for registry in ("cropsown", "livestock"):
            text = (ROOT / f"environments/agristack/values/{registry}.yaml").read_text(encoding="utf-8")
            sent = dict(re.findall(r"REGISTRY_FARMER_REFERENCE_(\w+): (\S+)", text))
            # The key and the policy are looked up under the sender and the consent's audience, both in this form.
            self.assertEqual(sent["CONSENT_AUDIENCE"], sent["SENDER_ID"])
            partner = partners["PARTNER_" + sent["SENDER_ID"].upper().replace("-", "_")]
            policy = partner["policy"]
            self.assertEqual(partner["keyId"], sent["SIGNING_KID"])
            self.assertEqual(policy["data_controller"], sent["CONSENT_CONTROLLER"])
            self.assertEqual(policy["allowed_data_scopes"], sent["CONSENT_SCOPES"].split(","))
            self.assertEqual(policy["allowed_purposes"], [sent["CONSENT_PURPOSE"]])
            self.assertIn(sent["SIGNING_ALGORITHM"], policy["allowed_signing_algs"])

    def test_unavailable_partner_manager_is_retried_then_gives_up(self):
        self.pm.unavailable = 1
        self.run_job()
        self.assertEqual(self.pm.partners["PARTNER_STAFF_PORTAL"]["status"], "active")
        self.pm.unavailable = 10
        with self.assertRaisesRegex(onboard.Refused, "gave up after 3 attempts"):
            self.run_job()


if __name__ == "__main__":
    unittest.main()
