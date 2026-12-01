# Farmer registry on oan-cluster (prepared 2026-12-01, not installed)

Release `farmer-registry`, namespace `farmer`. Both names are fixed: the database and user names come from the release
name (`farmer_registry`, `farmer_registry_user`, `farmer_registry_idgenerator`).

| File | What |
|---|---|
| [farmer-registry.chart](farmer-registry.chart) | `openg2p-farmer-registry` **1.0.2-staging.5** + sha256 (= oan-helm `repository/staging/SHA256SUMS` and `releases/channels.json`) |
| [values/farmer.yaml](values/farmer.yaml) | ATI's settings, after [values/domain.yaml](values/domain.yaml) |
| [install/farmer.sh](install/farmer.sh) | checks the pin and the prerequisites, then `helm upgrade --install` (`DRY=1`: server dry run) |
| [install/farmer-secrets.sh](install/farmer-secrets.sh) | the Secrets the chart reads but does not create |
| [install/db-router-auth.sh](install/db-router-auth.sh), [install/db-router-check.sh](install/db-router-check.sh) | the database router's sign-in role and an end-to-end check |
| `ati-platform` **0.4.0** | adds the database router `db-proxy/db-router` (nothing else changes: checked against the deployed manifest) |

## Chart

From oan-helm's **staging channel** (`repository/staging/`, Rancher repository `oan-staging`): promoted from
`1.0.2-develop.8` (source commit `a5eb792`), images pinned by digest inside the chart. Not the `oan-helm` repository's
`openg2p-farmer-registry` 1.0.0-dev.24 (6 Nov): farmer's chart moved to the farmer-registry repository (`helm/`) after it.

## Values ([values/farmer.yaml](values/farmer.yaml))

Every web address follows `global.baseDomain`. The chart writes them as `...{{ .Values.global.baseDomain }}...` and
evaluates them when it renders (`common.tplvalues.render`, i.e. `tpl`), so Rancher's values view shows the template text
while the pods get `https://keycloak.oan.ati.gov.et` etc. `farmer.yaml` sets only what the chart cannot work out:

| Setting | Chart default (New Dev) | ATI |
|---|---|---|
| `gateway:` of the 5 routes (staffUi, staffApi, partnerApi, beneApi, idgenerator) | `istio-system/development` (not templated) | `istio-system/oan` |
| `global.minioHost`, staff UI `CSP_SRC_IMG` | `minio-farmer.<domain>` | `garage.<domain>` (Garage; buckets `default`, `documents`, `templates` exist) |
| `analytics.dashboards.enabled` | true | false (no Superset on ATI; same as dev and staging) |
| `sampleApproverPassword.enabled` | true | false (no sample users) |
| database hosts | `commons-postgresql` everywhere | see Database |

Render check (domain.yaml + farmer.yaml, `helm lint` clean): 42 objects; routes `farmer-registry.`, `staff-farmer.`,
`partner-farmer.`, `idgenerator-farmer.oan.ati.gov.et` on `istio-system/oan`; no `development`, `minio-farmer`,
Superset or unevaluated template left.

## Database

The farmer databases live on the **registry server** (registry-db: primary .204, replica .203); `master_data`, `awe`
and `audit_manager` stay on **commons-db** (.206). One chart setting, `global.postgresqlHost`, names the host for the
registry database **and** `master_data` **and** `awe` in the same job (db-seed; also sanity and the reporting views), so
one name has to reach both servers. That name is the **database router** `db-router.db-proxy.svc.cluster.local:5432`
(ati-platform 0.4.0):

- PgBouncer 1.25.2 (edoburu/pgbouncer, pinned by digest), 2 pods, **session mode**: it routes, it does not pool, so
  prepared statements, `SET`, advisory locks and `LISTEN` behave as on a direct connection.
- It picks the server **by database name** (`dbRouter.databases` in [values/ati-platform.yaml](values/ati-platform.yaml)),
  through HAProxy, so each server's failover handling still applies. A database not in the list is refused.
- Clients sign in with **their own** user and password. The router looks the user up on the server of the database
  asked for (role `pgbouncer_auth`, function `pgbouncer.get_auth`, in each server's `postgres` database; made by
  `install/db-router-auth.sh`) and passes the SCRAM sign-in through. **Superusers are refused** (the lookup excludes
  them). A password change on a server works at once, with nothing to update in the router.

| Name in [values/farmer.yaml](values/farmer.yaml) | Host | Used by |
|---|---|---|
| `global.postgresqlHost` | `db-router.db-proxy` (the router) | db-seed (registry DB + master_data + awe), sanity, reporting views, id-generator, `COMMON_DB_HOSTNAME` |
| `global.registryDBHost` | `registry-db.db-proxy` (HAProxy → registry primary) | staff API, partner API, Celery (their registry DB); the two database-creation jobs, which sign in as the server's admin |
| chart default `commons-postgresql.commons` | commons-db | the master-data settings |

