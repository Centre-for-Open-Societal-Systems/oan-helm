# Environments: New Dev and staging

Readings of 5 November 2026, 20:45 to 20:55 UTC. Source for every table unless stated: live reading
(`kubectl get ns,virtualservice,gateway -A`, `helm list -A`) and repository files at `main` commit `7db1f6a`.

## 1. Overview

| Item | New Dev | Staging |
| --- | --- | --- |
| Purpose | Integration environment; every merge to `develop` deploys here | Rehearsal of promoted charts; a merge to `staging` promotes the chart `develop` already built |
| Cluster | One node, RKE2 v1.35.8, Rancher 2.15.1 | One node, RKE2 v1.33.6, Rancher 2.12.3 |
| Public host pattern | `<name>.development.oanstaging.com` | `<name>.qa.oanstaging.com` |
| Istio gateway for public hosts | `istio-system/development` (host `*.development.oanstaging.com`) | `istio-system/staging` (host `*.qa.oanstaging.com`) |
| Old host names | Retired: since 9 November 2026 the `<name>-development.oanstaging.com` records are gone from Route 53 and those names reach staging through the `*.qa.oanstaging.com` wildcard. The `istio-system/development-legacy` gateway and `environments/dev/legacy/` remain only as a record | None observed |
| Host reverse proxy | nginx file `oan-development-wildcard.conf` with server name `*.development.oanstaging.com` | nginx file `openg2p-qa-oanstaging.conf` with server name `*.qa.oanstaging.com` (installed from `environments/staging/ingress/nginx.conf` on 12 November 2026); the per-host `*.oanstaging.com` files stay until the move is verified |
| Repository values | `environments/dev/` | `environments/staging/` |

Sources: live readings of nodes, gateways and `/etc/nginx/sites-enabled`; `environments/dev/endpoints.yaml`,
`environments/staging/endpoints.yaml`.

TLS for staging: one Let's Encrypt certificate, `qa.oanstaging.com`, issued by HTTP-01 through the certbot nginx
plugin for every name in `environments/staging/ingress/certificate-names.txt` and renewed by `certbot.timer`. It
is not a wildcard certificate: a staging host that is not on the list gets a TLS error until it is added and the
certbot command in the `nginx.conf` header is re-run. See [operations-runbook.md](operations-runbook.md), section 7.

## 2. Namespaces and Helm release names

| Part | Release name | New Dev namespace | Staging namespace |
| --- | --- | --- | --- |
| Commons base | `commons` | `commons` | `commons` |
| Commons services | `commons-services` | `commons` | `commons` |
| Shared dashboard | `oan-dashboards` | `commons` | `commons` |
| Farmer registry | `farmer-registry` | `farmer` | `farmer` |
| Farmer dashboard | `farmer-registry-dashboard` | `farmer` | `farmer` |
| Farmer connector | `farmer-registry-connector`, `farmer-connector-credentials` | `farmer` | `farmer` |
| Crop sown registry | `cropsown-registry` | `crop` | `crop` |
| Crop sown dashboard | `cropsown-registry-dashboard` | `crop` | not installed |
| Crop sown connector | `cropsown-connector` | `crop` | `crop` |
| Livestock registry | `livestock-registry` | `livestock` | `live` |
| Livestock dashboard | `livestock-registry-dashboard` | `livestock` | `live` |
| Livestock connector | `livestock-connector` | `livestock` | `live` |
| Development Agent registry | `da-registry` | `da-registry` | `da-registry` |
| Logs | `loki`, `otel-agent`, `otel-gateway`, `grafana` (New Dev only) | `observability` | `observability` |

Note the Livestock namespace: `livestock` on New Dev and `live` on staging. Any command must use the
namespace of the environment it targets.

## 3. Public hostnames

Source: live reading of VirtualServices (`kubectl get virtualservice -A`). A dash means no VirtualService was
found for it.

### Registries

