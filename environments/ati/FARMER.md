# Farmer registry on oan-cluster (prepared 2026-12-01, not installed)

Release `farmer-registry`, namespace `farmer`. Both names are fixed: the database and user names come from the release
name (`farmer_registry`, `farmer_registry_user`, `farmer_registry_idgenerator`).

| File | What |
|---|---|
| [farmer-registry.chart](farmer-registry.chart) | `openg2p-farmer-registry` **1.0.2-staging.5** + sha256 (= oan-helm `repository/staging/SHA256SUMS` and `releases/channels.json`) |
| [values/farmer.yaml](values/farmer.yaml) | ATI's settings, after [values/domain.yaml](values/domain.yaml) |
| [install/farmer.sh](install/farmer.sh) | checks the pin and the prerequisites, then `helm upgrade --install` (`DRY=1`: server dry run) |
| [install/farmer-secrets.sh](install/farmer-secrets.sh) | the Secrets the chart reads but does not create |
| [install/db-admin-secret.sh](install/db-admin-secret.sh), [install/db-router-check.sh](install/db-router-check.sh) | each database server's admin password as a Secret in `db-proxy` (for the router's setup Job); an end-to-end check of the router |
| `ati-platform` **0.5.0** | adds the database router `db-proxy/db-router`, configured entirely from `dbRouter` in [values/ati-platform.yaml](values/ati-platform.yaml) (nothing else changes) |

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
- It picks the server **by database name** (`dbRouter.databases`), through HAProxy, so each server's failover handling
  still applies. A database not in the list is refused.
- Clients sign in with **their own** user and password. The router looks the user up on the server of the database
  asked for and passes the SCRAM sign-in through. **Superusers are refused** (the lookup excludes them). A password
  change on a server works at once, with nothing to update in the router.

**Every setting is a value** under `dbRouter` in [values/ati-platform.yaml](values/ati-platform.yaml) (defaults and the
full list: `charts/ati-platform/values.yaml`). A change is an edit there plus `install/ati-platform.sh` (or Rancher
Upgrade with the same edit); the pods roll one at a time. Nothing is edited by hand on the servers or in the cluster.

| To | Edit |
|---|---|
| add a registry | its databases under `databases`, e.g. `crop_registry: registry` |
| add a server | `servers.<name>: {host, port, adminSecret}`, after `install/db-admin-secret.sh <adminSecret> <reach the VM>` |
| change a PgBouncer setting | `pgbouncer.<PgBouncer's own name>` (e.g. `max_client_conn: 3000`); `<name>: null` removes a default |
| pool one database (transaction mode) | its long form: `farmer_registry: {server: registry, pool_mode: transaction, pool_size: 40}` |
| size / image | `replicas`, `resources`, `image` |

The chart fixes only what its own wiring needs (listen address and port, `auth_type`, `auth_file`, `auth_query`) and
refuses values that would break it (a database naming an unknown server, a per-database `host`, a fixed setting),
before anything is applied. It also makes the sign-in pieces itself, so there is no separate step:

- Secret `db-proxy/db-router-auth`: the password of role `pgbouncer_auth`, generated on the first install and kept;
- Job `db-proxy/db-router-setup`, after every install and upgrade: on each server, as `postgres` (password from the
  server's `adminSecret`), role `pgbouncer_auth` (LOGIN, nothing else) and function `pgbouncer.get_auth` (returns
  one non-superuser's stored SCRAM secret, callable only by that role). The password goes to the server only in a
  statement with statement logging and `pg_stat_statements` switched off for it. A missing `adminSecret` stops the
  install before anything is applied.

| Name in [values/farmer.yaml](values/farmer.yaml) | Host | Used by |
|---|---|---|
| `global.postgresqlHost` | `db-router.db-proxy` (the router) | db-seed (registry DB + master_data + awe), sanity, reporting views, id-generator, `COMMON_DB_HOSTNAME` |
| `global.registryDBHost` | `registry-db.db-proxy` (HAProxy → registry primary) | staff API, partner API, Celery (their registry DB); the two database-creation jobs, which sign in as the server's admin |
| chart default `commons-postgresql.commons` | commons-db | the master-data settings |

Tested on 2026-12-01 and again on 2026-12-02 for 0.5.0, with Docker: two PostgreSQL 16 servers (every statement
logged; one with `pg_stat_statements`), the setup Job's script and the router's configuration exactly as the chart
renders them, read-only root filesystem, user 70:

| Test | Result |
|---|---|
| `farmer_registry_user` → `farmer_registry`; `master_data_user` → `master_data`; `awe_user` → `awe`; `audit_manager_user` → `audit_manager` | each reaches its own server |
| wrong password; a user against another server's database; a database not in the list | refused |
| `postgres` (superuser) through the router | refused ("no such user") |
| password changed on the server | new password works at once |
| asyncpg (incl. prepared statements), psycopg2, SQLAlchemy (both); `pg_isready` (db-seed's wait) | work |
| a database in the long form with `pool_mode: transaction` | works |
| setup Job: role + function on both servers; run again | both made; the re-run changes nothing |
| the router's password in either server's log, or in `pg_stat_statements` | not there. Control: with only statement logging switched off, `pg_stat_statements` **does** keep the password (the ATI servers load it), hence the Job also switches that off |

PgBouncer on the VMs: **.204 has PgBouncer 1.22.0** (`:6432`, held, running, no databases configured yet, open to the 5
workers; DB-SETUP.md step 9); **.206 has none**. The router does not use either: it runs in the cluster. The one on .204
is configured by a file on the VM (`hosts/pg/pgbouncer.ini`), and each registry would need three hand edits there
(database line, `pgbouncer_hba.conf` line, the user's SCRAM secret copied into `userlist.txt`). Nothing uses it; pooling,
if a registry needs it, is a per-database setting in the router (above). Proposed: retire it (stop and disable the
service, close 6432 in ufw, drop HAProxy's 6432 entry from `values/ati-platform.yaml`), with your approval. To check a VM:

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

`CP` runs a command on a control-plane node; the command after the Secret name reaches the server's VM.

```sh
environments/ati/install/db-admin-secret.sh registry-db-admin <reach the registry primary VM>   # once per server
environments/ati/install/db-admin-secret.sh commons-db-admin  <reach the commons-db VM>
DIFF=1 environments/ati/install/ati-platform.sh   # what 0.5.0 changes: only the router's objects
environments/ati/install/ati-platform.sh          # ati-platform 0.5.0: router + its setup Job (role + function on both servers)
environments/ati/install/db-router-check.sh       # Commons' users through the router -> the commons-db address
environments/ati/install/farmer-secrets.sh
DRY=1 environments/ati/install/farmer.sh          # server dry run: kinds and names only
environments/ati/install/farmer.sh
CHECK_FARMER=1 environments/ati/install/db-router-check.sh   # farmer_registry_user -> the registry primary's address
```

A Rancher upgrade of ati-platform to 0.5.0 with the stored values does **not** add the router (its settings are new
in `values/ati-platform.yaml`); use the script the first time. Later router changes can go either way (RANCHER.md).

## Later registries

Add their databases to `dbRouter.databases` (e.g. `livestock_registry: registry`) in
[values/ati-platform.yaml](values/ati-platform.yaml) and re-run `install/ati-platform.sh`: a values change, no new chart
version, no step on the servers. Their values files follow `farmer.yaml`.
