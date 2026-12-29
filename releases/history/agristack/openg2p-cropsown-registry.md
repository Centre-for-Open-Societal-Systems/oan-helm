# openg2p-cropsown-registry: agristack history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.26-agristack.2

<!-- source-commit: abad072593ba9016f25b2355b872c108d806f5c8 version: 1.0.26-agristack.2 -->
Published 2026-12-29. Archive SHA-256 `e71589bbaedd714d978e40df9f1b5e0d57358da476971f2657e8d328fe145425`.

- Change: Add the missing common words to the language file (#595)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@abad072593ba](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/abad072593ba9016f25b2355b872c108d806f5c8)
- Changes since 1.0.26-agristack.1: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f17394e76fc918ab0a7512e9a50f0cccd4bc9863...abad072593ba9016f25b2355b872c108d806f5c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.2@sha256:806bf4692638427fd097066764b815288c155bfb8b60bdbf284767e9286cc1ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.2@sha256:4f2c9c9c62e9071ae76d1b9dd5617c1b6ff1ada6444cdadb9ab17adb9f6337cf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.2@sha256:9efbc7c2b46577a919f949bb9aa7f7ae9454bc04a3b1251647e23414873db405` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.2@sha256:9efbc7c2b46577a919f949bb9aa7f7ae9454bc04a3b1251647e23414873db405` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.2@sha256:294450650f9ac028c9de79491061e4f35d103598225024da7310abc8af5ee94e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.2@sha256:6ed8b2d14f4badf1d32682c9b464a4fbbf4b869a7b745b4d3b512bd1d309529d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.2@sha256:be1c895efdcbfead52802b82e148f8c717cbcef683b5ca7420d93d1f9983cfda` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.2.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.26-agristack.1

<!-- source-commit: f17394e76fc918ab0a7512e9a50f0cccd4bc9863 version: 1.0.26-agristack.1 -->
Published 2026-12-29. Archive SHA-256 `bef7493fb1088eb737400c46ac1d716bbb75a3a22257a23e4140f00c8d6af061`.

- Change: Keep the independent land fields when only Clustered is removed (#592)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f17394e76fc9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f17394e76fc918ab0a7512e9a50f0cccd4bc9863)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.1@sha256:d1272679e920290dcc1be573f6bcbcb1b266765bae4ff8039d04e452aaf58c1f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.1@sha256:acb4b4dd4bbc2598f21abf8e075badae58f1a986a9b4aad9c7382f224f6663f1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.1@sha256:88c435ac085fd7f3ff6de81238ccd166850368278a503cb28faa0fb0acb1572c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.1@sha256:88c435ac085fd7f3ff6de81238ccd166850368278a503cb28faa0fb0acb1572c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.1@sha256:f7143e0c9bb9c940fd640b9564cce2b20d41160a49e9698a0798b9ad6de42851` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.1@sha256:4800a917da16981eabf2cf0b06d6728e679a5e2021678a789938fb8cbad4f94f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.1@sha256:8c4262cbc7e690fcfa64de39f580f39ff896b9a4cb4f6db8605d051dc714fd8c` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.1.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

