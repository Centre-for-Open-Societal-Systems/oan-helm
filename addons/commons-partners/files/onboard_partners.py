"""Make sure each declared partner exists and is active in Partner Management.

Uses Partner Management's documented admin API (openg2p-documentation
platform/platform-services/partner-management/api-reference.md):
  GET  /partners/{partner_id}                      present?
  POST /partners/requests/onboarding               create it (status created, request created)
  POST /partners/requests/{request_id}/approve     activate it
  GET  /partners/{partner_id}/keys                 keys of an active partner (ensure_key only)
  POST /partners/requests/key-update               add a declared key it lacks (ensure_key only), then approve
  GET  /partners/{partner_id}/policies              check a declared data-controller policy
  POST /partners/requests/policy                    add or version a declared policy, then approve
  GET  /partners/requests?status=created&request_type=onboarding&partner_id=...
                                                   finish an onboarding a previous run left unapproved
  GET  /partners/requests?status=created&request_type=policy&partner_id=...
                                                   finish this service account's exact pending policy request

A partner that is already active is left alone. A disabled partner, or one whose onboarding was rejected, stops the
Job: turning it back on is a partner manager's decision. Partner Management onboards no partner without a public key
("At least one public key is required"), so each partner is onboarded with the public key its values declare. For a
sender that signs nothing, like the staff portal, that key's private half was discarded when it was made: nobody can
sign as the partner. Declared policies are added or versioned through Partner Management requests. A differing policy
last created and approved by this service account is replaced; a person's policy requires allowPolicyReplacement.
An exact pending policy request submitted by this service account is continued. An existing partner's keys are not
changed unless its entry sets ensure_key: then a declared kid the partner does not hold is added, and one that is
held but not active stops the Job.
"""
import base64
import json
import os
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


class Retry(RuntimeError):
    """Partner Management or Keycloak is not answering yet; try again."""


class Refused(RuntimeError):
    """A definite answer that another attempt will not change."""


def send(method, url, body=None, headers=None, form=False):
    data = None
    headers = dict(headers or {})
    if body is not None:
        if form:
            data = urlencode(body).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            data = json.dumps(body).encode()
            headers["Content-Type"] = "application/json"
    try:
        with urlopen(Request(url, data=data, method=method, headers=headers), timeout=30) as response:
            raw = response.read()
            return response.status, json.loads(raw) if raw else None
    except HTTPError as error:
        if error.code >= 500 or error.code in (401, 403, 429):
            error.close()
            raise Retry(f"{method} {url.split('?')[0]}: HTTP {error.code}") from None
        try:
            payload = json.loads(error.read() or b"null")
        except ValueError:
            payload = None
        return error.code, payload
    except (URLError, TimeoutError, ValueError):
        raise Retry(f"{method} {url.split('?')[0]}: unavailable or invalid JSON") from None


def error_codes(payload):
    """Partner Management puts its real error code in the body, e.g. HTTP 400 with PM-PRT-409 for already exists."""
    if isinstance(payload, dict):
        return {str(item.get("code")) for item in payload.get("errors") or [] if isinstance(item, dict)}
    return set()


def items(payload):
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("items", "data", "requests"):
            if isinstance(payload.get(key), list):
                return payload[key]
    return []


def _b64url_decode(val):
    return base64.urlsafe_b64decode(val + "=" * (-len(val) % 4))


def _ec_p256_jwk_to_pem(jwk):
    # SubjectPublicKeyInfo ASN.1 DER prefix for EC P-256 (prime256v1) uncompressed point.
    spki_prefix = bytes.fromhex("3059301306072a8648ce3d020106082a8648ce3d03010703420004")
    x = _b64url_decode(jwk["x"])
    y = _b64url_decode(jwk["y"])
    if len(x) != 32 or len(y) != 32:
        raise ValueError("invalid P-256 coordinate length")
    raw_b64 = base64.b64encode(spki_prefix + x + y).decode("ascii")
    lines = "\n".join(raw_b64[i:i + 64] for i in range(0, len(raw_b64), 64))
    return f"-----BEGIN PUBLIC KEY-----\n{lines}\n-----END PUBLIC KEY-----\n"


