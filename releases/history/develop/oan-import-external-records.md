# oan-import-external-records: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-develop.2

<!-- source-commit: c209b1ceb29574084830f255c35067388c83fdfb version: 0.1.0-develop.2 -->
Published 2026-12-17. Archive SHA-256 `f0911269ad4e1ebf7f2bdac6125ef1abbf3a1c13a8f87ac61948d1bbab4f666e`.

- Change: Merge pull request #5 from pavanns/ci/publish-chart-channels
- Source: [Centre-for-Open-Societal-Systems/oan-import-external-records@c209b1ceb295](https://github.com/Centre-for-Open-Societal-Systems/oan-import-external-records/commit/c209b1ceb29574084830f255c35067388c83fdfb)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/import-external-records/odoo:0.1.0-develop.2@sha256:faf970aab9ade80804720f386bdf533c2eecd403a467e75271de9aa036d19c03` |

Return to this version:

```sh
helm upgrade oan-import-external-records https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-import-external-records-0.1.0-develop.2.tgz -n farmer-services --reset-values -f environments/dev/values/oan-import-external-records.yaml --wait --timeout 15m
```