Tested on 2026-12-01 with Docker (two PostgreSQL 16 servers + the router built from this chart's rendered
configuration, read-only root filesystem, user 70):

| Test | Result |
|---|---|
| `farmer_registry_user` → `farmer_registry`; `master_data_user` → `master_data`; `awe_user` → `awe`; `audit_manager_user` → `audit_manager` | each reaches its own server |
| wrong password; a user against another server's database; a database not in the list | refused |
| `postgres` (superuser) through the router | refused ("no such user") |
| password changed on the server | new password works at once |
| asyncpg (incl. prepared statements), psycopg2, SQLAlchemy (both); `pg_isready` (db-seed's wait) | work |
| `install/db-router-auth.sh` end to end (stand-in kubectl): role + function on both servers, re-run, the password not in either server's log | as expected |

PgBouncer on the VMs: **.204 has PgBouncer 1.22.0** (`:6432`, held, running, no databases configured yet, open to the 5
workers); **.206 has none**. The router does not use either: it runs in the cluster. To check a VM:

```sh
dpkg-query -W -f='${Package} ${Version} ${Status}\n' pgbouncer     # installed?
systemctl is-enabled pgbouncer; systemctl is-active pgbouncer      # enabled / running?
sudo ss -ltnp | grep -E ':6432 '                                   # listening?
sudo grep -A20 '^\[databases\]' /etc/pgbouncer/pgbouncer.ini       # routes configured?
```

## Secrets in namespace `farmer`

`install/farmer.sh` refuses to run while one is missing.

| Secret | From | Needed by |
|---|---|---|
| `registry-db-admin` (`postgres-password`) | registry primary VM, `/root/.openg2p/postgres-password` | the two database-creation jobs (required) |
| `commons-keycloak` | copy of commons | keycloak-init: the farmer client in Keycloak (required) |
| `master-data-db-user`, `awe-db-user` | copies of commons | db-seed (required); sanity |
| `commons-services-staff-portal` | copy of commons | the farmer APIs' service-account client (optional in the pods, but master data and partner calls fail without it) |
| `audit-manager`, `consent-manager` | copies of commons | sanity |
| `commons-minio`, `ecr-creds` | already there (commons-services credentials sync, ati-platform) | object store, image pulls |

The copies are re-applied on every run of `install/farmer-secrets.sh`; re-run it when a Commons Secret changes.
The chart generates `farmer-registry`, `farmer-registry-idgenerator`, `farmer-registry-staff-portal` and
`farmer-registry-awe-callback-hmac` itself.

## Before the install

1. **ATI's DNS + public certificate for `*.oan.ati.gov.et`** (as for Commons). The farmer services fetch tokens from
   `https://keycloak.oan.ati.gov.et/...` and use `https://garage.oan.ati.gov.et` as their S3 endpoint; the
   IAM registration after the install needs it too. Without it the install ends `failed` and the registry does not
   work.
2. The Commons IAM registrations re-run after that (COMMONS.md, "To finish").
3. ATI's ECR key can pull `eoan/farmer-registry/*` (Commons' images from the same registry already pull).
4. Worker disks: 36-56 % used with Commons only; the farmer images add several GB per node. Ask ATI to enlarge them.

## Install order (review first; nothing here has been run on the cluster or the VMs)

`CP`, `REG` and `COM` run a command on a control-plane node, the registry primary VM and the commons-db VM.

```sh
environments/ati/install/db-router-auth.sh        # role + function on .204 and .206, Secret db-proxy/db-router-auth
environments/ati/install/ati-platform.sh          # ati-platform 0.4.0: adds db-router (4 objects, nothing else changes)
environments/ati/install/db-router-check.sh       # Commons' users through the router -> the commons-db address
environments/ati/install/farmer-secrets.sh
DRY=1 environments/ati/install/farmer.sh          # server dry run: kinds and names only
environments/ati/install/farmer.sh
CHECK_FARMER=1 environments/ati/install/db-router-check.sh   # farmer_registry_user -> the registry primary's address
```

`db-router-auth.sh` must run before ati-platform 0.4.0: the router pods mount its Secret. A Rancher upgrade of
ati-platform to 0.4.0 with the stored values does **not** add the router (its settings are new in
`values/ati-platform.yaml`); use the script.

## Later registries

Add their databases to `dbRouter.databases` (e.g. `livestock_registry: registry`) in
[values/ati-platform.yaml](values/ati-platform.yaml) and re-run `install/ati-platform.sh`: a values change, no new chart
version. Their values files follow `farmer.yaml`.
