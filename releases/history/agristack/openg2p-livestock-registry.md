# openg2p-livestock-registry: agristack history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.5-agristack.1

<!-- source-commit: bfe5c6193276cfefb1e473ffb8b0b3b493b64ff7 version: 1.0.5-agristack.1 -->
Published 2026-12-29. Archive SHA-256 `fe0e43aaad158605a516d2141615117881d6e448a25684a744645f91cff55a28`.

- Change: Test that a refused livestock table leaves nothing saved (#392)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@bfe5c6193276](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/bfe5c6193276cfefb1e473ffb8b0b3b493b64ff7)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.1@sha256:79749b3f310b6c7ea33b2e95a3eedb239d0551d9b37956c3df08fd49c7830cc2` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.1@sha256:c6da50b0338059e080c77da4a3f3f343a4033fcb372221c70359dbacfe9883b9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.1@sha256:5b139ea077e9d6e32473054d77701e0801abe3de691d9f67a8c9ec0d6cd329ae` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.1@sha256:4db6d7aedf0588ce697bd336c1797f4cadc444f2b6584439d149edb3e9335cfd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.1@sha256:4db6d7aedf0588ce697bd336c1797f4cadc444f2b6584439d149edb3e9335cfd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.1@sha256:02d33c3944002d8ae6c1ab88fd192e134814cc7843b20ab627f566f022693156` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.1@sha256:52888790236cc72eabe3d7cc4a259eefd62f6ea98afd515955667ac0c74da92a` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.1.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

