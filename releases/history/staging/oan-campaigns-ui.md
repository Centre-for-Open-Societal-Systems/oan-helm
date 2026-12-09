# oan-campaigns-ui: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-staging.3

<!-- source-commit: c6a121655ed3c2f68ace94bf58d8e8c81738711e version: 0.0.0-staging.3 -->
Published 2026-12-09. Archive SHA-256 `765b5d3df10f0aaaabfe64c68135beac778007ff397782c586d8e32dc1bf9caa`.

- Change: Merge pull request #9 from arnavam/fix/staging-single-replica
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@c6a121655ed3](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/c6a121655ed3c2f68ace94bf58d8e8c81738711e)
- Changes since 0.0.0-staging.2: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/f104889bcf828f1920d6127919f8d440ac24a0c4...c6a121655ed3c2f68ace94bf58d8e8c81738711e

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-staging.3@sha256:40e9507d6c2af3357a8b474208dd22047f762350befc221f1cc71e223dbd1759` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-campaigns-ui-0.0.0-staging.3.tgz -n campaigns --reset-values -f helm/environments/staging/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-staging.2

<!-- source-commit: f104889bcf828f1920d6127919f8d440ac24a0c4 version: 0.0.0-staging.2 -->
Published 2026-12-04. Archive SHA-256 `bd293620b21a78f263d1a68cfb53e3ae20a1ead8e719f546d5b59e1a19b2b698`.

- Change: Merge pull request #7 from arnavam/feat/auth-via-backend
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@f104889bcf82](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/f104889bcf828f1920d6127919f8d440ac24a0c4)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-staging.2@sha256:32ccaf9c5d523cd0e7c65ef99ea6b0aa1ec8b73cdfcab0a22d0085ba1be46160` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-campaigns-ui-0.0.0-staging.2.tgz -n campaigns --reset-values -f helm/environments/staging/oan-campaigns-ui.yaml --wait --timeout 15m
```

