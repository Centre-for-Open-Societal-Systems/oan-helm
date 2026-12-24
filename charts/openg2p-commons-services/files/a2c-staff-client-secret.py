"""Copy the a2c-service staff-realm client credentials into A2C's namespace if it exists.

The a2c-service client is created out-of-band (not under keycloak-init.realms.staff.clients), so
keycloak-init never overwrites its secret. When targetNamespace exists in this cluster, this hook
reads client_id and client_secret from Keycloak and upserts the Secret that oan-a2c-service mounts
via openg2pStaffSecret (oan-a2c-openg2p-staff).

If the target namespace or the client does not exist yet, it logs a message and exits 0.
Secret values are never printed.

Input (environment): KEYCLOAK_URL, KEYCLOAK_USER, KEYCLOAK_PASSWORD (master realm, admin-cli);
REALM, CLIENT_ID, TARGET_NAMESPACE, SECRET_NAME.
"""
import base64
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

SA = "/var/run/secrets/kubernetes.io/serviceaccount"


def call(method, url, token=None, form=None, body=None, content_type="application/json", context=None):
    headers = {}
    data = None
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    elif body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = content_type
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=30, context=context) as response:
        raw = response.read()
    return json.loads(raw) if raw else None


class Kubernetes:
    def __init__(self, base, token, context=None):
        self.base, self.token, self.context = base.rstrip("/"), token, context

    def get(self, path):
        return call("GET", f"{self.base}{path}", self.token, context=self.context)

    def post(self, path, body):
        return call("POST", f"{self.base}{path}", self.token, body=body, context=self.context)

    def patch(self, path, body):
        return call(
            "PATCH",
            f"{self.base}{path}",
            self.token,
            body=body,
            content_type="application/strategic-merge-patch+json",
            context=self.context,
        )

    def namespace_exists(self, name):
        try:
            self.get(f"/api/v1/namespaces/{name}")
            return True
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return False
            raise

    def upsert_secret(self, namespace, name, data_map):
        encoded = {k: base64.b64encode(v.encode("utf-8")).decode("ascii") for k, v in data_map.items()}
        path = f"/api/v1/namespaces/{namespace}/secrets/{name}"
        try:
            current = self.get(path)
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise
            current = None

        if current is None:
            self.post(
                f"/api/v1/namespaces/{namespace}/secrets",
                {
                    "apiVersion": "v1",
                    "kind": "Secret",
                    "metadata": {"name": name, "namespace": namespace},
                    "type": "Opaque",
                    "data": encoded,
                },
            )
            return "created"

        existing_data = current.get("data") or {}
        if all(existing_data.get(k) == v for k, v in encoded.items()):
            return "unchanged"

        self.patch(path, {"data": encoded})
        return "updated"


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


def main():
    target_ns = os.environ["TARGET_NAMESPACE"]
    secret_name = os.environ["SECRET_NAME"]
    realm = os.environ["REALM"]
    client_id = os.environ["CLIENT_ID"]
    base = os.environ["KEYCLOAK_URL"].rstrip("/")
    attempts = int(os.environ.get("TOKEN_ATTEMPTS", "30"))
    delay = float(os.environ.get("TOKEN_DELAY_SECONDS", "5"))

    kube_host = os.environ.get("KUBERNETES_SERVICE_HOST", "kubernetes.default.svc")
    kube_port = os.environ.get("KUBERNETES_SERVICE_PORT", "443")
    with open(f"{SA}/token", "r", encoding="utf-8") as fh:
        sa_token = fh.read().strip()
    ssl_ctx = ssl.create_default_context(cafile=f"{SA}/ca.crt")
    kube = Kubernetes(f"https://{kube_host}:{kube_port}", sa_token, context=ssl_ctx)

    if not kube.namespace_exists(target_ns):
        print(f"Namespace {target_ns} does not exist; skipping {secret_name} sync.", flush=True)
        return 0

    token = admin_token(base, os.environ["KEYCLOAK_USER"], os.environ["KEYCLOAK_PASSWORD"], attempts, delay)
    admin = f"{base}/admin/realms/{urllib.parse.quote(realm, safe='')}"
    query = urllib.parse.urlencode({"clientId": client_id})
    clients = call("GET", f"{admin}/clients?{query}", token) or []
    matches = [c for c in clients if c.get("clientId") == client_id]
    if not matches or not matches[0].get("id"):
        print(f"Client {client_id} not found in realm {realm}; skipping {secret_name} sync.", flush=True)
        return 0

    client_uuid = urllib.parse.quote(matches[0]["id"], safe="")
    secret_resp = call("GET", f"{admin}/clients/{client_uuid}/client-secret", token) or {}
    client_secret = secret_resp.get("value") or ""
    if not client_secret:
        print(f"Client {client_id} in realm {realm} has no client secret; skipping {secret_name} sync.", flush=True)
        return 0

    state = kube.upsert_secret(
        target_ns,
        secret_name,
        {"client_id": client_id, "client_secret": client_secret},
    )
    print(f"Secret {target_ns}/{secret_name}: {state}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
