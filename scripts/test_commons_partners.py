"""Exercise the partner onboarding job against a fake Partner Management, without a live cluster."""
import base64
import hashlib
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


KEY = {"public_key": "-----BEGIN PUBLIC KEY-----\nMCowBQYDK2VwAyEAAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQE=\n-----END PUBLIC KEY-----",
       "kid": "staff-portal-2026-11", "algorithm": "EdDSA"}
IDENTITY = "service-account-commons-services-staff-portal"


def fixture_token(username=IDENTITY, azp="commons-services-staff-portal"):
    claims = base64.urlsafe_b64encode(json.dumps({"preferred_username": username, "azp": azp}).encode()).decode().rstrip("=")
    return "e30." + claims + ".sig"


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
        self.identity_unknown = False


POLICY_DEFAULTS = {
    "data_controller": None, "use_case": None, "allowed_data_scopes": [], "allowed_purposes": [],
    "allowed_subject_id_types": [], "allowed_signing_algs": ["EdDSA", "ES256"],
    "max_validity_duration": None, "fetch_type": "oneshot", "max_fetch_frequency": None, "data_life": None,
    "allow_partner_consents": False, "allow_assisted_confirmation": True,
}


def api_policy(policy):
    return {**POLICY_DEFAULTS, **policy}


def api_key(key):
    encoded = "".join(line.strip() for line in key["public_key"].splitlines() if line and not line.startswith("-----"))
    fingerprint = hashlib.sha256(base64.b64decode(encoded)).hexdigest()
    return {"kid": key.get("kid") or f"pm-{fingerprint[:16]}", "algorithm": key.get("algorithm"),
            "public_key": key["public_key"],
            "key_fingerprint": fingerprint, "not_before": key.get("not_before"),
            "not_after": key.get("not_after")}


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
                pm.calls.append(("GET", url.path + ("?" + url.query if url.query else "")))
                owner.assertEqual(self.headers["Authorization"], "Bearer " + fixture_token(None)
                                  if pm.identity_unknown else "Bearer " + fixture_token())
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
                    versions = pm.policies.get(partner_id[:-len("/policies")], [])
                    if parse_qs(url.query).get("all_versions") == ["true"]:
                        return self.reply(200, versions)
                    return self.reply(200, [item for item in versions if item.get("status") == "active"])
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
                    return self.reply(200, {"access_token": fixture_token(None) if pm.identity_unknown else fixture_token()})
                owner.assertEqual(self.headers["Authorization"], "Bearer " + fixture_token(None)
                                  if pm.identity_unknown else "Bearer " + fixture_token())
                if self.path == "/partners/requests/onboarding":
                    wanted = json.loads(body)
                    owner.assertEqual(wanted["keys"], [KEY])
                    if pm.race:
                        pm.partners[wanted["partner_id"]] = {"partner_id": wanted["partner_id"], "status": "created"}
                        request_id = "race-onboarding"
                        pm.requests[request_id] = owner.onboarding_request(wanted, request_id)
                    if wanted["partner_id"] in pm.partners:
                        return self.reply(400, {"errors": [{"code": "PM-PRT-409", "message": "already exists"}]})
                    request_id = str(uuid.uuid4())
                    pm.partners[wanted["partner_id"]] = {"partner_id": wanted["partner_id"], "status": "created"}
                    pm.requests[request_id] = owner.onboarding_request(wanted, request_id)
                    return self.reply(201, pm.requests[request_id])
                if self.path == "/partners/requests/policy":
                    wanted = json.loads(body)
                    request_id = str(uuid.uuid4())
                    pm.requests[request_id] = {"id": request_id, "partner_id": wanted["partner_id"],
                                               "request_type": "policy", "status": "created",
                                               "proposed_policies": [api_policy(p) for p in wanted["policies"]],
                                               "revoke": [], "proposed_keys": [], "revoke_kids": [],
                                               "submitted_by": IDENTITY}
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
                        versions = pm.policies.setdefault(request["partner_id"], [])
                        proposed_policies = request.get("proposed_policies", [])
                        for old in versions:
                            if old.get("status") == "active" and any(
                                    old.get("data_controller") == item.get("data_controller")
                                    for item in proposed_policies):
                                old["status"] = "superseded"
                        for policy in proposed_policies:
                            version = 1 + max((item.get("version", 0) for item in versions
                                               if item.get("data_controller") == policy.get("data_controller")), default=0)
                            versions.append({**api_policy(policy), "version": version, "status": "active",
                                             "created_by": IDENTITY, "approved_by": IDENTITY})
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

    def onboarding_request(self, wanted, request_id):
        return {"id": request_id, "partner_id": wanted["partner_id"], "request_type": "onboarding",
                "status": "created", "submitted_by": IDENTITY,
                "proposed_keys": [api_key(key) for key in wanted.get("keys", [])],
                "revoke_kids": [], "proposed_policies": [api_policy(p) for p in wanted.get("policies", [])],
                "revoke": []}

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
        self.pm.requests["r1"] = self.onboarding_request(
            {"partner_id": "PARTNER_STAFF_PORTAL", "keys": [KEY], "policies": []}, "r1")
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/r1/approve"])

    def test_disabled_partner_stops_the_job(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "disabled"}
        with self.assertRaisesRegex(onboard.Refused, "disabled"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_partner_created_race_finishes_own_onboarding_request(self):
        self.pm.race = True
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/onboarding", "/partners/requests/race-onboarding/approve"])
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: open onboarding approved"])

    def seed_open_onboarding(self, request_id="open-onboarding", policy=None):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "created"}
        wanted = {"partner_id": "PARTNER_STAFF_PORTAL", "keys": [KEY],
                  "policies": [policy] if policy else []}
        self.pm.requests[request_id] = self.onboarding_request(wanted, request_id)

    def test_own_exact_onboarding_request_is_approved(self):
        self.seed_open_onboarding()
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/open-onboarding/approve"])
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: open onboarding approved"])

    def test_person_onboarding_request_is_left_for_a_partner_manager(self):
        self.seed_open_onboarding()
        self.pm.requests["open-onboarding"]["submitted_by"] = "human.operator"
        with self.assertRaisesRegex(onboard.Refused, "not submitted by this service account"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_unknown_identity_leaves_onboarding_request_for_a_partner_manager(self):
        self.seed_open_onboarding()
        self.pm.identity_unknown = True
        with self.assertRaisesRegex(onboard.Refused, "not submitted by this service account"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_onboarding_request_requires_the_exact_key_set(self):
        for change in ("kid", "algorithm", "key_fingerprint", "extra_key"):
            with self.subTest(change=change):
                self.pm.partners.clear()
                self.pm.requests.clear()
                self.pm.calls.clear()
                self.seed_open_onboarding()
                proposed = self.pm.requests["open-onboarding"]["proposed_keys"]
                if change == "extra_key":
                    proposed.append(dict(proposed[0], kid="another-key"))
                elif change == "key_fingerprint":
                    proposed[0][change] = "0" * 64
                else:
                    proposed[0][change] = "different-value"
                with self.assertRaisesRegex(onboard.Refused, "exact values keys and policies"):
                    self.run_job()
                self.assertEqual(self.writes(), [])

    def test_onboarding_request_requires_empty_revocations(self):
        self.seed_open_onboarding()
        self.pm.requests["open-onboarding"]["revoke_kids"] = ["old-key"]
        with self.assertRaisesRegex(onboard.Refused, "exact values keys and policies"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_onboarding_request_with_revoked_policy_keys_is_not_approved(self):
        self.seed_open_onboarding()
        self.pm.requests["open-onboarding"]["revoke"] = [{"data_controller": "other-registry"}]
        with self.assertRaisesRegex(onboard.Refused, "exact values keys and policies"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_own_onboarding_request_with_declared_policy_is_approved(self):
        self.config["partners"][0]["policy"] = self.POLICY
        self.seed_open_onboarding(policy=self.POLICY)
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/open-onboarding/approve"])
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: open onboarding approved"])

    def test_onboarding_request_requires_the_declared_policy_set(self):
        self.seed_open_onboarding(policy=self.POLICY)
        self.config["partners"][0]["policy"] = self.POLICY
        self.pm.requests["open-onboarding"]["proposed_policies"] = []
        with self.assertRaisesRegex(onboard.Refused, "exact values keys and policies"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_onboarding_request_with_undeclared_policy_is_not_approved(self):
        self.seed_open_onboarding()
        self.pm.requests["open-onboarding"]["proposed_policies"] = [api_policy(self.POLICY)]
        with self.assertRaisesRegex(onboard.Refused, "exact values keys and policies"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_onboarding_request_requires_exactly_one_open_request(self):
        self.seed_open_onboarding()
        self.pm.requests["second"] = self.onboarding_request(
            {"partner_id": "PARTNER_STAFF_PORTAL", "keys": [KEY], "policies": []}, "second")
        with self.assertRaisesRegex(onboard.Refused, "2 open onboarding requests"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    POLICY = {"data_controller": "farmer-registry", "allowed_data_scopes": ["farmer-registry.farmer_reference"],
              "allowed_purposes": ["registry_intake"], "allow_partner_consents": True}

    def test_a_new_partner_is_onboarded_with_its_policy(self):
        self.config["partners"][0]["policy"] = self.POLICY
        self.run_job()
        self.assertEqual(self.pm.policies["PARTNER_STAFF_PORTAL"], [{**api_policy(self.POLICY), "version": 1,
                                                                       "status": "active",
                                                                       "created_by": IDENTITY,
                                                                       "approved_by": IDENTITY}])
        self.assertEqual(len(self.writes()), 2)  # one request, one approval

    def test_a_policy_is_added_once_and_a_different_one_stops_the_job(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.config["partners"][0]["policy"] = self.POLICY
        self.run_job()
        self.run_job()
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: policy added",
                                      "PARTNER_STAFF_PORTAL: policy already active"])
        self.pm.policies["PARTNER_STAFF_PORTAL"][0]["allowed_purposes"] = ["wider-purpose"]
        self.pm.policies["PARTNER_STAFF_PORTAL"][0]["created_by"] = "human.operator"
        self.pm.policies["PARTNER_STAFF_PORTAL"][0]["approved_by"] = "human.operator"
        before = len(self.writes())
        with self.assertRaisesRegex(onboard.Refused, "differs from the values file in allowed_purposes"):
            self.run_job()
        self.assertEqual(len(self.writes()), before)

    def seed_active_policy(self, identity=IDENTITY):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.pm.policies["PARTNER_STAFF_PORTAL"] = [{**api_policy(self.POLICY), "version": 1, "status": "active",
                                                       "created_by": identity, "approved_by": identity}]
        changed = dict(self.POLICY, allowed_purposes=["wider-purpose"])
        self.config["partners"][0]["policy"] = changed
        return changed

    def test_own_policy_is_replaced(self):
        changed = self.seed_active_policy()
        self.pm.policies["PARTNER_STAFF_PORTAL"][0]["data_life"] = "P7D"
        self.run_job()
        self.assertIn("PARTNER_STAFF_PORTAL: policy differences: allowed_purposes: ['registry_intake'] -> ['wider-purpose']",
                      self.lines[0])
        self.assertIn("data_life: 'P7D' -> None", self.lines[0])
        self.assertEqual(self.lines[1], "PARTNER_STAFF_PORTAL: policy replaced")
        active = [p for p in self.pm.policies["PARTNER_STAFF_PORTAL"] if p["status"] == "active"]
        self.assertEqual(active[0]["allowed_purposes"], changed["allowed_purposes"])
        before = len(self.writes())
        self.run_job()
        self.assertEqual(len(self.writes()), before)
        self.assertEqual(self.lines[-1], "PARTNER_STAFF_PORTAL: policy already active")

    def test_person_policy_stops(self):
        self.seed_active_policy("human.operator")
        with self.assertRaisesRegex(onboard.Refused, "differs from the values file"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_person_policy_is_replaced_when_values_allow_it(self):
        self.seed_active_policy("human.operator")
        self.config["partners"][0]["allow_policy_replacement"] = True
        self.run_job()
        self.assertIn("policy differences:", self.lines[0])
        self.assertEqual(self.lines[1], "PARTNER_STAFF_PORTAL: policy replaced")

    def test_difference_is_printed_old_to_new_without_keys(self):
        changed = self.seed_active_policy("human.operator")
        with self.assertRaises(onboard.Refused) as raised:
            self.run_job()
        self.assertIn("allowed_purposes: ['registry_intake'] -> ['wider-purpose']", str(raised.exception))
        self.assertNotIn("public_key", str(raised.exception))

    def seed_pending_policy(self, submitted_by=IDENTITY, policy=None, existing=False):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        if existing:
            self.pm.policies["PARTNER_STAFF_PORTAL"] = [{**api_policy(self.POLICY), "version": 1, "status": "active",
                                                           "created_by": IDENTITY, "approved_by": IDENTITY}]
            wanted = dict(self.POLICY, allowed_purposes=["wider-purpose"])
        else:
            wanted = self.POLICY
        self.config["partners"][0]["policy"] = wanted
        request_policy = policy or wanted
        self.pm.requests["pending-1"] = {"id": "pending-1", "partner_id": "PARTNER_STAFF_PORTAL",
                                          "request_type": "policy", "status": "created",
                                          "submitted_by": submitted_by, "proposed_policies": [api_policy(request_policy)],
                                          "revoke": []}

    def test_own_pending_first_policy_is_continued(self):
        wanted = dict(self.POLICY, allowed_data_scopes=["scope-one", "scope-two"])
        self.seed_pending_policy(policy=dict(wanted, allowed_data_scopes=list(reversed(wanted["allowed_data_scopes"]))))
        self.config["partners"][0]["policy"] = wanted
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/pending-1/approve"])

    def test_own_pending_replacement_is_continued(self):
        self.seed_pending_policy(existing=True)
        self.pm.policies["PARTNER_STAFF_PORTAL"][0]["data_life"] = "P7D"
        self.run_job()
        self.assertEqual(self.writes(), ["/partners/requests/pending-1/approve"])
        self.assertIn("policy differences:", self.lines[0])
        self.assertIn("data_life: 'P7D' -> None", self.lines[0])
        self.assertEqual(self.lines[1], "PARTNER_STAFF_PORTAL: pending policy approved")

    def test_own_pending_replacement_of_person_policy_stops_without_permission(self):
        self.seed_pending_policy(existing=True)
        active = self.pm.policies["PARTNER_STAFF_PORTAL"][0]
        active["created_by"] = active["approved_by"] = "human.operator"
        with self.assertRaisesRegex(onboard.Refused, "a partner manager has to decide"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_matching_active_policy_ignores_person_pending_request(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        scopes = ["scope-one", "scope-two"]
        policy = dict(self.POLICY, allowed_data_scopes=scopes)
        unordered = dict(api_policy(policy), allowed_data_scopes=list(reversed(scopes)))
        self.pm.policies["PARTNER_STAFF_PORTAL"] = [{**unordered, "status": "active",
                                                       "created_by": "human.operator", "approved_by": "human.operator"}]
        self.config["partners"][0]["policy"] = policy
        self.pm.requests["pending-person"] = {"id": "pending-person", "partner_id": "PARTNER_STAFF_PORTAL",
                                               "request_type": "policy", "status": "created",
                                               "submitted_by": "human.operator", "proposed_policies": [],
                                               "revoke": []}
        self.run_job()
        self.assertEqual(self.writes(), [])
        self.assertEqual(self.lines, ["PARTNER_STAFF_PORTAL: policy already active"])

    def test_person_pending_policy_stops(self):
        self.seed_pending_policy("human.operator")
        with self.assertRaisesRegex(onboard.Refused, "pending policy request"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_own_pending_policy_with_different_contents_stops(self):
        self.seed_pending_policy(policy=dict(self.POLICY, allowed_purposes=["other-purpose"]))
        with self.assertRaisesRegex(onboard.Refused, "exact values policy"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_own_pending_policy_with_revocation_stops(self):
        self.seed_pending_policy()
        self.pm.requests["pending-1"]["revoke"] = [{"use_case": "unrelated@1"}]
        with self.assertRaisesRegex(onboard.Refused, "exact values policy"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_unknown_identity_does_not_replace_or_approve(self):
        self.seed_active_policy("human.operator")
        self.pm.identity_unknown = True
        with self.assertRaisesRegex(onboard.Refused, "differs from the values file"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_unknown_identity_does_not_continue_own_looking_pending_request(self):
        self.seed_pending_policy()
        self.pm.identity_unknown = True
        with self.assertRaisesRegex(onboard.Refused, "pending policy request"):
            self.run_job()
        self.assertEqual(self.writes(), [])

    def test_revoked_policy_stays_withdrawn_when_replacement_is_allowed(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.pm.policies["PARTNER_STAFF_PORTAL"] = [{**api_policy(self.POLICY), "version": 4, "status": "revoked"}]
        self.config["partners"][0]["policy"] = self.POLICY
        self.config["partners"][0]["allow_policy_replacement"] = True
        with self.assertRaisesRegex(onboard.Refused, "access to farmer-registry.*was withdrawn"):
            self.run_job()
        self.assertIn(("GET", "/partners/PARTNER_STAFF_PORTAL/policies?all_versions=true"), self.pm.calls)
        self.assertEqual(self.writes(), [])

    def test_a_later_rejected_or_pending_version_does_not_hide_a_revoked_policy(self):
        self.config["partners"][0]["policy"] = self.POLICY
        self.config["partners"][0]["allow_policy_replacement"] = True
        for never_in_force in ("rejected", "pending"):
            with self.subTest(status=never_in_force):
                self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
                self.pm.policies["PARTNER_STAFF_PORTAL"] = [
                    {**api_policy(self.POLICY), "version": 2, "status": never_in_force},
                    {**api_policy(self.POLICY), "version": 1, "status": "revoked"}]
                with self.assertRaisesRegex(onboard.Refused, "access to farmer-registry.*was withdrawn"):
                    self.run_job()
                self.assertEqual(self.writes(), [])

    def test_rejected_policy_can_be_proposed_as_a_new_version(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.pm.policies["PARTNER_STAFF_PORTAL"] = [{**api_policy(self.POLICY), "version": 2, "status": "rejected"}]
        self.config["partners"][0]["policy"] = self.POLICY
        self.run_job()
        active = [item for item in self.pm.policies["PARTNER_STAFF_PORTAL"] if item["status"] == "active"]
        self.assertEqual([item["version"] for item in active], [3])

    def test_superseded_history_without_active_policy_stops(self):
        self.pm.partners["PARTNER_STAFF_PORTAL"] = {"partner_id": "PARTNER_STAFF_PORTAL", "status": "active"}
        self.pm.policies["PARTNER_STAFF_PORTAL"] = [{**api_policy(self.POLICY), "version": 2, "status": "superseded"}]
        self.config["partners"][0]["policy"] = self.POLICY
        with self.assertRaisesRegex(onboard.Refused, "no active version after a superseded version"):
            self.run_job()
        self.assertEqual(self.writes(), [])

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
