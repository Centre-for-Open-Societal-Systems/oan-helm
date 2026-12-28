# oan-campaigns-ui: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-develop.14

<!-- source-commit: 7e31847edccb1c11514fbd95167ebc762bb75298 version: 0.0.0-develop.14 -->
Published 2026-12-28. Archive SHA-256 `cb5ea51ec4b9d2947bd54ac36d136bb62a9299562154e995c23da14b97f98acd`.

- Change: ci(uat): publish main as a release candidate and point UAT at it (#16)
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@7e31847edccb](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/7e31847edccb1c11514fbd95167ebc762bb75298)
- Changes since 0.0.0-develop.13: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/1163665c546e2a64992e37cc53dda2e42f07eac9...7e31847edccb1c11514fbd95167ebc762bb75298

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.14` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.14.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.13

<!-- source-commit: 1163665c546e2a64992e37cc53dda2e42f07eac9 version: 0.0.0-develop.13 -->
Published 2026-12-23. Archive SHA-256 `665604cde2a2c215e01aa4688c6884cebc80c7f64dd3fb161d76954b88e5b810`.

- Change: fix(forbidden): show the language switch on the no-access page (#14)
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@1163665c546e](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/1163665c546e2a64992e37cc53dda2e42f07eac9)
- Changes since 0.0.0-develop.12: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/1e72470c6ebc5d20aaf8fc4b8c29bddce30f4a86...1163665c546e2a64992e37cc53dda2e42f07eac9

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.13@sha256:305017b8c07950858997df832ace476ff8503e88a4398e5298b187ac53a8d636` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.13.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.12

<!-- source-commit: 1e72470c6ebc5d20aaf8fc4b8c29bddce30f4a86 version: 0.0.0-develop.12 -->
Published 2026-12-11. Archive SHA-256 `8e899501400fd24be5b801b1c0193808dd4b9efb9fa6e4f3d34e9e9b4c7a4a77`.

- Change: fix(auth): show the no-access page instead of looping back to login (#13)
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@1e72470c6ebc](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/1e72470c6ebc5d20aaf8fc4b8c29bddce30f4a86)
- Changes since 0.0.0-develop.11: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/c6a121655ed3c2f68ace94bf58d8e8c81738711e...1e72470c6ebc5d20aaf8fc4b8c29bddce30f4a86

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.12@sha256:5aa235cabb4268a487940f139b3d0299a142a97f8067a35437d3464ecc7a6e03` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.12.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.11

<!-- source-commit: c6a121655ed3c2f68ace94bf58d8e8c81738711e version: 0.0.0-develop.11 -->
Published 2026-12-04. Archive SHA-256 `c3fddcb125e16848296ad9a8ab330d03bff2d9469df21b253adc41de4c0b1ce4`.

- Change: Merge pull request #9 from arnavam/fix/staging-single-replica
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@c6a121655ed3](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/c6a121655ed3c2f68ace94bf58d8e8c81738711e)
- Changes since 0.0.0-develop.10: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/f104889bcf828f1920d6127919f8d440ac24a0c4...c6a121655ed3c2f68ace94bf58d8e8c81738711e

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.11@sha256:40e9507d6c2af3357a8b474208dd22047f762350befc221f1cc71e223dbd1759` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.11.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.10

<!-- source-commit: f104889bcf828f1920d6127919f8d440ac24a0c4 version: 0.0.0-develop.10 -->
Published 2026-12-03. Archive SHA-256 `271af71df15a87043c066d009e5b67ccbb9b44d4a72a5691047c42d08a29db63`.

- Change: Merge pull request #7 from arnavam/feat/auth-via-backend
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@f104889bcf82](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/f104889bcf828f1920d6127919f8d440ac24a0c4)
- Changes since 0.0.0-develop.9: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/f104889bcf828f1920d6127919f8d440ac24a0c4...f104889bcf828f1920d6127919f8d440ac24a0c4

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.10@sha256:32ccaf9c5d523cd0e7c65ef99ea6b0aa1ec8b73cdfcab0a22d0085ba1be46160` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.10.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.9

<!-- source-commit: f104889bcf828f1920d6127919f8d440ac24a0c4 version: 0.0.0-develop.9 -->
Published 2026-12-03. Archive SHA-256 `73e54f177032aaaca7a36ac48b7296c97f319b11af35c619ed46e76c4c40f9ea`.

- Change: Merge pull request #7 from arnavam/feat/auth-via-backend
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@f104889bcf82](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/f104889bcf828f1920d6127919f8d440ac24a0c4)
- Changes since 0.0.0-develop.8: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/f104889bcf828f1920d6127919f8d440ac24a0c4...f104889bcf828f1920d6127919f8d440ac24a0c4

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.9@sha256:78d112411361591c60590e9f7c9149418b58ac7d6cb46d4c08817d8e93723e46` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.9.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.8

<!-- source-commit: f104889bcf828f1920d6127919f8d440ac24a0c4 version: 0.0.0-develop.8 -->
Published 2026-12-03. Archive SHA-256 `05fd5b669d0130a6df33def5453c4e81eff40e2fdc46a58f077bf55bf8d8cccf`.

- Change: Merge pull request #7 from arnavam/feat/auth-via-backend
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@f104889bcf82](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/f104889bcf828f1920d6127919f8d440ac24a0c4)
- Changes since 0.0.0-develop.7: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/4558c64a32212affcd6082818947109539347544...f104889bcf828f1920d6127919f8d440ac24a0c4

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.8@sha256:357293c3b96e6cabec4b83a4a73225cda9c664f4611eb871be8af5bae5cb3456` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.8.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.7

<!-- source-commit: 4558c64a32212affcd6082818947109539347544 version: 0.0.0-develop.7 -->
Published 2026-12-02. Archive SHA-256 `2af9b2b0bbf5166fb92961e6fbd6ebedf4f0320c941a71762e658e43d474d25c`.

- Change: Merge pull request #6 from arnavam/feat/auth-via-backend
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@4558c64a3221](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/4558c64a32212affcd6082818947109539347544)
- Changes since 0.0.0-develop.6: https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/compare/dfd81712c788f179864b2f7464d06d5db55bdbb7...4558c64a32212affcd6082818947109539347544

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.7@sha256:e48cbcb7db0c84e7e2003d9a637db653710dc15a767e9dfa2acb1a66ef43c735` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.7.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

## 0.0.0-develop.6

<!-- source-commit: dfd81712c788f179864b2f7464d06d5db55bdbb7 version: 0.0.0-develop.6 -->
Published 2026-12-02. Archive SHA-256 `38b10cc1679f243ccc3bcb06e13a41d0fcca186d60df14584ede34228a4d5a6f`.

- Change: Merge pull request #5 from arnavam/fix/verify-quote-escape
- Source: [Centre-for-Open-Societal-Systems/oan_campaign_manager_ui@dfd81712c788](https://github.com/Centre-for-Open-Societal-Systems/oan_campaign_manager_ui/commit/dfd81712c788f179864b2f7464d06d5db55bdbb7)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-campaigns/campaigns-ui:0.0.0-develop.6@sha256:4d5ce31786c8d88c1849e3191f1ec1e514466d64a39b68e3ab96a042281ac7bb` |

Return to this version:

```sh
helm upgrade campaigns-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-campaigns-ui-0.0.0-develop.6.tgz -n campaigns --reset-values -f helm/environments/dev/oan-campaigns-ui.yaml --wait --timeout 15m
```

