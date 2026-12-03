# oan-sandbox: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.0-develop.61

<!-- source-commit: bb8b4bdb5328f1ec1f4c486325ee7bc98488a6c3 version: 1.0.0-develop.61 -->
Published 2026-12-03. Archive SHA-256 `454ff8b57c98a0475c07afdc10d5228e38c949909c8320d6de64318f7559eb23`.

- Change: Merge pull request #30 from pavanns/feat/publish-chart-oan-helm
- Source: [Centre-for-Open-Societal-Systems/sandbox-platform@bb8b4bdb5328](https://github.com/Centre-for-Open-Societal-Systems/sandbox-platform/commit/bb8b4bdb5328f1ec1f4c486325ee7bc98488a6c3)

| Values path | Image |
| --- | --- |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/sandbox-platform/oan-sandbox-api:1.0.0-develop.61` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/sandbox-platform/oan-sandbox-web:1.0.0-develop.61` |

Return to this version:

```sh
helm upgrade oan-sandbox-1-1794475648 https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-sandbox-1.0.0-develop.61.tgz -n sandbox --reset-values -f helm/environments/dev/oan-sandbox.yaml --wait --timeout 15m
```

