# oan-campaigns-service: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-staging.8

<!-- source-commit: df059b0d9aefe1886091ff7ff79c3f1ae1b788d4 version: 0.0.0-staging.8 -->
Published 2026-12-08. Archive SHA-256 `bc56afaa8d4d64911548889d3aecf1b275381f734c0dd8f85f4c0c5d2c490da2`.

- Change: Merge pull request #24 from arnavam/ci/use-oan-helm-main
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_service@df059b0d9aef](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_service/commit/df059b0d9aefe1886091ff7ff79c3f1ae1b788d4)
- Changes since 0.0.0-staging.7: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_service/compare/df059b0d9aefe1886091ff7ff79c3f1ae1b788d4...df059b0d9aefe1886091ff7ff79c3f1ae1b788d4

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-service:0.0.0-staging.8@sha256:a8c3623daf2fe3791c9e811863b07e7c00d72a925c9b6d151dad1a7830720c73` |

Return to this version:

```sh
helm upgrade campaigns https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-campaigns-service-0.0.0-staging.8.tgz -n campaigns --reset-values -f helm/environments/staging/oan-campaigns-service.yaml --wait --timeout 15m
```

## 0.0.0-staging.7

<!-- source-commit: df059b0d9aefe1886091ff7ff79c3f1ae1b788d4 version: 0.0.0-staging.7 -->
Published 2026-12-08. Archive SHA-256 `6651357800a5d57ea0c5802ddd9d0bf28dbc1d6fad839f27fb961a30109c3244`.

- Change: Merge pull request #24 from arnavam/ci/use-oan-helm-main
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_service@df059b0d9aef](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_service/commit/df059b0d9aefe1886091ff7ff79c3f1ae1b788d4)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-service:0.0.0-staging.7@sha256:a8c3623daf2fe3791c9e811863b07e7c00d72a925c9b6d151dad1a7830720c73` |

Return to this version:

```sh
helm upgrade campaigns https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-campaigns-service-0.0.0-staging.7.tgz -n campaigns --reset-values -f helm/environments/staging/oan-campaigns-service.yaml --wait --timeout 15m
```

