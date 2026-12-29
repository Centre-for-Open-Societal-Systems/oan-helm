# openg2p-farmer-registry: agristack history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.16-agristack.3

<!-- source-commit: 6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9 version: 1.0.16-agristack.3 -->
Published 2026-12-29. Archive SHA-256 `0b2a99cb6e94cef01261198668ab7faebad7a3091fe706893985b6f9f2945aec`.

- Change: Add the missing common words to the language file (#589)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6d9c4baf8969](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9)
- Changes since 1.0.16-agristack.2: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/417f75672b88ad2f3db431ac18c706857c8365dd...6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.3@sha256:1478d19b0214de613f5657f39f54ed3f910e0a55908f7dba4198c7d4acc331f4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.3@sha256:1048764699fa33fef3a00ba001cd55a9bb7c91e4b9e11daa09c1e7e474ccdf4c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.3@sha256:1734dfafe45772cf161f5c1805206525f14f2f7d149494aab99ece1d79dc0c9b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.3@sha256:281ad07d1e17542af1fa595f9d9ce668ad47598a159ea22004e841e4c99f1eee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.3@sha256:281ad07d1e17542af1fa595f9d9ce668ad47598a159ea22004e841e4c99f1eee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.3@sha256:7c8a676847f766a0d020a5e7cd9d8f6ed3372d424cffad9e004be458939656bf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.3@sha256:e7a5cc6a47c97a214913818b80046f6b30c1ff445ec5757705ae9f5acfeef194` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.3.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.16-agristack.2

<!-- source-commit: 417f75672b88ad2f3db431ac18c706857c8365dd version: 1.0.16-agristack.2 -->
Published 2026-12-29. Archive SHA-256 `ccb097d5caf45b40ff00cb92402d61f382be0dbda4012339fe5c297bc35d5d55`.

- Change: Move the location save test to platform 1.3.2 (#586)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@417f75672b88](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/417f75672b88ad2f3db431ac18c706857c8365dd)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.2@sha256:fbc634a18a9588e7e6412d76dd5e990be4c77c117f1ebc1973180f715450c71e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.2@sha256:e9c363a6069e1ea09857814f4eb201dc4ebc1e792bda431c7b685b6aa6231b7c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.2@sha256:9ec0be130e5aeaf519a5537bf83db2a1070bc3e642a3edd94316d13082cb2645` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.2@sha256:4047a0594193a70384a3c60c6145692743270245293a2821e88f0ef1efdd8e02` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.2@sha256:4047a0594193a70384a3c60c6145692743270245293a2821e88f0ef1efdd8e02` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.2@sha256:4333eb7cb428c8d4b22e249d587addefe98c65b7905f8fa43bb02f70dad10e59` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.2@sha256:8b848ac6afdba5108da8b31d93cc26fac8493a71ee3f1e8a47525f4f6b0aeb58` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.2.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

