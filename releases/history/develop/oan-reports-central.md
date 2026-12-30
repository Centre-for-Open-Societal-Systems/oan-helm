# oan-reports-central: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.0-develop.26

<!-- source-commit: f9937ba4f159e4076a6384a28c04de1c66bfe36d version: 0.0.0-develop.26 -->
Published 2026-12-30. Archive SHA-256 `d532f5a51f2b21e24407a68099a20a163fe796100a8be4f2b68d1ed8af5222d5`.

- Change: feat(dev): send the service account token to DA services (#15)
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@f9937ba4f159](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/f9937ba4f159e4076a6384a28c04de1c66bfe36d)
- Changes since 0.0.0-develop.25: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/135edcfc2fe21e41ffc0b2d6df6e7573941e6f06...f9937ba4f159e4076a6384a28c04de1c66bfe36d

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.3@sha256:18e8d648d826995bdad6669a0088ed23e963c97bc4e454ae315c48f1eb1487d4` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.3@sha256:d3b6eeddbeb3e2627e244221abd1d5c07427345892d11fcd7db46666f2c7af24` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.26.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.25

<!-- source-commit: 135edcfc2fe21e41ffc0b2d6df6e7573941e6f06 version: 0.0.0-develop.25 -->
Published 2026-12-30. Archive SHA-256 `adbdfc3e63d913638abee3174879f333c4b39d9f5c4756aa9d07c4503cee99e6`.

- Change: feat(dev): read the DA visit charts through the DA gateway (#14)
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@135edcfc2fe2](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/135edcfc2fe21e41ffc0b2d6df6e7573941e6f06)
- Changes since 0.0.0-develop.24: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/347806fd37816855a626471aeb1fe7f85eccbc75...135edcfc2fe21e41ffc0b2d6df6e7573941e6f06

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.2@sha256:97f541053bd12783b8892c97f7fca77fcbfacca1b75c7b32d6fc1ad2c151e710` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.2@sha256:a206f930f3f13c80ad813dd510ad727c43fc8117e904830a8e0532a1294beead` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.25.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.24

<!-- source-commit: 347806fd37816855a626471aeb1fe7f85eccbc75 version: 0.0.0-develop.24 -->
Published 2026-12-26. Archive SHA-256 `bb2d1fc4ed93ef35f837487531d20c8aa87ca57076f563c7bbf7da93196b489d`.

- Change: Merge pull request #12 from arnavam/feat/staging-qa-delivery
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@347806fd3781](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/347806fd37816855a626471aeb1fe7f85eccbc75)
- Changes since 0.0.0-develop.21: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/ffb42bab5f35e4cded0c8720d0fb2dad8d4c589c...347806fd37816855a626471aeb1fe7f85eccbc75

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.1@sha256:0ec4d0e26dddac07218324bf7ce73dea46410d2ac651c70a5760f7c3ba9b3a55` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.1@sha256:fd44b4161e1e60cc004e767181724c84b00730fc0ff7213183bf327092580264` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.24.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.21

<!-- source-commit: ffb42bab5f35e4cded0c8720d0fb2dad8d4c589c version: 0.0.0-develop.21 -->
Published 2026-12-26. Archive SHA-256 `5e0c22743c215f74cc35eb958ceaff3c5ef39fb27003fd9e27d24dfe0dc2db0b`.

- Change: Merge pull request #11 from arnavam/feat/a2c-disbursed-label
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@ffb42bab5f35](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/ffb42bab5f35e4cded0c8720d0fb2dad8d4c589c)
- Changes since 0.0.0-develop.19: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/402a009620be676f345b5ff55f4ab4e12ca36514...ffb42bab5f35e4cded0c8720d0fb2dad8d4c589c

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.5@sha256:427cf425340226bab3dbb8694fc3b9621035cc0349e5bdc64716098567689a7d` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.5@sha256:6de8a374a6c9c577c67a2b6efb9694d5ee65dcdd46d360d7a337b227860857aa` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.21.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.19

