# oan-campaigns-gateway: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-develop.22

<!-- source-commit: 5b7fa7f9157eb64c0117dd74d809e281e1b12da4 version: 0.0.0-develop.22 -->
Published 2026-12-07. Archive SHA-256 `11dd29c901023cfa77620d1e567f742edd875602a4bd4200fbade82425d6ec15`.

- Change: Merge pull request #20 from arnavam/ci/publish-charts-to-oan-helm
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_service@5b7fa7f9157e](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_service/commit/5b7fa7f9157eb64c0117dd74d809e281e1b12da4)

Return to this version:

```sh
helm upgrade campaigns-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-gateway-0.0.0-develop.22.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-gateway.yaml --wait --timeout 15m
```

