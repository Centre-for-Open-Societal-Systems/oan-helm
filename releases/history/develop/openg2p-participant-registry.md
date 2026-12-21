# openg2p-participant-registry: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-develop.5

<!-- source-commit: cb2dd02e35d2e3be8871cf8d4cfb87865ad97855 version: 0.1.0-develop.5 -->
Published 2026-12-21. Archive SHA-256 `985812957fec87ea343c12b649dbd9bcdb3cc6724ac3a922912aece24a0cb178`.

- Change: Merge pull request #2 from nirmalnr/first-install-history
- Source: [Centre-for-Open-Societal-Systems/participant-registry@cb2dd02e35d2](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/cb2dd02e35d2e3be8871cf8d4cfb87865ad97855)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.5@sha256:10b1a66f5be9b895b80319284a2b7e5b8437ca534524d53fb5957cdeada4dffe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.5@sha256:27f9e4155b5f3d7578fb3cd63676cad045d4e7a470b892736ddd9de9ed4dfaaf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.5@sha256:9760a5719e7d1b28be2aec417a01f4e4862796c26099320b1ee331b2d243e729` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.5@sha256:9760a5719e7d1b28be2aec417a01f4e4862796c26099320b1ee331b2d243e729` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.5@sha256:14a467fe9ec21beb05445ec7f2d4e691f694d90bb4ab8fb99a4bac15d10f90f2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.5@sha256:74d200691df12c709e9356d5c7ab322bc459da09d08daaaefa9ed8be80a14b76` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.5@sha256:2c4f7254a4475224d4958c3f9c6946fbe00461251a7d47279aa651a63fb52fca` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.5.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

