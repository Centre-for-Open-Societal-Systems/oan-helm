# oan-da-services-gateway: main history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.11-rc.1

<!-- source-commit: 219a8681d3cfccaec7d813b4cf362bccf9f07145 version: 0.0.11-rc.1 -->
Published 2026-12-31. Archive SHA-256 `6e60ef7d162c468666d28359aab7e286d4ca0c8bcb595034a70ddee7324fc660`.

- Change: Merge pull request #257 from Centre-for-Open-Societal-Systems/staging
- Source: [Centre-for-Open-Societal-Systems/oan_da_app_services@219a8681d3cf](https://github.com/Centre-for-Open-Societal-Systems/oan_da_app_services/commit/219a8681d3cfccaec7d813b4cf362bccf9f07145)

Return to this version:

```sh
helm upgrade da-services-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/main/oan-da-services-gateway-0.0.11-rc.1.tgz -n da-app --reset-values -f helm/environments/uat/oan-da-services-gateway.yaml --wait --timeout 15m
```

