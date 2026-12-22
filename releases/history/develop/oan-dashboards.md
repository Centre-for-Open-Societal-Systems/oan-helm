# oan-dashboards: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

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