<!-- source-commit: 402a009620be676f345b5ff55f4ab4e12ca36514 version: 0.0.0-develop.19 -->
Published 2026-12-26. Archive SHA-256 `1c50e52826576dcbeab1eddf7816a391c7d7d3381dc3423445e353f0983ac025`.

- Change: Merge pull request #10 from arnavam/fix/a2c-provider-bank-name
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@402a009620be](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/402a009620be676f345b5ff55f4ab4e12ca36514)
- Changes since 0.0.0-develop.17: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/6d42b5d9b7b83d776c4ca20a013d3322ef677c9e...402a009620be676f345b5ff55f4ab4e12ca36514

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.4@sha256:fc0377d305fa26ace3b3e1ab1df9aa5f3648a09540218d3a86d3497534e0c3f0` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.4@sha256:e29eea41f03f5f478acb40316abe53961770e88af0ea69ce3ee8dd52abc163e2` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.19.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.17

<!-- source-commit: 6d42b5d9b7b83d776c4ca20a013d3322ef677c9e version: 0.0.0-develop.17 -->
Published 2026-12-26. Archive SHA-256 `5a7986e42a094664c43564491310fc7edec1e0291b2735cd71ad699685274fd8`.

- Change: Merge pull request #9 from arnavam/feat/single-viewer-role
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@6d42b5d9b7b8](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/6d42b5d9b7b83d776c4ca20a013d3322ef677c9e)
- Changes since 0.0.0-develop.15: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/9ca464f6ea867bdf7c193bed4888e379f355e146...6d42b5d9b7b83d776c4ca20a013d3322ef677c9e

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.3@sha256:2b1b01047746209a02fd053a6e2ad17b60d96daf43dde35add9cc267afde9708` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.3@sha256:36d668b1fad62f5ee5f92e318f36c4e53790a3bad2644628f0bf8db9cd080fba` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.17.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.15

<!-- source-commit: 9ca464f6ea867bdf7c193bed4888e379f355e146 version: 0.0.0-develop.15 -->
Published 2026-12-25. Archive SHA-256 `8484be72982beaaba49fa9fb558e58e7fa390dee834a112b0e8e960e42d0e0dc`.

- Change: Merge pull request #8 from arnavam/feat/staff-iam-sign-in
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@9ca464f6ea86](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/9ca464f6ea867bdf7c193bed4888e379f355e146)
- Changes since 0.0.0-develop.7: https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/compare/1f9322c0334c402f4c080f77f8b1386ba3b881f7...9ca464f6ea867bdf7c193bed4888e379f355e146

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.2@sha256:48c876501ca355f8a6fb4345e401f60f267c991db2b2757320ab1761b421c5e5` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.2@sha256:ad22a15871c3206f2d9128951d6c2302d12e183afa06737d05821797697a7f91` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.15.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

## 0.0.0-develop.7

<!-- source-commit: 1f9322c0334c402f4c080f77f8b1386ba3b881f7 version: 0.0.0-develop.7 -->
Published 2026-11-15. Archive SHA-256 `be69a757a16cacee7b22a41d0eef890478982a04eabf65a8be4d3b178d3092ab`.

- Change: Merge pull request #2 from simretyibeltal-commits/developer
- Source: [Centre-for-Open-Societal-Systems/OAN_Reports_Central@1f9322c0334c](https://github.com/Centre-for-Open-Societal-Systems/OAN_Reports_Central/commit/1f9322c0334c402f4c080f77f8b1386ba3b881f7)

| Values path | Image |
| --- | --- |
| `ecr.image` | `alpine/k8s:1.31.4` |
| `api.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-api:0.0.0.develop.1@sha256:914f78156ef357efa0e708764d5105ba52077d1096d32a5eb51319a9b0e5f58f` |
| `web.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan_reports_central/oan-report-central-ui:0.0.0.develop.1@sha256:41d60b7eface8a4a0c4bd6cae500af52600519a962310bd5688a770b39c86124` |
| `postgresql.image` | `postgres:16-alpine` |

Return to this version:

```sh
helm upgrade oan-reports-central https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-reports-central-0.0.0-develop.7.tgz -n reports --reset-values -f helm/oan-reports-central/values-dev-registries.yaml --wait --timeout 15m
```

