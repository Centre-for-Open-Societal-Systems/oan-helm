# oan-dashboards: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-develop.80

<!-- source-commit: 292fcab164bb83359fdbee63d133de9b55f1e5a3 version: 0.0.0-develop.80 -->
Published 2026-12-23. Archive SHA-256 `2aafcfb94cb586c5e864d2205e5335520820646cd94c731da5e9f7db332a3a05`.

- Change: Let every dashboard share one service account (#30)
- Source: [Centre-for-Open-Societal-Systems/oan_dashboards@292fcab164bb](https://github.com/Centre-for-Open-Societal-Systems/oan_dashboards/commit/292fcab164bb83359fdbee63d133de9b55f1e5a3)
- Changes since 0.0.0-develop.79: https://github.com/Centre-for-Open-Societal-Systems/oan_dashboards/compare/a1782e0f19fe23109cca6e5559b2a1e0aec8ace1...292fcab164bb83359fdbee63d133de9b55f1e5a3

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan_dashboards/oan-dashboards:0.0.0-develop.17@sha256:ff69c6f4b227644432fd360cd8f3ea37728ea224639d5a6614bf5f04c5a1f335` |

Return to this version:

```sh
helm upgrade oan-dashboards https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-dashboards-0.0.0-develop.80.tgz -n commons --reset-values -f helm/oan-dashboards/values-dev.yaml --wait --timeout 15m
```

## 0.0.0-develop.79

<!-- source-commit: a1782e0f19fe23109cca6e5559b2a1e0aec8ace1 version: 0.0.0-develop.79 -->
Published 2026-12-23. Archive SHA-256 `13db9b28f2ec49402cb6de208e80eb88677c4411b26bc1decb29379262564730`.

- Change: Let one DASHBOARD_VIEWER_ROLES value open every service read with a service account (#29)
- Source: [Centre-for-Open-Societal-Systems/oan_dashboards@a1782e0f19fe](https://github.com/Centre-for-Open-Societal-Systems/oan_dashboards/commit/a1782e0f19fe23109cca6e5559b2a1e0aec8ace1)
- Changes since 0.0.0-develop.78: https://github.com/Centre-for-Open-Societal-Systems/oan_dashboards/compare/d6583a91df081df2473ee05b6ad0e16ff8c6f4da...a1782e0f19fe23109cca6e5559b2a1e0aec8ace1

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan_dashboards/oan-dashboards:0.0.0-develop.16@sha256:a1060baa0be3fff193bef743d9bffefd598a236d0753000d071f71b9eacb7051` |

Return to this version:

```sh
helm upgrade oan-dashboards https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-dashboards-0.0.0-develop.79.tgz -n commons --reset-values -f helm/oan-dashboards/values-dev.yaml --wait --timeout 15m
```

## 0.0.0-develop.78

<!-- source-commit: d6583a91df081df2473ee05b6ad0e16ff8c6f4da version: 0.0.0-develop.78 -->
Published 2026-12-22. Archive SHA-256 `7a90f033f215040c8c5413be66e2f446ddb83bb14f958229bb6c8998b6b01a63`.

- Change: Check unauthenticated charts response (#28)
- Source: [Centre-for-Open-Societal-Systems/oan_dashboards@d6583a91df08](https://github.com/Centre-for-Open-Societal-Systems/oan_dashboards/commit/d6583a91df081df2473ee05b6ad0e16ff8c6f4da)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan_dashboards/oan-dashboards:0.0.0-develop.15@sha256:f26840a6fa478dd0e2d1159c459a968af73963724d1f35655cdfd4b6f6e1d1ad` |

Return to this version:

```sh
helm upgrade oan-dashboards https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-dashboards-0.0.0-develop.78.tgz -n commons --reset-values -f helm/oan-dashboards/values-dev.yaml --wait --timeout 15m
```

