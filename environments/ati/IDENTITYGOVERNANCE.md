# Identity governance on ATI

Three releases in namespace `identitygovernance`, installed by
[`install/identitygovernance.sh`](install/identitygovernance.sh):

| Release | Chart, pinned in | Application repository |
|---|---|---|
| `identitygovernance` (central RBAC) | `oan-identitygovernance-service.chart` | `oan_identitygovernance_service` |
| `identitygovernance-gateway` (APISIX route) | `oan-identitygovernance-gateway.chart` | `oan_identitygovernance_service` |
| `identitygovernance-ui` | `oan-identitygovernance-ui.chart` | `oan_identitygovernance_ui` |

- **Versions**: release candidates `N.N.N-rc.N`. The `main` build of an application publishes its charts to
  `repository/staging/` and opens the pull request here that sets its pins ([chart channels](../../docs/chart-channels.md)).
  A pin file exists once that first pull request is merged.
- **Values**: not here. `helm/environments/uat/<chart>.yaml` of the application repository, read at the commit the pinned
  chart was built from.
- **Web addresses**: `identitygovernance-service-oan.ati.gov.et` (API, browser login) and
  `identitygovernance-oan.ati.gov.et` (UI), both to APISIX by `ingress.routes` in
  [`values/ati-platform.yaml`](values/ati-platform.yaml).

## Before the first install

1. Namespace `identitygovernance`, created in Rancher.
2. `install/ati-platform.sh`: the pull Secret `ecr-creds` and the two routes. DNS records for both names.
3. The `central-rbac` client in the Keycloak `staff` realm (standard flow and service account on, redirect URI
   `https://identitygovernance-service-oan.ati.gov.et/auth/callback`), and its secret in Secret
   `central-rbac-keycloak-client`, key `client_secret`.

## Each release

After the pull request with the new pins is merged, from an up-to-date `main`:

```sh
export KUBECONFIG=<oan-cluster kubeconfig>
DRY=1 environments/ati/install/identitygovernance.sh      # server-side dry run
environments/ati/install/identitygovernance.sh
```

`ONLY="identitygovernance identitygovernance-gateway"` installs just the service and its route,
`ONLY=identitygovernance-ui` just the UI.

Roll back with `helm rollback <release> <revision> -n identitygovernance`, then set the pins back to that version.
