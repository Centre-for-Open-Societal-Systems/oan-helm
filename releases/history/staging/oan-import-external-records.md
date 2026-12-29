# oan-import-external-records: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-staging.2

<!-- source-commit: c209b1ceb29574084830f255c35067388c83fdfb version: 0.1.0-staging.2 -->
Published 2026-12-17. Archive SHA-256 `378ad104fc4d0c242f7ae710c2dcf960594c1da0e949dd7c6a8c6614554959db`.

- Change: Merge pull request #5 from pavanns/ci/publish-chart-channels
- Source: [Centre-for-Open-Societal-Systems/oan-import-external-records@c209b1ceb295](https://github.com/Centre-for-Open-Societal-Systems/oan-import-external-records/commit/c209b1ceb29574084830f255c35067388c83fdfb)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/import-external-records/odoo:0.1.0-staging.2@sha256:faf970aab9ade80804720f386bdf533c2eecd403a467e75271de9aa036d19c03` |

Return to this version:

```sh
helm upgrade oan-import-external-records https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-import-external-records-0.1.0-staging.2.tgz -n farmer-services --reset-values -f environments/staging/values/oan-import-external-records.yaml --wait --timeout 15m
```

