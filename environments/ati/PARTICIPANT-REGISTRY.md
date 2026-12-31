# Participant Registry on oan-cluster

The register of the organisations that work with OAN (banks first) and of the people who act for them. Source:
`Centre-for-Open-Societal-Systems/participant-registry`. One release, installed like the DA registry it was made from.

| Release | Namespace | Chart (pinned) | Values | Web addresses (each `-oan.ati.gov.et`) |
|---|---|---|---|---|
| `participant-reg` | `participant-registry` | `openg2p-participant-registry` ([pin](participant-registry.chart)) | [values/participant-registry.yaml](values/participant-registry.yaml), [values/hosts/participant-registry.yaml](values/hosts/participant-registry.yaml) | `participant-registry` (staff portal), `staff-participant` (staff API), `partner-participant` (partner API), `idgenerator-participant` |

**State (2026-12-31): not installed.** These files are prepared; nothing on the cluster names the registry yet (no
namespace, no databases in the router, no DNS records).

The databases are `participant_reg` and `participant_reg_idgenerator` on registry-db: the chart makes the names from
the release name, so the release must stay `participant-reg`.

## First install

Each step is a file in this folder; run them from the repository root with the usual `REMOTE` / `HELM` / `KUBECTL` /
`CP` for a control-plane node (the header of each script).

1. **Namespace.** ATI creates `participant-registry` in Rancher, in a project of its own, as for the other registries.
2. **DNS.** ATI adds four A records → 10.1.165.53: `participant-registry-oan`, `staff-participant-oan`,
   `partner-participant-oan`, `idgenerator-participant-oan` (`.ati.gov.et`). The certificate and the Traefik and Istio
   entry already cover them ([HOSTS.md](HOSTS.md)). Without DNS the release installs, but its IAM registration hook
   fails and Helm reports `failed`, as the other registries did on 2026-12-04; run step 6 again once the records exist.
3. **Platform.** `install/ati-platform.sh`: [values/ati-platform.yaml](values/ati-platform.yaml) now names the two
   databases under `dbRouter.databases` and the namespace under `ecr.namespaces` and
   `objectStoreCredentialsRbac.namespaces`. After it, `ecr-creds` is in the namespace and the router knows the
   databases.
4. **Commons.** `install/commons.sh services`: [values/commons-services.yaml](values/commons-services.yaml) now names
   the namespace under `credentialsSync`, which copies `commons-minio` into it.
5. **Secrets.** `install/participant-registry-secrets.sh`: copies `registry-db-admin`, `commons-keycloak`,
   `master-data-db-user`, `awe-db-user` and `commons-services-staff-portal` into the namespace. No value is printed.
6. **Install.** `DRY=1 install/participant-registry.sh` first (server-side dry run, lists what would be created), then
   `install/participant-registry.sh`. It stops before Helm when a Secret of steps 3 to 5 is missing, when the router
   does not know `participant_reg`, or when a web address is not `<name>-oan`.

## After the first install, in Keycloak

The chart's hooks make the registry's clients, and realm `partner` when it is missing (it was missing on 2026-12-31:
`https://keycloak-oan.ati.gov.et/realms/partner` answered 404). Four things stay with an administrator; the registry
runs without them, and each feature waits for its own. They are described in the participant-registry repository.

| What | Needed for | Described in |
|---|---|---|
| Email settings of realm `partner` (Realm settings → Email) | the mail in which a bank user sets their password | `docs/keycloak-users.md` |
| Roles `partner_manager` (Partner Management) and `CONSENT_MANAGER_ADMIN` (Consent Manager) for the service account of client `participant-reg-staff-portal` | setting an approved bank up as a partner (`PARTNER_SETUP_ENABLED`) | `docs/partner-setup.md` |
| Client `a2c-service` in realm `staff` | A2C adding and changing bank staff (`STAFF_ADMIN_APP_CLIENT_IDS`) | `docs/a2c-staff-api.md` |
| Client `partner-portal` in realm `partner` (the client bank staff sign in with) | `partner_id` in its token, for A2C. Until it exists the realm hook waits ten minutes for it on every install and upgrade, then goes on without failing the release | `docs/keycloak-users.md` |

## Upgrades

After the first install the registry delivers itself, as the Farmer registry does. A push to its `main` branch (an
approved merge of `staging`) builds the images from `main`, packages the chart as `<version>-main.<n>`, runs a server
dry run and then `helm upgrade --atomic` on this cluster from the Jenkins controller, and publishes the chart to
`repository/main/` (participant-registry `ci/pipelines/main.groovy`, `ci/deploy/deploy-prod.sh`). It never installs a
missing release and never moves the release to an older chart. Its operator job stays for the pinned chart:
`prod-dry-run`, `prod-deploy` (with a database backup reference) and `prod-rollback`.

Both read the files of this folder at the commit pinned in the registry's `ci/deploy/oan-chart-prod.json`, each by
SHA-256, so a change here reaches production only when that pin moves to a commit that has it. Before the first run
the Jenkins administrator adds the credential `prod-participant-kubeconfig` (a kubeconfig for this cluster, made as
`prod-farmer-kubeconfig` was).

The first main build must carry a higher version than the chart of the first install: versions sort as SemVer, so
`0.1.1-main.3` is older than `0.1.1-staging.2` and would be refused. The version bump of the next staging promotion
takes care of it.

`install/participant-registry.sh` stays the way to install by hand. A chart built from the registry's `main` branch
(`-main.N`) is looked for in `repository/main/` first, any other version in `repository/staging/`.

## Differences from staging

| | staging | ATI |
|---|---|---|
| Web addresses | `participant-registry`, `staff-participant-registry`, `partner-participant-registry`, `idgenerator-participant-registry` (`.qa.oanstaging.com`) | the four names above, the API names shortened like the other ATI registries |
| Databases | Commons PostgreSQL in the cluster | registry-db (.204) for the registry's two, the router `db-router` for `master_data`, `awe`, `audit_manager` |
| Database admin password | Secret `commons-postgresql` | Secret `registry-db-admin` |
| `master_data` password | Secret `master-data` | Secret `master-data-db-user` |
| Image pulls | the release's own ECR refresher | `ecr-creds` from ati-platform |
| Celery | one process per CPU | four (`--concurrency=4`) |
| Sample approver passwords | set by a hook | off |