def _token_identity(token, client_id):
    """Return the Keycloak service-account username only for our client token."""
    try:
        claims = json.loads(_b64url_decode(token.split(".")[1]))
    except (IndexError, ValueError, TypeError, UnicodeDecodeError):
        return None
    if not isinstance(claims, dict):
        return None
    username = claims.get("preferred_username")
    if claims.get("azp") != client_id or not isinstance(username, str) or not username:
        return None
    return username


POLICY_DEFAULTS = {
    "data_controller": None,
    "use_case": None,
    "allowed_data_scopes": [],
    "allowed_purposes": [],
    "allowed_subject_id_types": [],
    "allowed_signing_algs": ["EdDSA", "ES256"],
    "max_validity_duration": None,
    "fetch_type": "oneshot",
    "max_fetch_frequency": None,
    "data_life": None,
    "allow_partner_consents": False,
    "allow_assisted_confirmation": True,
}


def policy_differences(actual, declared, *, require_defaults=False):
    """Compare declared fields and optionally require PolicyInput defaults elsewhere."""
    differing = {}
    for field, value in declared.items():
        current = actual.get(field)
        equal = sorted(current or []) == sorted(value) if isinstance(value, list) else current == value
        if not equal:
            differing[field] = (current, value)
    if require_defaults:
        for field, default in POLICY_DEFAULTS.items():
            if field not in declared:
                current = actual.get(field)
                equal = sorted(current or []) == sorted(default) if isinstance(default, list) else current == default
                if not equal:
                    return None
    return differing


def format_policy_differences(differing):
    return "; ".join(f"{field}: {old!r} -> {new!r}" for field, (old, new) in sorted(differing.items()))


def resolve_keys(wanted):
    if wanted.get("keys"):
        return wanted["keys"]
    jwks_url = wanted.get("jwks_url")
    if not jwks_url:
        raise Refused(f"{wanted['partner_id']} has neither keys nor jwks_url")
    status, payload = send("GET", jwks_url)
    if status != 200 or not isinstance(payload, dict):
        raise Retry(f"JWKS {jwks_url} answered HTTP {status}")
    for jwk in payload.get("keys") or []:
        if jwk.get("kty") == "EC" and jwk.get("crv") == "P-256" and jwk.get("kid"):
            return [{
                "public_key": _ec_p256_jwk_to_pem(jwk),
                "kid": jwk["kid"],
                "algorithm": jwk.get("alg") or "ES256",
            }]
    raise Retry(f"JWKS {jwks_url} returned no EC P-256 key")


