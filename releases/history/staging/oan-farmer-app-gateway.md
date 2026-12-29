# oan-farmer-app-gateway: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-rc.1

<!-- source-commit: c44b5c1b0fa36199a43b58cb944a0ef7eadb316e version: 0.0.1-rc.1 -->
Published 2026-12-29. Archive SHA-256 `8a461c2f8c08b3b095f6ab66512ff9f26116475685523ea65fc49a57160b6d66`.

- Change: Merge pull request #32 from Centre-for-Open-Societal-Systems/staging
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@c44b5c1b0fa3](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/c44b5c1b0fa36199a43b58cb944a0ef7eadb316e)

Return to this version:

```sh
helm upgrade farmer-app-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-gateway-0.0.1-rc.1.tgz -n farmer-app --reset-values -f helm/environments/uat/oan-farmer-app-gateway.yaml --wait --timeout 15m
```

