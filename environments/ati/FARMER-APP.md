# Farmer app backend on oan-cluster (installed 2026-12-08)

The farmer app's backend (mobile BFF, [oan_farmer_app_service](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service),
a Frappe app with `oan_auth_service`): one API host in front of A2C, grievance and the consent manager, plus the
farmer app's login. Two Helm releases in namespace **`farmer-app`**, installed together by
[`install/farmer-app.sh`](install/farmer-app.sh):

| Release | Chart (pin) | From | Values |
|---|---|---|---|
| `farmer-app` | `oan-farmer-app-service` 0.0.1-staging.6 ([pin](oan-farmer-app-service.chart)); image pinned by digest in the chart | oan-helm staging channel (built from the app's `staging` branch) | [`values/hosts/farmer-app.yaml`](values/hosts/farmer-app.yaml) (generated), [`values/oan-farmer-app-service.yaml`](values/oan-farmer-app-service.yaml) |
| `farmer-app-gateway` | `oan-farmer-app-gateway` 0.0.1-develop.10 ([pin](oan-farmer-app-gateway.chart)): APISIX routes only | oan-helm develop channel, the only one it is published to; its route templates are the same as the app's `staging` branch (`apisix/k8s`, compared 2026-12-05) | [`values/oan-farmer-app-gateway.yaml`](values/oan-farmer-app-gateway.yaml) |

## Web addresses

| Name | What | Route |
|---|---|---|
| `farmer-app-service-oan.ati.gov.et` | the API the mobile app calls (`/v1/auth/...`, `/a2c/v1/...`, `/grievance/v1/...`, `/consent/v1/...`) | Traefik → Istio → ati-platform route → APISIX (`api6-gateway`) → routes of `farmer-app-gateway` → Frappe gunicorn |
| `farmer-app-service-desk-oan.ati.gov.et` | the Frappe desk (admin: OAN Farmer App Settings, OAN IAM Service rows) | Traefik → Istio → ati-platform route → Frappe nginx (`farmer-app-frappe:8080`) |

Both need A records → 10.1.165.53 in ATI's DNS (not requested yet). ATI's `*.ati.gov.et` certificate covers both.
The desk does not go through APISIX: the gateway chart's desk route only answers HTTPS at APISIX (it redirects plain
HTTP), and here HTTPS ends at Traefik, so APISIX only sees HTTP.

**Site name `farmer-app-service`** (permanent: the site's folder and its database name come from it). It carries no
domain on purpose, so a domain change never means renaming the site (A2C's site is named after its old web address).
Frappe picks the site by the Host header: nginx and the gateway send `farmer-app-service`. The public address is
Frappe's `host_name` (for the links it builds); `install/farmer-app.sh` builds it from [`values/domain.yaml`](values/domain.yaml)
(`farmer-app-service` + `hostSuffix` + `baseDomain`) and passes it to both releases. Checked in the app's code
(2026-12-07): nothing builds a public address from the site name; the app's own token issuer defaults to it.

## Before the install, in order

1. **Storage.** Every Frappe pod mounts the `sites` volume (ReadWriteMany, StorageClass `harvester-rwx`). On
   2026-12-07 05:36 UTC it did not work: Harvester's NFS endpoint for A2C's volume (`10.1.165.166`) answered neither
   ping nor port 2049 from any worker. Only one worker had mounted it, and its kernel logged
   `nfs: server 10.1.165.166 not responding`; A2C's pods on two other workers waited on `NetworkFS ... is not ready` or
   `mount ... exit status 32`. Install only when A2C's pods (same chart family) run on every worker.
2. **Namespace `farmer-app`**: create it in Rancher, in its own project, like the other app namespaces.
3. **`environments/ati/install/ati-platform.sh`** (values/ati-platform.yaml): `farmer-app` in `ecr.namespaces`
   (Secret `ecr-creds` there) and the two routes above. Helm stops if the namespace does not exist yet.
4. **`CP=... environments/ati/install/frappe-db-secret.sh farmer-app <reach the service-db VM>`**: Secret
   `farmer-app/oan-frappe-common-db`, service-db's `postgres` password, VM → pipe → kubectl (never printed). The
   create-site Job signs in with it and creates the site's own database and user on oan-service-db-01 (through
   `service-db.db-proxy`, as A2C).
5. **`DRY=1 environments/ati/install/farmer-app.sh`**, then without `DRY`. The script checks the namespace, both
   Secrets, `db-proxy/service-db`, the StorageClass and ATI's APISIX (`apisix-gateway`, `apisix-redis-master`,
   IngressClass `apisix`), then renders both releases through `install/hosts-check.sh`.
   Then check the site really installed, not only that its Job is Complete: `bench --site farmer-app-service list-apps`
   in a gunicorn pod lists frappe, oan_auth_service and oan_farmer_app_service. The frappe chart's create-site Job
   takes the exit status of `tee`, not `bench`: an install that crashes (2026-12-07: the sites volume's NFS server went
   away) counts as done, and its retry sees "already exists". Recovery is a reinstall from scratch: uninstall the
   `farmer-app` release, delete PVC `farmer-app-frappe`, drop the site's database and user on service-db (the
   `db_name` in its site_config.json), run the script again.
