# Campaigns on ATI

Three releases in namespace `campaigns`, installed by [`install/campaigns.sh`](install/campaigns.sh):

| Release | Chart, pinned in | Application repository |
|---|---|---|
| `campaigns` (Frappe) | `oan-campaigns-service.chart` | `oan_campaign_manager_service` |
| `campaigns-gateway` (APISIX routes) | `oan-campaigns-gateway.chart` | `oan_campaign_manager_service` |
| `campaigns-ui` (portal) | `oan-campaigns-ui.chart` | `oan_campaign_manager_ui` |

- **Versions**: release candidates `N.N.N-rc.N`. The `main` build of an application publishes its charts to
  `repository/staging/` and opens the pull request here that sets its pins ([chart channels](../../docs/chart-channels.md)).
  A pin file exists once that first pull request is merged.
- **Values**: not here. `helm/environments/uat/<chart>.yaml` of the application repository, read at the commit the pinned
  chart was built from.
- **Web addresses**: `campaigns-service-oan.ati.gov.et` (API) and `campaigns-oan.ati.gov.et` (portal), routed to APISIX by
  `ingress.routes` in [`values/ati-platform.yaml`](values/ati-platform.yaml).

## Before the first install

1. Namespace `campaigns`, created in Rancher.
2. `install/ati-platform.sh`: the pull Secret `ecr-creds` and the two routes. DNS records for both names.
3. Secret `oan-frappe-common-db`: `install/frappe-db-secret.sh campaigns ...`.
4. Secrets `oan-campaigns-secrets` and `oan-campaigns-messaging`, the Keycloak clients and the values marked **Fill in**:
   `docs/operations/deploy.md` of `oan_campaign_manager_service` and `docs/deploy.md` of `oan_campaign_manager_ui`.

## Each release

After the pull request with the new pins is merged, from an up-to-date `main`:

```sh
export KUBECONFIG=<oan-cluster kubeconfig>
DRY=1 environments/ati/install/campaigns.sh      # server-side dry run
environments/ati/install/campaigns.sh
```

`ONLY="campaigns campaigns-gateway"` installs just the service and its routes, `ONLY=campaigns-ui` just the portal.

Roll back with `helm rollback <release> <revision> -n campaigns`, then set the pins back to that version. A rollback does
not undo database migrations.
