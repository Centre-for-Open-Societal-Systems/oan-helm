# A2C on ATI

Three releases in namespace `a2c`, installed by [`install/a2c.sh`](install/a2c.sh):

| Release | Chart, pinned in | Application repository |
|---|---|---|
| `a2c` (Frappe) | `oan-a2c-service.chart` | `oan_a2c_service` |
| `a2c-gateway` (APISIX routes) | `oan-a2c-gateway.chart` | `oan_a2c_service` |
| `a2c-ui` (UI) | `oan-a2c-ui.chart` | `oan_a2c_ui` |

- **Versions**: release candidates `N.N.N-rc.N`. The `main` build of an application publishes its charts here and opens the
  pull request that sets its pins ([chart channels](../../docs/chart-channels.md)). `oan-a2c-gateway.chart` exists once the
  first one is merged. The service and the gateway always have the same version.
- **Values**: not here. `helm/environments/uat/<chart>.yaml` of the application repository, read at the commit the pinned
  chart was built from.
- **Older pins**: `-staging.N` pins predate this. `ONLY=a2c A2C_STORAGE_CLASS=harvester-rwx` still installs such a service
  pin, with [`values/oan-a2c-service.yaml`](values/oan-a2c-service.yaml). The UI and the gateway need a release candidate.
- **Web addresses**: `a2c-service-oan.ati.gov.et` (API) and `a2c-oan.ati.gov.et` (UI), routed to APISIX by `ingress.routes`
  in [`values/ati-platform.yaml`](values/ati-platform.yaml). DNS and the Frappe site's name: [HOSTS.md](HOSTS.md).

## Before the first release candidate

1. `install/ati-platform.sh`: the pull Secret `ecr-creds` and the two routes. DNS records for both names.
2. Secret `oan-frappe-common-db`: `install/frappe-db-secret.sh a2c ...`.
3. Partner webhooks: Secrets `a2c-bank-loan-status-webhook` and `a2c-openg2p-consent-webhook` in `a2c`
   (`apisix/README.md` of `oan_a2c_service`). The script warns when one is missing.
4. After the first install of the service, APISIX needs its copy of Secret `a2c-frappe-service-credential`: upgrade the
   APISIX release, then restart its pods. The script warns until the copy matches.

## Each release

After the pull request with the new pins is merged, back up the site database and the `sites` volume. Then, from an
up-to-date `main`:

```sh
export KUBECONFIG=<oan-cluster kubeconfig>
DRY=1 environments/ati/install/a2c.sh      # server-side dry run
environments/ati/install/a2c.sh
```

`ONLY="a2c a2c-gateway"` installs just the service and its routes, `ONLY=a2c-ui` just the UI.

Roll back with `helm rollback <release> <revision> -n a2c`, then set the pins back to that version. A rollback does not
undo database migrations.
