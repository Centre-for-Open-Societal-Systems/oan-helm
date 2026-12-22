# OAN Import External Records

OpenAgriNet (OAN) Imported Records application, developed in the OAN
[oan-import-external-records](https://github.com/Centre-for-Open-Societal-Systems/oan-import-external-records)
repository: Odoo 17 Community with the modules `g2p_draft_publish`, `g2p_ati_integrations` and `g2p_ati_gen2_publish`.
Reviewers turn imported farmer records (8028 and NMIS) into farmer drafts and approve them; approved drafts are sent
to the Gen 2 Farmer Registry's Partner API (`/partner/ingest_data`), once sending is turned on.

| Source | GitHub repository |
| --- | --- |
| OAN application | [oan-import-external-records](https://github.com/Centre-for-Open-Societal-Systems/oan-import-external-records) |
| OAN Helm sources | [oan-helm](https://github.com/Centre-for-Open-Societal-Systems/oan-helm/tree/main/charts/oan-import-external-records) |

## What it installs

| Resource | Values key | Default |
| --- | --- | --- |
| Deployment + Service (`<release>-odoo`, port 8069): Odoo, with its scheduled actions in the same process | `odoo` | 1 replica, `Recreate` |
| PersistentVolumeClaim `<release>-filestore` (5 Gi, kept on uninstall): sessions and attachments | `odoo.filestore` | Always |
| PostgreSQL StatefulSet (`<release>-postgres`, 10 Gi): Odoo's own database `oan` | `postgres` | Always |
| ConfigMap `<release>`: `odoo.conf` without passwords, and the module install script | `odoo` | Always |
| ECR pull secret `oan-import-external-records-ecr`: hook Job + CronJob every 6 hours, node IAM role | `ecrPullSecret` | Enabled |
| VirtualService `<release>` | `virtualService` | Off |

Each start of the pod runs two init containers before Odoo serves:

1. `config` writes `odoo.conf` with `db_password` and `admin_passwd` from the Secret, into a memory volume.
2. `modules` installs `odoo.install` (`g2p_ati_gen2_publish`, which installs the other two) when the database does
   not have it yet, otherwise upgrades `odoo.update`. Then, once per database (the system parameter
   `oan_import_external_records.admin_password_set` marks it done), it sets the password of the user `admin` from
   the Secret, and on every start it sets the `odoo.settings` system parameters that have no value yet.

Odoo serves the one database `odoo.database` (`db_name`, `dbfilter`); the database manager is off (`list_db`).

## Reaching it

Without a route: `kubectl -n farmer-services port-forward svc/<release>-odoo 8069`, then http://localhost:8069 and
log in as `admin` with the Secret's `ODOO_ADMIN_PASSWORD`. `GET /web/health` answers without a login.

For a public route set `virtualService.enabled`, `virtualService.host` (an agreed host in the environment's
`endpoints.yaml`) and `virtualService.gateway`; Odoo then runs with `proxy_mode`.

## What it writes

Only its own PostgreSQL and filestore. `g2p_ati_gen2_publish` sends to the registry only when
**Send farmers to the Registry** is on in Imported Records → Configurations → Settings (system parameter
`g2p_ati_gen2_publish.enabled`, `False` at install). `odoo.settings` never overwrites a parameter that has a value,
so values cannot turn it on behind an administrator's back, and a change made in Settings is kept.

## Credentials

Nothing secret is in values. The Secret `existingSecret` (default `oan-import-external-records`) holds:

| Key | Purpose |
| --- | --- |
| `POSTGRES_PASSWORD` | The bundled PostgreSQL (user `odoo`), Odoo's `db_password` |
| `ODOO_MASTER_PASSWORD` | Odoo's master password (`admin_passwd`), which guards the database service |
| `ODOO_ADMIN_PASSWORD` | The password of the user `admin` on a new database; change it later in Odoo, not here |

The delivery creates the Secret with three random passwords when it is missing. Read the admin password with
`kubectl -n farmer-services get secret oan-import-external-records -o jsonpath='{.data.ODOO_ADMIN_PASSWORD}' | base64 -d`.

## Delivery

The oan-import-external-records Jenkinsfile installs the modules into a throwaway database in every build, publishes
`379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/import-external-records/odoo:<module version>-develop.<build>`
and, on `develop`, deploys this chart from oan-helm `main`:

```sh
helm upgrade --install oan-import-external-records charts/oan-import-external-records -n farmer-services \
  -f environments/dev/values/oan-import-external-records.yaml \
  --set image.tag=<version>-develop.<build> --set image.digest=<digest>
```

On `staging` (a merge from develop), nothing is built: the Jenkinsfile looks up the image develop published from
the same source tree (ECR tag `tree-<git tree hash>`) and deploys it to staging (QA) with
`environments/staging/values/oan-import-external-records.yaml`, `--reset-values` and `--atomic`.

| | dev | staging (QA) |
| --- | --- | --- |
| Values | `environments/dev/values/oan-import-external-records.yaml` | `environments/staging/values/oan-import-external-records.yaml` |
| Jenkins credential (ServiceAccount farmer/farmer-ci) | `farmer-dev-kubeconfig` | `staging-farmer-kubeconfig` |
| Namespace and deployer rights | oan-pula-integration `ci/k8s/farmer-services-deploy-rbac.yaml` | `environments/staging/rbac/farmer-services-deployer-rbac.yaml` |

After a deploy: `kubectl -n farmer-services get pods -l app.kubernetes.io/instance=oan-import-external-records`;
`kubectl -n farmer-services logs deploy/oan-import-external-records-odoo -c modules` shows the install or upgrade.