6. **DNS**: the two names above.

The chart generates and keeps (Helm `keep`) Secret `oan-farmer-app-service-admin` (Frappe Administrator password) and
`oan-farmer-app-service-jwt` (the key that signs the app's tokens; losing it logs every user out).

## What does not work on ATI yet (decisions, not install steps)

| | Chart default (rows written by its site-settings Job, ATI names from `values/hosts/farmer-app.yaml`) | On ATI |
|---|---|---|
| Farmer login | one option: National ID through eSignet (`bene-iam-oan`, issuer `esignet-oan`) | eSignet and the IAM beneficiary portal are OFF in Commons (decided 2026-11-30): no farmer login until one is decided |
| Backend `a2c` | `https://a2c-service-oan.ati.gov.et` | the route is in `values/ati-platform.yaml`; it answers once ati-platform is upgraded and release `a2c-gateway` is installed. The Frappe site is named `a2c-service.oan.ati.gov.et` |
| Backend `grievance` (+ attachment routes) | `https://grievance-service-oan.ati.gov.et`; Service `grievance-backend` for the file routes | grievance is installed (2026-12-07), but `grievance-service-oan` has no DNS record yet: grievance calls through the farmer app answer 503 (2026-12-08). The file routes need a Service `grievance-backend` in `farmer-app` that reaches grievance over TLS: not made yet |
| Backend `consent` | `https://consent-manager-bene-oan.ati.gov.et/api/consent-manager-bene` | the consent manager's beneficiary API is OFF on ATI |
| Backend `marketplace` | `https://api.nmis.click/api` (outside ATI) | needs internet access from the cluster |

The backend rows are written only when missing; edits in the desk (OAN Farmer App Settings) are kept.

## Notes

- **Rate limits** (APISIX `limit-count`, per client address, 60/min on most routes): ATI's APISIX takes the client
  address from `X-Forwarded-For` and trusts the pod network (`realIpFrom`/`trustedAddresses` 10.42.0.0/16).
  **Checked 2026-12-08: it sees a node, not the client**, so every user of every APISIX route (farmer app, grievance, DA)
  shares one limit. The ingress address 10.1.165.53 is a kube-vip address on a control-plane node, Traefik runs only on
  the workers, and Service `kube-system/rke2-traefik` has `externalTrafficPolicy: Cluster`: kube-proxy on that node
  replaces the client address with the node's pod-network address (10.42.x) before Traefik sees the request. The fix is
  in ATI's cluster configuration: keep the client address up to Traefik (`externalTrafficPolicy: Local`, with the
  kube-vip address only on nodes that run Traefik, or PROXY protocol from a load balancer), plus Traefik's
  `forwardedHeaders.trustedIPs` for any proxy in front of 10.1.165.53.
