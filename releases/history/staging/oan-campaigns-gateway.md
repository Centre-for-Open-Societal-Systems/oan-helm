# oan-campaigns-gateway: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-staging.7

<!-- source-commit: 2dfa3a3d4c52854469aa56bb4cfcf68deed12455 version: 0.0.0-staging.7 -->
Published 2026-12-08. Archive SHA-256 `c7c1734d5158b590856cd45911b260b554ec39e1c7e640cfb7ca1aaa20c3d176`.

- Change: Merge pull request #25 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_service@2dfa3a3d4c52](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_service/commit/2dfa3a3d4c52854469aa56bb4cfcf68deed12455)

Return to this version:

```sh
helm upgrade campaigns-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-campaigns-gateway-0.0.0-staging.7.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-gateway.yaml --wait --timeout 15m
```

