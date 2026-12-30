"""Give services' dashboard viewer client roles to the dashboards' service accounts.

A service that guards its chart APIs with a permission (DA services: read on DA Visit Chart, the
"DA Dashboard Viewer" role) takes that role from a client role of the Keycloak client its staff login
option names. That client is not declared under keycloak-init.realms, which would replace its secret
and settings, and keycloak-init adds no role to a client it skips. This Job makes the client role
exist and adds it to each service account in dashboardViewerGrants.grants. Clients and users are
never created or changed, and a role is never taken away; a client or account that does not exist is
skipped with a message.

Input: REALM; GRANTS, a JSON list of {client, role, description, users}; KEYCLOAK_URL; the admin user
and password in KEYCLOAK_USER and KEYCLOAK_PASSWORD (master realm, admin-cli, as the chart's other
Keycloak Jobs).
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


def call(method, url, token=None, form=None, body=None):
    headers = {}
    data = None
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    elif body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read()
    return json.loads(raw) if raw else None


def admin_token(base, user, password, attempts, delay):
    url = f"{base}/realms/master/protocol/openid-connect/token"
    form = {"grant_type": "password", "client_id": "admin-cli", "username": user, "password": password}
    for attempt in range(1, attempts + 1):
        try:
            return call("POST", url, form=form)["access_token"]
        except (urllib.error.URLError, KeyError, ValueError) as error:
            print(f"Keycloak token not ready (attempt {attempt}/{attempts}): {error}", flush=True)
            time.sleep(delay)
    raise SystemExit("Could not get a Keycloak admin token")


def client_uuid(admin, token, client_id):
    matches = call("GET", f"{admin}/clients?{urllib.parse.urlencode({'clientId': client_id})}", token)
    return next((c["id"] for c in matches or [] if c.get("clientId") == client_id), None)


def client_role(admin, token, uuid, role, description):
    """The client role, created first if the client does not have it."""
    url = f"{admin}/clients/{uuid}/roles/{urllib.parse.quote(role, safe='')}"
    try:
        return call("GET", url, token), "present"
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
    call("POST", f"{admin}/clients/{uuid}/roles", token, body={"name": role, "description": description})
    return call("GET", url, token), "created"


def add_to_user(admin, token, username, uuid, role):
    query = urllib.parse.urlencode({"username": username, "exact": "true"})
    matches = [u for u in call("GET", f"{admin}/users?{query}", token) or [] if u.get("username") == username]
    if not matches:
        return "skipped: no such account"
    path = f"{admin}/users/{matches[0]['id']}/role-mappings/clients/{uuid}"
    if any(existing.get("id") == role["id"] for existing in call("GET", path, token) or []):
        return "unchanged"
    call("POST", path, token, body=[{"id": role["id"], "name": role["name"]}])
    return "granted"


def main():
    base = os.environ["KEYCLOAK_URL"].rstrip("/")
    realm = os.environ["REALM"]
    grants = json.loads(os.environ["GRANTS"])
    attempts = int(os.environ.get("TOKEN_ATTEMPTS", "30"))
    delay = float(os.environ.get("TOKEN_DELAY_SECONDS", "5"))
    token = admin_token(base, os.environ["KEYCLOAK_USER"], os.environ["KEYCLOAK_PASSWORD"], attempts, delay)
    admin = f"{base}/admin/realms/{urllib.parse.quote(realm, safe='')}"
    for grant in grants:
        label = f"{realm}/{grant['client']}/{grant['role']}"
        uuid = client_uuid(admin, token, grant["client"])
        if not uuid:
            print(f"{label}: skipped, no such client", flush=True)
            continue
        role, state = client_role(admin, token, uuid, grant["role"], grant.get("description", ""))
        print(f"{label}: {state}", flush=True)
        for username in grant["users"]:
            print(f"{label}: {username}: {add_to_user(admin, token, username, uuid, role)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