| Registry | Part | New Dev host | Staging host |
| --- | --- | --- | --- |
| Farmer | Staff user interface | `farmer-registry.development.oanstaging.com` | `farmer-registry.qa.oanstaging.com` |
| Farmer | Staff API | `staff-farmer.development.oanstaging.com` | `staff-farmer.qa.oanstaging.com` |
| Farmer | Partner API | `partner-farmer.development.oanstaging.com` | `partner-farmer.qa.oanstaging.com` |
| Farmer | Id generator | `idgenerator-farmer.development.oanstaging.com` | `idgenerator-farmer.qa.oanstaging.com` |
| Farmer | Connector | `connector-farmer-registry.development.oanstaging.com` | `connector-farmer-registry.qa.oanstaging.com` |
| Farmer | Dashboard | `farmer-registry-dashboard.development.oanstaging.com` | `farmer-registry-dashboard.qa.oanstaging.com` |
| Crop sown | Staff user interface | `crop-registry.development.oanstaging.com` | `crop-registry.qa.oanstaging.com` |
| Crop sown | Staff API | `staff-crop.development.oanstaging.com` | `staff-crop-registry.qa.oanstaging.com` |
| Crop sown | Partner API | `partner-crop.development.oanstaging.com` | `partner-crop-registry.qa.oanstaging.com` |
| Crop sown | Id generator | `idgenerator-crop.development.oanstaging.com` | internal host only |
| Crop sown | Connector | `connector-cropsown-registry.development.oanstaging.com` | `connector-cropsown-registry.qa.oanstaging.com` |
| Crop sown | Dashboard | `cropsown-registry-dashboard.development.oanstaging.com` | - |
| Livestock | Staff user interface | `livestock-registry.development.oanstaging.com` | `livestock-registry.qa.oanstaging.com` |
| Livestock | Staff API | `staff-livestock.development.oanstaging.com` | `staff-livestock.qa.oanstaging.com` |
| Livestock | Partner API | `partner-livestock.development.oanstaging.com` | `partner-livestock.qa.oanstaging.com` |
| Livestock | Id generator | `idgenerator-livestock.development.oanstaging.com` | `idgenerator-livestock.qa.oanstaging.com` |
| Livestock | Connector | `connector-livestock-registry.development.oanstaging.com` | `connector-livestock-registry.qa.oanstaging.com` |
| Livestock | Dashboard | `livestock-registry-dashboard.development.oanstaging.com` | `livestock-registry-dashboard.qa.oanstaging.com` (a second host, `livestock-dashboard.qa.oanstaging.com`, also exists) |
| Development Agent | Staff user interface | `da-registry.development.oanstaging.com` | - |
| Development Agent | Staff API | `staff-da-registry.development.oanstaging.com` | - |
| Development Agent | Partner API | `partner-da-registry.development.oanstaging.com` | - |
| Development Agent | Id generator | `idgenerator-da.development.oanstaging.com` | `idgenerator-da.qa.oanstaging.com` |

Drift: the Crop sown host names on staging (`staff-crop-registry`, `partner-crop-registry`) differ from the names
in `environments/staging/endpoints.yaml` (`staff-crop`, `partner-crop`). Livestock follows the file on staging
for the staff and partner APIs. The Crop sown staging VirtualServices use the namespace gateway `crop/internal`,
not `istio-system/staging`.

### Commons services

| Service | New Dev host | Staging host |
| --- | --- | --- |
| Keycloak | `keycloak.development.oanstaging.com` | `keycloak.qa.oanstaging.com` |
| Staff portal | `staff-portal.development.oanstaging.com` | `staff-portal.qa.oanstaging.com` |
| Identity staff API (also the Partner Management staff API on New Dev) | `staff-iam.development.oanstaging.com` | `staff-iam.qa.oanstaging.com` |
| Identity staff user interface | `iam-staff-ui.development.oanstaging.com` | `iam-staff-ui.qa.oanstaging.com` |
| Partner Management user interface | `partner-management.development.oanstaging.com` | `partner-management.qa.oanstaging.com` |
| Partner Management partner API | `partner-management-partner-api.development.oanstaging.com` | `partner-management-partner-api.qa.oanstaging.com` |
| Approval Workflow Engine | `awe.development.oanstaging.com` | `awe.qa.oanstaging.com` |
| Master Data API and user interface | `master-data.development.oanstaging.com`, `master-data-ui.development.oanstaging.com` | `master-data.qa.oanstaging.com`, `master-data-ui.qa.oanstaging.com` |
| Consent Manager (staff, partner, partner portal) | `consent-manager.`, `consent-manager-partner.`, `consent-partner-portal.` + `development.oanstaging.com` | same names + `oanstaging.com` |
| Aggregation | `aggregation.development.oanstaging.com` | `aggregation.qa.oanstaging.com` |
| ODK Central | `odk-central.development.oanstaging.com` | `odk-central.qa.oanstaging.com` |
| MinIO (files, console) | `minio-farmer.development.oanstaging.com`, `minio-console.development.oanstaging.com` | `minio-farmer.qa.oanstaging.com`, `minio-console.qa.oanstaging.com` |
| Audit manager | `auditmanager.development.oanstaging.com` | `auditmanager.qa.oanstaging.com` |
| eSignet | `esignet.development.oanstaging.com` | `esignet.qa.oanstaging.com` |
| Shared dashboard (private) | `oan-dashboard.development.oanstaging.com` | `oan-dashboard.qa.oanstaging.com` |
| Logs (Grafana) | `logs.development.oanstaging.com` | - |

