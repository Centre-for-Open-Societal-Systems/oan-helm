# oan-sandbox: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.0-staging.2

<!-- source-commit: 5c8b1ce93eda4e4af44944b16f223754262073e6 version: 1.0.0-staging.2 -->
Published 2026-12-08. Archive SHA-256 `ea1e16e22faf50bc7113a3825484bb6de610c5f7f09a268c89b73327ed7a6714`.

- Change: Merge pull request #31 from pavanns/promote/develop-to-staging
- Source: [Centre-for-Open-Societal-Systems/sandbox-platform@5c8b1ce93eda](https://github.com/Centre-for-Open-Societal-Systems/sandbox-platform/commit/5c8b1ce93eda4e4af44944b16f223754262073e6)

| Values path | Image |
| --- | --- |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/sandbox-platform/oan-sandbox-api:1.0.0-staging.2` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/sandbox-platform/oan-sandbox-web:1.0.0-staging.2` |

Return to this version:

```sh
helm upgrade oan-sandbox https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-sandbox-1.0.0-staging.2.tgz -n sandbox --reset-values -f helm/environments/staging/oan-sandbox.yaml --wait --timeout 15m
```