class PartnerManager:
    def __init__(self, config, secret):
        self.base = config["partnerManagerUrl"].rstrip("/")
        self.config = config
        self.secret = secret
        self.token = None
        self.identity = None

    def sign_in(self):
        status, payload = send("POST", self.config["tokenUrl"], {
            "grant_type": "client_credentials", "client_id": self.config["clientId"], "client_secret": self.secret,
        }, form=True)
        token = (payload or {}).get("access_token") if status == 200 else None
        if not isinstance(token, str) or not token:
            raise Retry(f"no token for client {self.config['clientId']} (HTTP {status})")
        self.token = token
        self.identity = _token_identity(token, self.config["clientId"])

    def call(self, method, path, body=None):
        return send(method, self.base + path, body, {"Authorization": "Bearer " + self.token})

    def partner(self, partner_id):
        status, payload = self.call("GET", "/partners/" + quote(partner_id, safe=""))
        if status == 404:
            return None
        if status != 200 or not isinstance(payload, dict):
            raise Refused(f"lookup of {partner_id} answered HTTP {status}")
        return payload

    def approve(self, partner_id, request_id):
        status, payload = self.call("POST", f"/partners/requests/{quote(str(request_id), safe='')}/approve", {})
        if status >= 300:
            raise Refused(f"approval of the request for {partner_id} answered HTTP {status} {sorted(error_codes(payload))}")

    def open_onboarding(self, partner_id):
        query = urlencode({"status": "created", "request_type": "onboarding", "partner_id": partner_id})
        status, payload = self.call("GET", "/partners/requests?" + query)
        if status != 200:
            raise Refused(f"request lookup for {partner_id} answered HTTP {status}")
        return [item for item in items(payload) if item.get("partner_id") in (None, partner_id)]

    def open_policy_requests(self, partner_id):
        query = urlencode({"status": "created", "request_type": "policy", "partner_id": partner_id})
        status, payload = self.call("GET", "/partners/requests?" + query)
        if status != 200:
            raise Refused(f"policy request lookup for {partner_id} answered HTTP {status}")
        return [item for item in items(payload) if item.get("partner_id") in (None, partner_id)]

    def ensure_key(self, wanted):
        partner_id = wanted["partner_id"]
        status, payload = self.call("GET", "/partners/" + quote(partner_id, safe="") + "/keys")
        if status != 200:
            raise Refused(f"key lookup of {partner_id} answered HTTP {status}")
        # The admin listing returns keys of every status. Anything else is not read as "no keys": adding a kid on
        # that basis could bring back a revoked key.
        if not isinstance(payload, list) or not all(
                isinstance(item, dict) and isinstance(item.get("kid"), str) and isinstance(item.get("status"), str)
                for item in payload):
            raise Refused(f"key lookup of {partner_id} answered an unreadable list")
        missing = []
        for key in resolve_keys(wanted):
            states = {item["status"] for item in payload if item["kid"] == key["kid"]}
            if not states:
                missing.append(key)
            elif "active" not in states:
                raise Refused(f"key {key['kid']} of {partner_id} is {', '.join(sorted(states))}; "
                              "a partner manager has to decide")
        if not missing:
            return "already active"
        status, payload = self.call("POST", "/partners/requests/key-update", {
            "partner_id": partner_id, "description": wanted["description"], "keys": missing})
        if status >= 300 or not isinstance(payload, dict) or not payload.get("id"):
            raise Refused(f"key update of {partner_id} answered HTTP {status} {sorted(error_codes(payload))}")
        self.approve(partner_id, payload["id"])
        return "key " + ", ".join(key["kid"] for key in missing) + " added"

    def ensure_policy(self, wanted, out=print):
        """Ensure the declared policy is active, continuing only our own matching request."""
        partner_id, policy = wanted["partner_id"], wanted["policy"]
        status, active = self.call("GET", "/partners/" + quote(partner_id, safe="") + "/policies")
        if status != 200 or not isinstance(active, list):
            raise Refused(f"policy lookup of {partner_id} answered HTTP {status}")
        found = next((item for item in active if item.get("status") == "active"
                      and item.get("data_controller") == policy["data_controller"]), None)
        differing = policy_differences(found, policy) if found else None
        if found and differing == {}:
            return "policy already active"
        pending = []
        for request in self.open_policy_requests(partner_id):
            proposed = request.get("proposed_policies")
            if isinstance(proposed, list) and any(
                    isinstance(item, dict) and item.get("data_controller") == policy["data_controller"]
                    for item in proposed):
                pending.append(request)
        if pending:
            if len(pending) != 1:
                raise Refused(f"multiple pending policy requests for {partner_id} and {policy['data_controller']}; "
                              "a partner manager has to decide")
            request = pending[0]
            proposed = request["proposed_policies"]
            exact = (isinstance(proposed, list) and len(proposed) == 1 and isinstance(proposed[0], dict)
                     and policy_differences(proposed[0], policy, require_defaults=True) == {}
                     and request.get("revoke", []) == [])
            own_active = (found is not None and self.identity is not None
                          and found.get("created_by") == self.identity and found.get("approved_by") == self.identity)
            allowed = wanted.get("allow_policy_replacement", False)
            if self.identity is None or request.get("submitted_by") != self.identity or not exact:
                raise Refused(f"pending policy request for {partner_id} and {policy['data_controller']} was not "
                              "submitted by this service account with the exact values policy; a partner manager "
                              "has to decide")
            if found is not None and differing and not (own_active or allowed):
                raise Refused(f"the policy of {partner_id} differs from the values file in "
                              f"{', '.join(sorted(differing))}; a partner manager has to decide")
            if found is not None and differing:
                out(f"{partner_id}: policy differences: {format_policy_differences(differing)}")
            self.approve(partner_id, request["id"])
            return "pending policy approved"
        if differing:
            own = (self.identity is not None and found.get("created_by") == self.identity
                   and found.get("approved_by") == self.identity)
            if not own and not wanted.get("allow_policy_replacement", False):
                raise Refused(f"the policy of {partner_id} differs from the values file in "
                              f"{', '.join(sorted(differing))}: {format_policy_differences(differing)}")
            out(f"{partner_id}: policy differences: {format_policy_differences(differing)}")
            self.request_policy(wanted)
            return "policy replaced"
        self.request_policy(wanted)
        return "policy added"

    def request_policy(self, wanted):
        partner_id = wanted["partner_id"]
        status, payload = self.call("POST", "/partners/requests/policy", {
            "partner_id": partner_id, "description": wanted["description"], "policies": [wanted["policy"]]})
        if status >= 300 or not isinstance(payload, dict) or not payload.get("id"):
            raise Refused(f"policy request for {partner_id} answered HTTP {status} {sorted(error_codes(payload))}")
        self.approve(partner_id, payload["id"])

    def ensure(self, wanted, out=print):
        partner_id = wanted["partner_id"]
        found = self.partner(partner_id)
        if found is None:
            keys = resolve_keys(wanted)
            status, payload = self.call("POST", "/partners/requests/onboarding", {
                "partner_id": partner_id, "name": wanted["name"], "org_name": wanted["org_name"],
                "description": wanted["description"], "keys": keys,
                **({"policies": [wanted["policy"]]} if wanted.get("policy") else {})})
            if status < 300 and isinstance(payload, dict) and payload.get("id"):
                self.approve(partner_id, payload["id"])
                return "onboarded and approved"
            if "PM-PRT-409" not in error_codes(payload):
                raise Refused(f"onboarding of {partner_id} answered HTTP {status} {sorted(error_codes(payload))}")
            found = self.partner(partner_id)  # created meanwhile by someone else
            if found is None:
                raise Retry(f"{partner_id} reported as existing but not found")
        state = found.get("status")
        if state == "active":
            done = [self.ensure_key(wanted)] if wanted.get("ensure_key") else []
            if wanted.get("policy"):
                done.append(self.ensure_policy(wanted, out=out))
            return "; ".join(done) or "already active"
        if state == "created":
            pending = self.open_onboarding(partner_id)
            if not pending:
                raise Refused(f"{partner_id} is not active and has no open onboarding request (rejected?)")
            self.approve(partner_id, pending[0]["id"])
            return "open onboarding approved"
        raise Refused(f"{partner_id} is {state}; a partner manager has to enable it")


def run(config, secret, out=print):
    manager = PartnerManager(config, secret)
    remaining = list(config["partners"])
    attempts = int(config.get("attempts", 30))
    for attempt in range(1, attempts + 1):
        try:
            manager.sign_in()
            while remaining:
                out(f"{remaining[0]['partner_id']}: {manager.ensure(remaining[0], out=out)}")
                remaining.pop(0)
            return
        except Retry as reason:
            if attempt == attempts:
                raise Refused(f"gave up after {attempts} attempts: {reason}") from None
            out(f"attempt {attempt}: {reason}; retrying")
            time.sleep(float(config.get("retrySeconds", 10)))


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8") as source:
            run(json.load(source), os.environ["CLIENT_SECRET"])
    except Refused as reason:
        raise SystemExit(f"Partner onboarding failed: {reason}") from None
    except (KeyError, OSError, ValueError):
        raise SystemExit("Partner onboarding failed: configuration or secret missing") from None
