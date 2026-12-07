# oan-campaigns-service: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-develop.22

<!-- source-commit: 5b7fa7f9157eb64c0117dd74d809e281e1b12da4 version: 0.0.0-develop.22 -->
Published 2026-12-07. Archive SHA-256 `b75f8bf4ca4eaa08985b6c49e287d76546b5bccb56ce3f92d8819169d316fe25`.

- Change: Merge pull request #20 from arnavam/ci/publish-charts-to-oan-helm
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_service@5b7fa7f9157e](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_service/commit/5b7fa7f9157eb64c0117dd74d809e281e1b12da4)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-service:0.0.0-develop.22@sha256:78010e8aa2f02a3001b5690ed352513446c031140e3dd95008d77c944aeb03cc` |

Return to this version:

```sh
helm upgrade campaigns https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-service-0.0.0-develop.22.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-service.yaml --wait --timeout 15m
```

