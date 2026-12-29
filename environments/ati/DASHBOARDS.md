# Dashboards on oan-cluster (UAT)

The registry dashboards and the shared OAN dashboard, as staging runs them (`scripts/ci/deliver_staging_dashboards.sh`):
the same charts and images, with UAT's addresses (`<name>-oan.ati.gov.et`, [HOSTS.md](HOSTS.md)), the Gateway
`istio-system/oan` ([ISTIO.md](ISTIO.md)) and ati-platform's pull secret `ecr-creds` ([ECR-PULL.md](ECR-PULL.md)).

| Part | Release / namespace | Chart | Values | Address |
|---|---|---|---|---|
| Farmer dashboard API | `farmer-registry` / farmer (`dashboardApi`) | `openg2p-farmer-registry` (farmer-registry.chart) | `values/farmer.yaml` | none (ClusterIP `farmer-registry-dashboard-api`) |
| Crop dashboard API | `cropsown-registry` / crop (`dashboardApi`) | `openg2p-cropsown-registry` | `values/crop.yaml` (already on) | none |
| Livestock dashboard API | `livestock-registry` / live (`dashboardApi`) | `openg2p-livestock-registry` | `values/livestock.yaml` (already on) | none |
| Farmer dashboard UI | `farmer-registry-dashboard` / farmer | `repository/farmer-registry-dashboard-0.1.2.tgz` | `values/farmer-dashboard.yaml` | `farmer-registry-dashboard-oan.ati.gov.et` |
| Crop dashboard UI | `cropsown-registry-dashboard` / crop | `repository/cropsown-registry-dashboard-0.1.2.tgz` | `values/cropsown-dashboard.yaml` | `cropsown-registry-dashboard-oan.ati.gov.et` |
| Livestock dashboard UI | `livestock-registry-dashboard` / live | `repository/livestock-registry-dashboard-0.1.2.tgz` | `values/livestock-dashboard.yaml` | `livestock-registry-dashboard-oan.ati.gov.et` |
| Shared dashboard (oan_dashboards) | `oan-dashboards` / commons | `addons/oan-dashboards` | `values/oan-dashboards.yaml` | `oan-dashboard-oan.ati.gov.et` |

Differences from staging, and why:

- **Pull secret:** `ecrPullSecret.enabled: false` + `imagePullSecrets: [ecr-creds]`. The charts' own ECR refresher uses
  the AWS node role, which ATI has not (STAGING-TO-ATI-CONFIG.md §5.3); the dashboards run their own ServiceAccounts,
  so the `default` ServiceAccount's pull secret does not reach them.
- **`iamSetup.grantUsers: []`:** staging grants the sample approvers, who do not exist on UAT; a listed user that does not
  exist fails the setup Job. Give users the client role `Dashboard Viewer` (client `<registry>-registry-dashboard`,
  realm `staff`) in Keycloak, or list them and re-run.
- **A2C:** `A2C_DASHBOARD_API_URL` is empty, so the Access to Credit dashboard is not offered until UAT's A2C gateway
  address is set.

## Install

Nothing else changes: each release is in its own namespace, and the farmer upgrade only adds the Deployment and Service
`farmer-registry-dashboard-api` (checked with `helm template`, same chart version).

1. **DNS:** four more A records → 10.1.165.53: `farmer-registry-dashboard-oan`, `cropsown-registry-dashboard-oan`,
   `livestock-registry-dashboard-oan`, `oan-dashboard-oan` (`.ati.gov.et`; ATI's certificate covers them).
2. **Farmer dashboard API:** `environments/ati/install/farmer.sh` (`DRY=1` first). Farmer's pods roll once.
3. **Dashboards:** `environments/ati/install/dashboards.sh` (`DRY=1` first; `ONLY=<release>` for one). It stops before
   Helm if a namespace lacks `ecr-creds` or `commons-keycloak`, or a dashboard API Service is missing.

## Check

```sh
kubectl -n farmer get deploy farmer-registry-dashboard-api farmer-registry-dashboard
kubectl -n crop get deploy cropsown-registry-dashboard-api cropsown-registry-dashboard
kubectl -n live get deploy livestock-registry-dashboard-api livestock-registry-dashboard
kubectl -n commons get deploy oan-dashboards
```

Each registry dashboard's smoke Job (`<release>-smoke`) reads three charts through the dashboard API; its log says which
failed. Then open the four addresses and log in as a staff user with `Dashboard Viewer`.