- **Worker disks**: 222 GiB each since Rancher rebuilt the workers on 2026-12-07 (were 29 GB, with evictions). The
  app image goes onto every worker that runs one of its 7 Deployments (HPA 1–3 each).
- **Redis** (cache and queue, from the frappe chart): `bitnamilegacy/redis` pinned by digest in the values file, and
  **no volume** (memory only, as grievance): new Harvester block volumes did not mount after the node rebuild
  (2026-12-07, "The hot-plug volume ... is not ready", `ati-setup` note for ATI). A Redis restart drops queued background
  jobs; the scheduler queues its jobs again. Turning a volume back on for an installed release: delete the two Redis
  StatefulSets first (their volumeClaimTemplates cannot change), then `install/farmer-app.sh`.

## Releasing a new version

UAT runs release candidates `N.N.N-rc.<build>`, published by the `main` branch of `oan_farmer_app_service`. They are in
`repository/main/`, except the first, `0.0.1-rc.1`, which stays in `repository/staging/` with the QA builds. The pins in the table above
predate them.

For an `-rc` version the installer uses `helm/environments/uat/<chart>.yaml` of the application repository, at the commit the
chart was built from, instead of `values/oan-farmer-app-*.yaml` here, as dev and staging do. Change UAT values there from the
first `-rc` release on, the web addresses of login options and backends included (`iamServices`, `upstreams`).
`values/domain.yaml` and `values/hosts/` are still read first.

1. In the application repository, merge `staging` into `main` (merge commit, no other changes). Jenkins gives the tested
   staging image and chart the `-rc` version, publishes both charts and opens a pull request here that moves both pins.
   Nothing is rebuilt.
2. Review and merge it. **Merging installs it on UAT** once the Jenkins job below exists: `Helm-and-Data/oan-helm-uat-farmer-app`
   runs [`scripts/ci/deliver_uat_app.sh`](../../scripts/ci/deliver_uat_app.sh): dry run, database backup,
   `install/farmer-app.sh`, then checks of the releases, images and public API. Until then, or without Jenkins, by hand:
   1. Back up the site database and the `sites` volume: a Helm rollback does not undo Frappe migrations.
   2. Run `DRY=1 environments/ati/install/farmer-app.sh`, then without `DRY`.

**The Jenkins job** ([`ci/jenkins/uat-app.Jenkinsfile`](../../ci/jenkins/uat-app.Jenkinsfile)) installs only when a push to
`main` moved one of the two pins, and only the release whose pin moved. It refuses a version that it cannot tell is newer than what
UAT runs: one older, or a candidate of the same `N.N.N` as a running `-staging` or `-develop` build, which number separately. Such a
release is installed by hand, after checking that it is newer. Its first build, and one started by a person without `DELIVER`, is a dry run. Its database
backups stay in the cluster, in `sites/farmer-app-service/private/release-backups/` on the `sites` volume; nothing deletes them.

**When it fails**, no later merge retries it. Read the log, look at `helm history farmer-app -n farmer-app` and the
`site-config` Job (it runs `bench migrate`), fix the cause, then start a build with `DELIVER` ticked. Do not roll back
without restoring the database backup too.

**Setting it up, once:**
1. An oan-cluster administrator applies [`rbac/farmer-app-deployer-rbac.yaml`](rbac/farmer-app-deployer-rbac.yaml); its header says which
   address the kubeconfig needs, and what to do when Jenkins reaches only Rancher.
2. A Jenkins administrator uploads that kubeconfig as the secret file `uat-farmer-app-deployer-kubeconfig`, then runs
   `ci/jenkins/apply-job.sh oan-helm-uat-farmer-app uat-farmer-app-deployer-kubeconfig oan-helm-fork-token`.
3. The job's first build is a dry run on the agent `oan-ci-deploy`. It must be green before anybody relies on the job: only it
   proves the Jenkinsfile, the credential and the access to oan-cluster, which the checks of a pull request cannot.
4. A pin merged before the job existed is not installed by that first build. Its log then ends with `NOT ON UAT YET` and the
   releases: start a build with `DELIVER` ticked to install them, and watch it, as it is the first real backup and install.
