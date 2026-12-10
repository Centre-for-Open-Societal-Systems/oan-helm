# oan-leads-gateway: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-staging.8

<!-- source-commit: 165a33cd2b6a334be8360f657a975609b24f9602 version: 0.1.0-staging.8 -->
Published 2026-12-10. Archive SHA-256 `6b51246e7d846f82c37401344a6cbd5ed7396a5dde81b198339d7136208a6dab`.

- Change: Merge pull request #46 from pavanns/promote/develop-to-staging
- Source: [Centre-for-Open-Societal-Systems/leads-api@165a33cd2b6a](https://github.com/Centre-for-Open-Societal-Systems/leads-api/commit/165a33cd2b6a334be8360f657a975609b24f9602)

Return to this version:

```sh
helm upgrade leads-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-leads-gateway-0.1.0-staging.8.tgz -n leads --reset-values -f helm/environments/staging/oan-leads-gateway.yaml --wait --timeout 15m
```

