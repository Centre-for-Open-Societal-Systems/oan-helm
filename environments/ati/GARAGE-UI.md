# Garage UI: a read-only view of the object store (ati-platform 0.9.0)

A web page to browse the Garage buckets and download files, at **`https://garage-ui-oan.ati.gov.et`**, with the
staff Keycloak login. It shows the buckets, their files and the cluster's health; it cannot change anything.
[Noooste/garage-ui](https://github.com/Noooste/garage-ui) **v0.14.0**, pinned by digest, as part of the `ati-platform`
release (values `garageUi`, [values/ati-platform.yaml](values/ati-platform.yaml); defaults and comments in
`charts/ati-platform/values.yaml`).

**Installed 2026-12-08** (ati-platform 0.9.0, release revision 16): Keycloak client, role, mapper and group made by the
Job; the page and the login redirect answer through the ingress. Open: the DNS record `garage-ui-oan`, and the first
users in `garage-ui-viewers`.

`garage-oan.ati.gov.et` itself is Garage's S3 API (for apps and signed download links), not a web page: opened in a
browser it answers `AccessDenied`. This UI is the page for people.

## Who can log in

Staff realm users with the client role **`viewer`** of client **`garage-ui`**: add them to the group
**`garage-ui-viewers`** (Keycloak admin console → realm `staff` → Groups → `garage-ui-viewers` → Members → Add member).
Everyone else is refused after login. Nobody is a UI administrator, and there is no password or token login.

## How it is limited

| Layer | What it allows |
|---|---|
| Garage admin token (Secret `infra/garage-ui-admin-token`) | only `GetClusterHealth`, `GetClusterStatus`, `GetClusterStatistics`, `GetNodeInfo`, `GetNodeStatistics`, `ListBuckets`, `GetBucketInfo`, `ListKeys`, `GetKeyInfo`. Garage refuses every other admin call: no layout, bucket, key or token change |
| The UI's permissions (`garageUi.accessControl`) | team `viewers` (claim `garage_ui_roles` contains `viewer`): list and read buckets and files, cluster and node status. Default deny for anyone else |
| Files | v0.14.0 reads a bucket with that bucket's own S3 key, which it fetches with `GetKeyInfo`; that key can write, so "read-only" for files is the UI's rule, not Garage's. The pod holds no more than what Secret `commons/commons-minio` already gives. With 0.15.0 (a read-only S3 key of its own, not released yet) drop `GetKeyInfo` from the scope and rotate the token |
| Downloads | signed links to `https://garage-oan.ati.gov.et` (the browser fetches the file from Garage directly) |

## Pieces

| Object | Made by |
|---|---|
| Deployment + Service `infra/garage-ui`, ConfigMap `infra/garage-ui-config` (config.yaml, no secrets) | ati-platform |
| Secret `infra/garage-ui`: session signing key (Ed25519) and the Keycloak client secret, generated on the first install and kept | ati-platform |
| Service + EndpointSlice `infra/garage-admin` → the 4 Garage VMs' admin API (:3903) | ati-platform (VM addresses from `vms`) |
| VirtualService `istio-system/oan-garage-ui-oan` (the web address) | ati-platform |
| Keycloak (realm `staff`): client `garage-ui`, its role `viewer`, a mapper to the claim `garage_ui_roles`, group `garage-ui-viewers` with the role | Job `commons/garage-ui-keycloak` after every ati-platform install/upgrade (script `charts/ati-platform/files/garage-ui-keycloak.py`, signs in with `commons/commons-keycloak`); ConfigMap and the client-secret copy `commons/garage-ui-keycloak-client` |
| Secret `infra/garage-ui-admin-token` (key `token`) | [`install/garage-ui-token.sh`](install/garage-ui-token.sh), outside Helm: the token is created on a Garage VM and piped into the Secret |

The UI reaches the admin API from its pod through the workers' addresses, which the Garage VMs already let in on 3903
(`hosts/pg/pgbouncer/clients`). Its S3 calls and Keycloak calls go to the public names (in ATI's DNS, publicly trusted
certificate).

## Install

From the repository root, with the usual `REMOTE` / `HELM` / `KUBECTL` for a control-plane node (README). On a new
cluster, after Commons (the Job needs Keycloak and its admin Secret): until then keep `garageUi.enabled: false`.

1. `CP="ssh <cp>" environments/ati/install/garage-ui-token.sh ssh <garage-1>`: the token Secret. ati-platform refuses
   to install while it is missing. By hand instead (as on 2026-12-08): on any Garage VM, with all four up
   (`sudo garage -c /etc/garage.toml status`), `sudo garage -c /etc/garage.toml admin-token create --scope <SCOPE of
   the script> --quiet garage-ui-<date>`; it prints the token once. In Rancher: Storage → Secrets → Create → Opaque,
   namespace `infra`, name `garage-ui-admin-token`, key `token`, the token as the value (no space or line break).
   Then clear the terminal. Check: `garage admin-token list` shows the name and its scope.
2. `DIFF=1 environments/ati/install/ati-platform.sh`, then without `DIFF`. Only new objects (above); nothing that exists
   changes. **Not from Rancher's Upgrade form**: the release's stored values have no `garageUi`, so 0.9.0 would install
   without the UI.
3. Job `commons/garage-ui-keycloak` log: client, role, mapper and group created, "secret matches".
4. DNS: `garage-ui-oan.ati.gov.et` → 10.1.165.53 (ATI, as the other names).
5. Add the first users to `garage-ui-viewers`.

## Operating it

| Task | How |
|---|---|
| Rotate the Garage token | `ROTATE=1` with the same command as step 1: new token, Secret replaced, UI restarted, older UI tokens deleted in Garage |
| A setting (session length, permissions, log level) | `garageUi` in values/ati-platform.yaml, `install/ati-platform.sh` (the pod restarts when config.yaml changes) |
| New garage-ui version | `garageUi.image` (tag and digest), read its CHANGELOG for config changes, `install/ati-platform.sh` |
| Turn it off | `garageUi.enabled: false`, `install/ati-platform.sh`. The objects stay (`resource-policy: keep`): delete them by hand, the Keycloak client in the console, and the token with `garage admin-token delete` |
| Logs | `kubectl -n infra logs deploy/garage-ui` (JSON); Keycloak setup: `kubectl -n commons logs job/garage-ui-keycloak` |
