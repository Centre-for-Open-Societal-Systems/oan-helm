# oan-identitygovernance-ui: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-staging.6

<!-- source-commit: ddabff1ebf94e61b083c73f2caffbe5300876dd9 version: 0.0.0-staging.6 -->
Published 2026-12-03. Archive SHA-256 `e59b887222ff4cf29c2a1867e8a8b0c6d4fcda870c476bf773f6bbe0bf74c60e`.

- Change: Merge pull request #5 from arnavam/feat/enable-role-revoke-by-default
- Source: [Centre-for-Open-Societal-Systems/oan_identitygovernance_ui@ddabff1ebf94](https://github.com/Centre-for-Open-Societal-Systems/oan_identitygovernance_ui/commit/ddabff1ebf94e61b083c73f2caffbe5300876dd9)
- Changes since 0.0.0-staging.5: https://github.com/Centre-for-Open-Societal-Systems/oan_identitygovernance_ui/compare/ddabff1ebf94e61b083c73f2caffbe5300876dd9...ddabff1ebf94e61b083c73f2caffbe5300876dd9

| Values path | Image |
| --- | --- |
| `ui.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-identitygovernance-ui/identitygovernance-ui:0.0.0-staging.6@sha256:cc1ac18da784f92bda18ac99dd9c8a7bae9a5f1d6061a70b21eff2ab49b457b3` |

Return to this version:

```sh
helm upgrade identitygovernance-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-identitygovernance-ui-0.0.0-staging.6.tgz -n identitygovernance --reset-values -f helm/environments/staging/oan-identitygovernance-ui.yaml --wait --timeout 15m
```

## 0.0.0-staging.5

<!-- source-commit: ddabff1ebf94e61b083c73f2caffbe5300876dd9 version: 0.0.0-staging.5 -->
Published 2026-12-03. Archive SHA-256 `c9cfa77ff2200e5c450a152a82d3fac8256e38b82ad08d7f6b8e92dbdb005fb6`.

- Change: Merge pull request #5 from arnavam/feat/enable-role-revoke-by-default
- Source: [Centre-for-Open-Societal-Systems/oan_identitygovernance_ui@ddabff1ebf94](https://github.com/Centre-for-Open-Societal-Systems/oan_identitygovernance_ui/commit/ddabff1ebf94e61b083c73f2caffbe5300876dd9)

| Values path | Image |
| --- | --- |
| `ui.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-identitygovernance-ui/identitygovernance-ui:0.0.0-staging.5@sha256:cc1ac18da784f92bda18ac99dd9c8a7bae9a5f1d6061a70b21eff2ab49b457b3` |

Return to this version:

```sh
helm upgrade identitygovernance-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-identitygovernance-ui-0.0.0-staging.5.tgz -n identitygovernance --reset-values -f helm/environments/staging/oan-identitygovernance-ui.yaml --wait --timeout 15m
```

