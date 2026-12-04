# oan-a2c-ui: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-staging.7

<!-- source-commit: 1519c172d2e0ffbf781c36e21a8a07412a2c6e9e version: 0.0.1-staging.7 -->
Published 2026-11-30. Archive SHA-256 `51ec60242bf93ceeefb2432d367dff098a4c903d32dbf423e408a94dc171b153`.

- Change: Merge pull request #130 from arnavam/feat/bank-application-consent-details
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_ui@1519c172d2e0](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_ui/commit/1519c172d2e0ffbf781c36e21a8a07412a2c6e9e)
- Changes since 0.0.1-staging.6: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_ui/compare/fd83edd090e980de40ceeaaeddf1e491d82ae761...1519c172d2e0ffbf781c36e21a8a07412a2c6e9e

| Values path | Image |
| --- | --- |
| `ui.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-ui/a2c-ui:0.0.1-staging.7@sha256:cd313576619916dc90ce84c346a9c91836cc989bae6bcfc01f6928267024d554` |

Return to this version:

```sh
helm upgrade a2c-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-ui-0.0.1-staging.7.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-ui.yaml --wait --timeout 15m
```

## 0.0.1-staging.6

<!-- source-commit: fd83edd090e980de40ceeaaeddf1e491d82ae761 version: 0.0.1-staging.6 -->
Published 2026-11-30. Archive SHA-256 `06aac5f2d23cd2a7825e6160b124a294acae32df7a5bbe016a444ef83764c3fe`.

- Change: Merge pull request #127 from arnavam/feat/dynamic-registry-view
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_ui@fd83edd090e9](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_ui/commit/fd83edd090e980de40ceeaaeddf1e491d82ae761)
- Changes since 0.0.1-staging.4: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_ui/compare/7f935642ed64896df6a95634c1758babd60f0275...fd83edd090e980de40ceeaaeddf1e491d82ae761

| Values path | Image |
| --- | --- |
| `ui.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-ui/a2c-ui:0.0.1-staging.6@sha256:d5671873efab94c739fc8bb8e262fdd6ad6aecb1644c2fa186961f1cb867e498` |

Return to this version:

```sh
helm upgrade a2c-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-ui-0.0.1-staging.6.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-ui.yaml --wait --timeout 15m
```

## 0.0.1-staging.4

<!-- source-commit: 7f935642ed64896df6a95634c1758babd60f0275 version: 0.0.1-staging.4 -->
Published 2026-11-25. Archive SHA-256 `81896110363f1a894c3738c5a1502db900487a3962c6c4de857c56e74341e072`.

- Change: Merge pull request #125 from arnavam/ci/use-app-chart
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_ui@7f935642ed64](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_ui/commit/7f935642ed64896df6a95634c1758babd60f0275)

| Values path | Image |
| --- | --- |
| `ui.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-ui/a2c-ui:0.0.1-staging.4@sha256:88d80ad0cc5209600ec203c17cdeef3863cc97d28b697c7a60121447291b2a41` |

Return to this version:

```sh
helm upgrade a2c-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-ui-0.0.1-staging.4.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-ui.yaml --wait --timeout 15m
```

