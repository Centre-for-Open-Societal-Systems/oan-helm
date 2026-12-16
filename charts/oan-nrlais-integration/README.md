# OAN NRLAIS Integration

OpenAgriNet (OAN) NRLAIS land service, developed in the OAN
[oan-land-api-integration](https://github.com/Centre-for-Open-Societal-Systems/oan-land-api-integration)
repository. It reads the Farmer Registry's land records that still need checking (the registry view
`oan_land_enrichment_candidates`), looks each land ID up in the NRLAIS public API (spec V1.2), and sends each
farmer's results to the registry's Partner API as a signed `NRLAIS_LAND_UPDATE` message.

| Source | GitHub repository |
| --- | --- |
| OAN application | [oan-land-api-integration](https://github.com/Centre-for-Open-Societal-Systems/oan-land-api-integration) |
| OAN Helm sources | [oan-helm](https://github.com/Centre-for-Open-Societal-Systems/oan-helm/tree/main/charts/oan-nrlais-integration) |

The chart moved here from that repository's `helm/oan-land-api-integration`. Labels and selectors keep the old
chart name (`nameOverride`, default `oan-land-api-integration`), so the existing release upgrades in place, with the
same Deployments and the same PostgreSQL volume.

## What it installs

One image (`ROLE` picks the process) for the API and the Celery roles.

| Resource | Values key | Default |
| --- | --- | --- |
| API Deployment + Service (`<release>-api`, port 8000): operator UI, JSON API, `POST /v1/lookups` | `api` | Enabled |
| Lookup worker (`<release>-worker`, queues `land.lookup`, `land.control`) | `worker` | Enabled, 1 process |
| Control worker (`<release>-control`): enqueue, reclaim, analytics; no NRLAIS calls | `control` | Enabled |
| Beat (`<release>-beat`), exactly one | `beat` | Enabled |
| Redis (`<release>-redis`): broker and the fleet-wide NRLAIS rate limit | `redis` | Enabled |
| PostgreSQL StatefulSet (`<release>-postgres`, 5 Gi): the service's own queue, failure ledger and run log | `postgres` | Enabled |
| ConfigMaps `<release>` (settings) and `<release>-mapping` (`mapping.yaml`, when `mapping` is set) | `env`, `mapping` | Settings always; mapping when given |
| ECR pull secret `oan-land-api-integration-ecr`: hook Job + CronJob every 6 hours, node IAM role | `ecrPullSecret` | Enabled |
| Istio VirtualService on the environment Gateway, limited to `virtualService.paths` | `virtualService` | Disabled |

The dashboard and `/api/*` have no login: keep them off the public Gateway (only `/v1/lookups`, which checks an
API key, is routed on dev) and reach them with `kubectl port-forward svc/<release>-api 8000`.

## Credentials

Nothing secret is in values. The Secret `existingSecret` (default `oan-land-api-integration`) is read with
`envFrom`; the delivery creates a starter one, and an administrator adds the registry and NRLAIS keys:

| Key | Purpose |
| --- | --- |
| `POSTGRES_PASSWORD` | The bundled PostgreSQL (also given as `LAND_SVC_CONTROL_PGPASSWORD`) |
| `LAND_SVC_LOOKUP_API_KEY` | `POST /v1/lookups`; the registry's `OAN_LAND_LOOKUP_API_KEY` must match |
| `LAND_SVC_NRLAIS_API_KEY` | NRLAIS public API key |
| `LAND_SVC_ODOO_DATABASE_URL` | Read-only registry login (`oan_land_reader`) on `oan_land_enrichment_candidates` |
| `LAND_SVC_PARTNER_SIGNING_PRIVATE_KEY_PEM` | Signs the Partner API messages (partner `nrlais-land-partner`) |
| `LAND_SVC_KEYCLOAK_CLIENT_SECRET` | Keycloak client `nrlais-reader` |
| `LAND_SVC_APPROVER_CLIENT_SECRET` | `nrlais-approver`, only with `LAND_SVC_APPROVER_ENABLED` |

## Delivery

The oan-land-api-integration Jenkinsfile publishes
`379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/land-api-integration/land-api-service:<version>-develop.<build>`
and, on `develop`, deploys this chart from oan-helm `main`:

```sh
helm upgrade --install oan-land-api-integration charts/oan-nrlais-integration -n farmer-services \
  -f environments/dev/values/oan-nrlais-integration.yaml --set-file mapping=<app repo>/mapping.yaml \
  --set image.tag=<version>-develop.<build> --set image.digest=<digest>
```

On `staging` (a merge from develop), nothing is built: the Jenkinsfile looks up the image develop published from
the same source tree (ECR tag `tree-<git tree hash>`) and deploys it to staging (QA) with
`environments/staging/values/oan-nrlais-integration.yaml`, `--reset-values` and `--atomic`. The build fails if
develop never built that tree, so merge into staging only after develop's build has finished.

| | dev | staging (QA) |
| --- | --- | --- |
| Values | `environments/dev/values/oan-nrlais-integration.yaml` | `environments/staging/values/oan-nrlais-integration.yaml` |
| Jenkins credential (ServiceAccount farmer/farmer-ci) | `farmer-dev-kubeconfig` | `staging-farmer-kubeconfig` |
| Namespace and deployer rights | oan-pula-integration `ci/k8s/farmer-services-deploy-rbac.yaml` | `environments/staging/rbac/farmer-services-deployer-rbac.yaml` |
| Public route | `https://nrlais.development.oanstaging.com/v1/lookups` | `https://nrlais.qa.oanstaging.com/v1/lookups` |
| Partner key id | `nrlais-dev-1` | `nrlais-staging-1` |

The release name stays `oan-land-api-integration` (resource names derive from it). After a deploy:
`kubectl -n farmer-services get pods -l app.kubernetes.io/instance=oan-land-api-integration`, and the API log has
`GET /readyz ... 200`.