## 4. Which Jenkins job deploys what

Source: Jenkins reading of the job tree, job configuration and the latest console text; `Jenkinsfile`,
`ci/pipelines/dev.groovy` and `ci/pipelines/staging.groovy` of each registry at `origin/develop`.

Every registry repository has one Jenkins multibranch job. Its `Jenkinsfile` loads `ci/pipelines/staging.groovy`
for the branch `staging` and `ci/pipelines/dev.groovy` for every other branch. The branch source includes only
the branches `dev`, `main`, `develop` and `staging`. Deploy stages run on the agent labelled `oan-ci-deploy`
(node `oan-ci-deploy-agent-1`, the one that reaches the clusters); build stages run on any build agent.

| Registry | Jenkins job | `develop` branch deploys to | `staging` branch deploys to | Credential name for the cluster |
| --- | --- | --- | --- | --- |
| Farmer | `Gen2-Package/farmer-registry` | New Dev, release `farmer-registry`, namespace `farmer` | staging, same names | `farmer-dev-kubeconfig`; `staging-farmer-kubeconfig` |
| Crop sown | `Gen2-Package/cropsown-regsitry` | New Dev, release `cropsown-registry`, namespace `crop` | staging, namespace `crop`, through `scripts/ci/deliver_staging.sh` | `crop-dev-kubeconfig`; `staging-rke2-kubeconfig` |
| Livestock | `Gen2-Package/livestock-registry` | New Dev, namespace `livestock` | staging, namespace `live`, through `deliver_staging.sh` | `livestock-dev-kubeconfig`; `staging-rke2-kubeconfig` |
| Development Agent | `DA/da-registry` | New Dev, namespace `da-registry` | staging, namespace `da-registry`, through `deliver_staging.sh` | `da-registry-newdev-kubeconfig`; `staging-rke2-kubeconfig` |
| Registry seed data | `Helm-and-Data/OAN-Helm-and-Data/openg2p-data` | `develop` only (no `staging` branch) | - | Not verified |
| Master Data | `MDS/mds` | job exists for `develop` and `staging`; last runs started by timer | - | Not verified: the target of each branch |
| Registry dashboards | inside the registry jobs on New Dev (`ci/dashboard/deploy-ui.sh`) | New Dev | staging script `scripts/ci/deliver_staging_dashboards.sh` | - |
| Farmer connector on staging | script `scripts/ci/deliver_staging_farmer_connector.sh` | - | staging | - |
| Commons services | `ci/jenkins/staging-commons.Jenkinsfile` on `main` (Jenkins job `Helm-and-Data/oan-helm-staging-commons`, defined in `ci/jenkins/jobs/oan-helm-staging-commons.xml` and created by `ci/jenkins/apply-job.sh`; until it exists, Commons upgrades are by hand: the last were services revision 20 = 1.0.0-dev.41 and base revision 9 on 12 Nov 2026) | - | staging, release `commons-services`, namespace `commons`, through `scripts/ci/deliver_staging_commons.sh` | `staging-commons-deployer-kubeconfig` (ServiceAccount `commons/commons-deployer`, `environments/staging/rbac/commons-deployer-rbac.yaml`); `staging-commons-secret-values` |
| Commons services, ODK bootstrap and OAN Messaging on New Dev | `ci/jenkins/dev-commons.Jenkinsfile` on `main` (Jenkins job `Helm-and-Data/oan-helm-dev-commons`, defined in `ci/jenkins/jobs/oan-helm-dev-commons.xml` and created by `ci/jenkins/apply-job.sh`; until it exists, New Dev Commons upgrades are by hand: the last was services revision 45 = 1.0.0-dev.41 on 16 Nov 2026) | New Dev, releases `commons-services`, `odk-bootstrap` and `oan-messaging`, namespace `commons`, through `scripts/ci/deliver_dev_commons.sh`, `scripts/ci/deliver_dev_odk_bootstrap.sh` and `scripts/ci/deliver_dev_oan_messaging.sh` | - | `dev-commons-deployer-kubeconfig` (ServiceAccount `commons/commons-deployer` on New Dev, `environments/dev/rbac/commons-deployer-rbac.yaml`); `dev-commons-secret-values` |
| Leads API and telephony on oan_dev (10.0.1.131) | `Jenkinsfile` of Centre-for-Open-Societal-Systems/leads-api (multibranch job `oan-package/leads-api`, branch `dev`: every build, leads namespace only), stage `Deploy (Helm → leads namespace)`; other branches opt in with the build parameter `DEPLOY_LEADS_NS`; Helm runs on `oan-ci-deploy` through `ci/deploy-leads-helm.sh` | oan_dev, release `leads-api` (leads-api + telephony subchart), namespace `leads` | - (staging leads-api is ArgoCD, oan-kustomize overlay `staging`, namespace `platform`) | `oan-dev-kubeconfig` (ServiceAccount `a2c/jenkins-a2c-deployer`, `admin` in `leads` through `deployNamespaces` in `environments/dev/values/oan-cluster-access.yaml`); `dev-leads-secret-values` |

