import base64, json, os, ssl, sys, time, urllib.error, urllib.parse, urllib.request
SA = "/var/run/secrets/kubernetes.io/serviceaccount"
def req(m, u, t=None, f=None, b=None, ct="application/json", ctx=None):
    h, d = {}, None
    if f is not None: d, h["Content-Type"] = urllib.parse.urlencode(f).encode(), "application/x-www-form-urlencoded"
    elif b is not None: d, h["Content-Type"] = json.dumps(b).encode(), ct
    if t: h["Authorization"] = f"Bearer {t}"
    with urllib.request.urlopen(urllib.request.Request(u, data=d, headers=h, method=m), timeout=30, context=ctx) as r:
        x = r.read()
    return json.loads(x) if x else None
def main():
    ns, name, realm, cid = os.environ["TARGET_NAMESPACE"], os.environ["SECRET_NAME"], os.environ["REALM"], os.environ["CLIENT_ID"]
    kc = os.environ["KEYCLOAK_URL"].rstrip("/")
    kb = f"https://{os.environ.get('KUBERNETES_SERVICE_HOST', 'kubernetes.default.svc')}:{os.environ.get('KUBERNETES_SERVICE_PORT', '443')}"
    tok, ctx = open(f"{SA}/token").read().strip(), ssl.create_default_context(cafile=f"{SA}/ca.crt")
    try: req("GET", f"{kb}/api/v1/namespaces/{ns}", tok, ctx=ctx)
    except urllib.error.HTTPError as e:
        if e.code == 404: return print(f"Namespace {ns} absent; skip.") or 0
        raise
    at = None
    for i in range(1, 31):
        try: at = req("POST", f"{kc}/realms/master/protocol/openid-connect/token", f={"grant_type": "password", "client_id": "admin-cli", "username": os.environ["KEYCLOAK_USER"], "password": os.environ["KEYCLOAK_PASSWORD"]})["access_token"]; break
        except (urllib.error.URLError, KeyError, ValueError): time.sleep(5)
    if not at: raise SystemExit("no keycloak token")
    adm = f"{kc}/admin/realms/{urllib.parse.quote(realm, safe='')}"
    cs = [c for c in (req("GET", f"{adm}/clients?clientId={urllib.parse.quote(cid, safe='')}", at) or []) if c.get("clientId") == cid]
    if not cs or not cs[0].get("id"): return print(f"Client {cid} absent; skip.") or 0
    sec = (req("GET", f"{adm}/clients/{urllib.parse.quote(cs[0]['id'], safe='')}/client-secret", at) or {}).get("value") or ""
    if not sec: return print(f"Client {cid} has no secret; skip.") or 0
    enc = {k: base64.b64encode(v.encode()).decode() for k, v in {"client_id": cid, "client_secret": sec}.items()}
    sp = f"{kb}/api/v1/namespaces/{ns}/secrets/{name}"
    try: cur = req("GET", sp, tok, ctx=ctx)
    except urllib.error.HTTPError as e:
        if e.code != 404: raise
        cur = None
    if cur is None: req("POST", f"{kb}/api/v1/namespaces/{ns}/secrets", tok, b={"apiVersion": "v1", "kind": "Secret", "metadata": {"name": name, "namespace": ns}, "type": "Opaque", "data": enc}, ctx=ctx); print(f"{ns}/{name}: created")
    elif not all((cur.get("data") or {}).get(k) == v for k, v in enc.items()): req("PATCH", sp, tok, b={"data": enc}, ct="application/strategic-merge-patch+json", ctx=ctx); print(f"{ns}/{name}: updated")
    else: print(f"{ns}/{name}: unchanged")
if __name__ == "__main__": sys.exit(main() or 0)