### Commons base on staging

Both Commons deliveries run as ServiceAccount `commons/commons-deployer`
(`environments/staging/rbac/commons-deployer-rbac.yaml`, applied once by the cluster admin). The registry
deployer `live/livestock-ci` has no rights in `commons`. This ServiceAccount has rights in `commons` only, but there
it can read every Secret, including the Keycloak and Postgres admin passwords. Helm keeps its release revisions as
Secrets and the charts own password Secrets, so this cannot be narrowed. The file explains how to build the
kubeconfig for Jenkins credential `staging-commons-deployer-kubeconfig` without printing the token.

Creating the job, once: apply the RBAC file and upload both credentials, then
`JENKINS_URL=https://jenkins.oanstaging.com JENKINS_USER=... JENKINS_TOKEN=... ci/jenkins/apply-job.sh oan-helm-staging-commons staging-commons-deployer-kubeconfig staging-commons-secret-values`.

The script stops if either credential id is missing (it checks ids, never values). Creating the job scans the
repository and builds `main`, which delivers only what differs from the records on staging. Later changes to the job
are made in the XML and applied by the same command.

### ODK bootstrap on staging

`scripts/ci/deliver_staging_commons_odk_bootstrap.sh` (stage `Deliver ODK bootstrap` of `staging-commons.Jenkinsfile`, after
Commons services) delivers `addons/odk-bootstrap` with `environments/staging/values/odk-bootstrap.yaml`, as on New Dev,
and records it in ConfigMap `odk-bootstrap-delivery`. Its hook Job makes sure each registry's ODK Central project has the
`OAN test submitter` app user on the registry's published forms and keeps the token in a Secret in `commons`
(`odk-test-submitter-farmer`, `-crop`, `-livestock`). No ODK app user, role or QR code is made by hand.

Before Commons services, every build of `main` runs `scripts/ci/deliver_staging_commons_base.sh` for the base
release `commons` (chart `openg2p-commons-base`). No parameters, no click.

1. `environments/staging/commons-base.chart` pins `<version> <sha256>`. The archive is downloaded from the OpenG2P
   Helm repository and checked against the sha256, because OpenG2P can republish a version.
2. The release keeps its saved values. They are a full copy of the chart defaults with the staging passwords and
   cannot be rebuilt from git. `environments/staging/values/commons-base.yaml` is applied over them with
   `--reuse-values`. So deleting a key from the overlay changes nothing on staging: the saved value stays. To
   change a value, set the new value in the overlay. A key that must go back to the chart default needs its
   default value written into the overlay.
3. `--reuse-values` does not pick up a new chart version's defaults, so the script delivers only the version the
   release already runs. It refuses a pin with another version. A version change is a reviewed manual upgrade,
   after which the pin is moved to match.
4. ConfigMap `commons-base-delivery` records the pin, the archive sha256 and the sha256 of the overlay. If staging
   already runs exactly that, the script stops. Otherwise it runs a server-side dry run, then
   `helm upgrade --reuse-values --atomic --wait`, then writes the record.

The first delivery applies the overlay as it is on `main`, including the Kafka controller heap and memory limit
(#153).

**Is staging exposed to the republished 2.3.4 build? Yes, by the same mechanism.** `openg2p-commons-base-2.3.4` was
republished (see `docs/release/versions.md`, section 4): the archive pinned for New Dev is not the build New Dev runs, and
moves the Keycloak, Garage API and Kafka UI routes. The staging pin is the same file content (`2.3.4 734ebe01...989cf`), and
the script checks only that the installed chart name and version equal the pin and that the download matches the pin. It does
not compare the archive with the build the release was installed from, so on any build of `main` where the record differs, a
staging release installed from an older 2.3.4 build is upgraded to the pinned one. The overlay is what keeps the routes right on
staging (`global.baseDomain: qa.oanstaging.com`, `kafkaUi.istio.virtualservice.gateway: istio-system/staging`), not a check.
Whether staging already took the pinned archive is on the cluster: `kubectl get configmap commons-base-delivery -n commons -o
jsonpath='{.data.delivered}'` shows `archive=`; if it is `734ebe01...989cf`, staging has been running it since its Garage move.
Before the next staging base change, the dry run (`helm upgrade --reuse-values ... --dry-run=server`, then a `helm diff` or a
look at Gateway and VirtualService `commons-keycloak`, `commons-garage-api` and `commons-kafka-ui`) is the check.

### Commons services on staging

Every build of `main` runs `scripts/ci/deliver_staging_commons.sh`. Staging follows `environments/staging/commons-services.chart`
(the chart version, an archive in `repository/`) and `environments/staging/values/commons-services.yaml`. No
parameters, no click.

1. Checks the pinned archive against `repository/SHA256SUMS`.
2. Compares the pin and the sha256 of the values and secret files with ConfigMap `commons-services-delivery` in
   namespace `commons`, the record of the last successful delivery. If they match, it stops. Otherwise it delivers,
   so a failed delivery is retried by the next build of `main`.
3. Fails if the release's saved values hold a key that neither the staging values nor the secret values file
   sets. `--reset-values` would drop it. The merged values are rendered by `helm template` of a throwaway chart,
   so the deploy agent needs no YAML library. Only key names are printed.
4. Runs a server-side dry run, then `helm upgrade --reset-values --atomic --wait`, then writes the record.

The first delivery is not a no-op. It applies `master-data.geoSeed.load.samples: true` (#151), so the geo-seed hook
loads the pack's sample people. Until staging Master Data is on the pack's geography, the hook warns that their
place codes are not published.

The secret values file (Jenkins secret-file credential `staging-commons-secret-values`) holds the values that are
not kept in git: `keymanager.p12KeystorePass` and
`odk-central.odk-central-enketo.{enketoSecret,enketoLessSecret}`. Create it once from the saved values on the
staging host (JSON is valid YAML for Helm), then upload it as that credential and delete the file:

```
sudo KUBECONFIG=/etc/rancher/rke2/rke2.yaml helm get values commons-services -n commons -o json | python3 -c '
import json, sys
v = json.load(sys.stdin)
out = {"keymanager": {"p12KeystorePass": v["keymanager"]["p12KeystorePass"]},
       "odk-central": {"odk-central-enketo": {k: v["odk-central"]["odk-central-enketo"][k]
                                               for k in ("enketoSecret", "enketoLessSecret")}}}
print(json.dumps(out))' > commons-secret-values.yaml
```

### Commons on New Dev

Every build of `main` runs, in job `oan-helm-dev-commons`:

1. `scripts/ci/deliver_dev_novu.sh`: Novu as a release of its own, `novu` in `commons`, from the OpenG2P chart `novu`. The pin is
   `environments/dev/novu.chart` (`<version> <sha256>`, checked against the downloaded archive), the values
   `environments/dev/values/novu.yaml`, applied with `--reset-values`; the record is ConfigMap `novu-delivery`. The release
   reads the Secrets `commons-novu`, `commons-novu-mongodb` and `commons-novu-redis-password`, which the admin made; the script
   checks they have the expected key names (never a value) and stops if not. Routes use the existing gateway
   `istio-system/development` (hosts `novu-api`, `novu-ws` and `novu` under `development.oanstaging.com`). Then it delivers
   `addons/novu-bootstrap` (`environments/dev/values/novu-bootstrap.yaml`): a Job that stores the Development API key in
   `commons-novu` (key `api-key`; it does nothing when the key is there), and, only with `SEED_NOVU_WORKFLOWS`, the workflows.
2. `scripts/ci/copy_dev_novu_api_key.sh`: the registries (`farmer`, `crop`, `livestock`, `da-registry`) read Secret
   `commons-novu`, key `api-key`, in their own namespace, but the bootstrap Job stores it in `commons` only. The script
   copies that one key (never the admin password or the other keys) into each namespace listed in
   `environments/dev/commons-novu-api-key.namespaces`, key to key through a pipe, never printed. It waits up to 10 minutes
   for the key. Once, as the cluster admin, apply `environments/dev/rbac/commons-novu-api-key-rbac.yaml`, which makes the
   empty Secret in those namespaces and lets `commons-deployer` read and change that one Secret only (no create right on
   Secrets).
3. `scripts/ci/deliver_dev_commons.sh`: the same steps as Commons services on staging, with
   `environments/dev/commons-services.chart`, `environments/dev/values/commons-services.yaml`,
   `environments/dev/commons-services.retired-keys` and the New Dev record `commons-services-delivery`.
4. `scripts/ci/deliver_dev_odk_bootstrap.sh`: `addons/odk-bootstrap` with `environments/dev/values/odk-bootstrap.yaml`,
   record `odk-bootstrap-delivery`. Its hook Job keeps each registry's ODK test-submitter token in a Secret in `commons`.

New Dev's Commons base release (`commons`) and `oan-dashboards` stay out of the job: they have no New Dev values in
git, and the pinned `openg2p-commons-base-2.3.4` archive is not the build New Dev runs (republished; it would move the
Keycloak, Garage API and Kafka UI routes), so the base release is upgraded by hand after review. The base chart's own
Novu is off on New Dev (`novu.enabled: false` in `environments/dev/values/commons-base.yaml`).

The release name is `novu`, not `commons` (taken by the base release), so the workloads are `novu-novu-api`, `-worker`, `-ws` and
`-dashboard`. The deployer Role in `commons-deployer-rbac.yaml` covers every kind the Novu chart and the bootstrap render, so
no RBAC change is needed for them.

**Novu workflows are loaded once, on request.** The workflows Job deletes and recreates every workflow of the same id, so it
would wipe edits made in the Novu dashboard if it ran on every delivery. It is therefore not rendered by default
(`workflows.enabled: false` in `addons/novu-bootstrap`). To load the workflows, start the job with the boolean parameter
`SEED_NOVU_WORKFLOWS` on (it defaults to off, and a build from a push or a scan never sets it). That run delivers the
bootstrap with `--set workflows.enabled=true`, waits for the Jobs, prints their log if they fail, and records
`novu-workflows=seed` in `novu-delivery`. The next normal build finds a different record and delivers the bootstrap with
`--reset-values`, so the Job is gone again; nothing saved with the release keeps it on. The workflow definitions and email
templates (`addons/novu-bootstrap/files`) are the ones of `openg2p-commons-base` 2.3.4.

The seed is once only: a second build with `SEED_NOVU_WORKFLOWS` on, started while the record still says
`novu-workflows=seed`, stops with "nothing to deliver". To load the workflows again (this replaces them), run a normal
build first (parameter off), then a build with the parameter on.

**New Dev follows the newest commons-services release by itself.** The release workflow's step
`scripts/ci/pin_dev_chart.py` writes the released chart into `environments/dev/commons-services.chart` in the same
release commit, so a chart change reaches New Dev with no second pull request. The pin only moves forward, only for
the `1.0.0-dev.<n>` series, and only to a chart whose archive is in `repository/` and `repository/SHA256SUMS`.
Staging is not moved: it is promoted by hand, after New Dev is verified. A change that must not reach New Dev yet
should not be merged to `main`.

Creating the job, once, on New Dev and in Jenkins (the same steps as staging):

1. As the cluster admin on the New Dev box, apply `environments/dev/rbac/commons-deployer-rbac.yaml`. The file says
   how to build the kubeconfig for credential `dev-commons-deployer-kubeconfig` without printing the token.
2. Build the secret values file from the New Dev saved values, as for staging but with the Enketo API key as well,
   upload it as secret-file credential `dev-commons-secret-values`, and delete the file:

```
sudo KUBECONFIG=/etc/rancher/rke2/rke2.yaml helm get values commons-services -n commons -o json | python3 -c '
import json, sys
v = json.load(sys.stdin)
out = {"keymanager": {"p12KeystorePass": v["keymanager"]["p12KeystorePass"]},
       "odk-central": {"odk-central-enketo": {k: v["odk-central"]["odk-central-enketo"][k]
                                               for k in ("enketoSecret", "enketoLessSecret", "enketoApiKey")}}}
print(json.dumps(out))' > commons-secret-values.yaml
```

3. `JENKINS_URL=https://jenkins.oanstaging.com JENKINS_USER=... JENKINS_TOKEN=... ci/jenkins/apply-job.sh oan-helm-dev-commons dev-commons-deployer-kubeconfig dev-commons-secret-values`.

With the values on `main` when this was written, the guard's only unset saved keys on New Dev were those four secret
keys and the hand-set `master-data.geoSeed.image`, which `environments/dev/commons-services.retired-keys` retires.

Not verified: which job or person runs `deliver_staging_dashboards.sh` and
`deliver_staging_farmer_connector.sh`. No Jenkins job in the job tree references them. They are scripts that
run from a checkout of this repository.

Latest builds read on 5 November 2026:

| Job and branch | Build | Result | Started by |
| --- | --- | --- | --- |
| Farmer `develop` | 150 | aborted (timeout exceeded) | push event |
| Farmer `staging` | 28 | success | user `admin` |
| Crop sown `develop` | 255 | success | push event |
| Crop sown `staging` | 28 | failure (upgrade timed out, rollback also failed) | user `admin` |
| Livestock `develop` | 188 | aborted by `admin` | branch indexing |
| Livestock `staging` | 11 | success | user `admin` |
| Development Agent `staging` | 6 | failure (post-upgrade hook timed out, rolled back) | user `admin` |

The folder `Gen2-Package` has a "no automatic triggers" property for branches matching `^(develop|staging)$`
with strategy `NONE`. Even so, recent `develop` builds were started by push events. Not verified: exactly which
events start a build today.

## 5. Staging state at the time of reading

| Registry | Staging state |
| --- | --- |
| Farmer | Release deployed (revision 4, chart rc.813) |
| Livestock | Release deployed (revision 57, chart rc.432) |
| Crop sown | Release `failed` at revision 21; three new pods in `ImagePullBackOff`; the older pods from 17 days ago still run; see [operations-runbook.md](operations-runbook.md) section 5 |
| Development Agent | Release revision 3 (a rollback to revision 1). Deployments: only `da-registry-id-generator`. A seed job `da-registry-db-seed` has run for more than 30 minutes in `Init:1/2` |

## 6. Where New Dev and staging differ

See [versions.md](versions.md) section 6 for versions. In addition:

| Difference | New Dev | Staging |
| --- | --- | --- |
| Approval policy keys in the Approval Workflow Engine database | 36 keys, including `registry.change_request.da`, `registry.intake_form.da`, `registry.change_request.cropsown-farmer.default` and the `livestock-farmer` pair | 25 keys; no Development Agent policy and no `cropsown-farmer` policy; extra keys named `...stgserver_cropsown` |
| Partner ids registered in Partner Management | 20 | 8 |

Source: live read-only queries of the tables `approval_policy` (database `awe`) and `pm_partners` (database
`partner_management`) in `commons-postgresql-0`. The partner ids are listed in
[integration-contracts.md](integration-contracts.md).
