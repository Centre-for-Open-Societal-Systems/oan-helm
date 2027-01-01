# oan-farmer-app-service: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-develop.25

<!-- source-commit: f23114f2ed8fcd4fec9d9436592b3862a25731d2 version: 0.0.1-develop.25 -->
Published 2027-01-01. Archive SHA-256 `6ba5e331484ed4a5ca8e82a0678c9819b0e69a4163e0e8efbf3e909201ad4457`.

- Change: Merge pull request #38 from pavanns/ci/deploy-uat-from-main
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@f23114f2ed8f](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/f23114f2ed8fcd4fec9d9436592b3862a25731d2)
- Changes since 0.0.1-develop.24: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/786eff1cde0cbf77d28ab17266b5adf610a1f3c3...f23114f2ed8fcd4fec9d9436592b3862a25731d2

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.25` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.25.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.24

<!-- source-commit: 786eff1cde0cbf77d28ab17266b5adf610a1f3c3 version: 0.0.1-develop.24 -->
Published 2026-12-30. Archive SHA-256 `51ea070fb9a163ad6c77e0aff53958a4ca268623f37b2893ecbc71eb7c504982`.

- Change: Merge pull request #35 from pavanns/fix/frappe-clear-cache-pull-secret
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@786eff1cde0c](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/786eff1cde0cbf77d28ab17266b5adf610a1f3c3)
- Changes since 0.0.1-develop.23: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1...786eff1cde0cbf77d28ab17266b5adf610a1f3c3

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.24` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.24.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.23

<!-- source-commit: bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1 version: 0.0.1-develop.23 -->
Published 2026-12-29. Archive SHA-256 `6542ac7615420bd7f20fc76727ac3fb7f7e024d2009a88b4225a10e1748a7914`.

- Change: Merge pull request #33 from arnavam/fix/frappe-linter-findings
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@bfab2a11031d](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1)
- Changes since 0.0.1-develop.22: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/83a27fd3152812f380571f517a04c7c32ea0b5e4...bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.23` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.23.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.22

<!-- source-commit: 83a27fd3152812f380571f517a04c7c32ea0b5e4 version: 0.0.1-develop.22 -->
Published 2026-12-28. Archive SHA-256 `c27ecac252f89463a9397060328a0df14fe2d5ed8283405e0057267de42adbe2`.

- Change: Merge pull request #25 from arnavam/feat/consent-request-deny
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@83a27fd31528](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/83a27fd3152812f380571f517a04c7c32ea0b5e4)
- Changes since 0.0.1-develop.21: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/4a32342d9963c2a329b9b0c5876b5c4c8800e753...83a27fd3152812f380571f517a04c7c32ea0b5e4

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.22` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.22.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.21

<!-- source-commit: 4a32342d9963c2a329b9b0c5876b5c4c8800e753 version: 0.0.1-develop.21 -->
Published 2026-12-28. Archive SHA-256 `cd320acb479578dde5a2c09eed4b5e8ef45123381d2fd7660521d775a9176db8`.

- Change: Merge pull request #26 from arnavam/ci/use-current-oan-helm-main
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@4a32342d9963](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/4a32342d9963c2a329b9b0c5876b5c4c8800e753)
- Changes since 0.0.1-develop.20: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/73c63c79b4f294d0bb6c51fd8bdef25355704f04...4a32342d9963c2a329b9b0c5876b5c4c8800e753

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.21` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.21.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.20

<!-- source-commit: 73c63c79b4f294d0bb6c51fd8bdef25355704f04 version: 0.0.1-develop.20 -->
Published 2026-12-28. Archive SHA-256 `e2b6b9e5983a67e83585705fd0dd0b18582d79677a8bf26e62305d7b188764ea`.

- Change: Merge pull request #27 from pavanns/feat/uat-release-from-main
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@73c63c79b4f2](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/73c63c79b4f294d0bb6c51fd8bdef25355704f04)
- Changes since 0.0.1-develop.19: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/9f0933ef0d883308d9ed4a606215111dbd1743cd...73c63c79b4f294d0bb6c51fd8bdef25355704f04

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.20@sha256:1bdbb2a9857d7bf3faa78145d02cbbb12a629114ca99a1adcbe6aabb7c7db6dd` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.20.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.19

<!-- source-commit: 9f0933ef0d883308d9ed4a606215111dbd1743cd version: 0.0.1-develop.19 -->
Published 2026-12-26. Archive SHA-256 `a4ec2e981fca2cb61a9a23f04b4948f2843f9e28deaf73596382e10017d4bbfc`.

- Change: Merge pull request #24 from arnavam/fix/frappe-service-no-xtrace
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@9f0933ef0d88](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/9f0933ef0d883308d9ed4a606215111dbd1743cd)
- Changes since 0.0.1-develop.18: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/bee7c1e93cda38ed054d4603c0e2392ff208f176...9f0933ef0d883308d9ed4a606215111dbd1743cd

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.19@sha256:79104f56b84ba277ae4b93a000978e34c1d5fcfc34c21c301d8899ee336a83dd` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.19.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.18

<!-- source-commit: bee7c1e93cda38ed054d4603c0e2392ff208f176 version: 0.0.1-develop.18 -->
Published 2026-12-25. Archive SHA-256 `23bb8cb3223432f52dfd29053c11417a894a7c60ffadb7f377bd448fd93a7668`.

- Change: chore(apisix): regenerate gateway config for the delegated-users route (#23)
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@bee7c1e93cda](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/bee7c1e93cda38ed054d4603c0e2392ff208f176)
- Changes since 0.0.1-develop.17: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/ef23914b416355b6dae3d9ec453caec786f90651...bee7c1e93cda38ed054d4603c0e2392ff208f176

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.18@sha256:11626427ca1b206b067c8b473705ea8b6910e77599d5cb8e47efac7a07f546b8` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.18.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.17

<!-- source-commit: ef23914b416355b6dae3d9ec453caec786f90651 version: 0.0.1-develop.17 -->
Published 2026-12-25. Archive SHA-256 `88d87d2d68a43a9abfb93df367ef600a95168d7d952aeb247df1f149bd90e716`.

- Change: Merge pull request #22 from arnavam/feat/integration-admin
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@ef23914b4163](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/ef23914b416355b6dae3d9ec453caec786f90651)
- Changes since 0.0.1-develop.16: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be...ef23914b416355b6dae3d9ec453caec786f90651

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.17@sha256:db903734c39d941b2616e25ca37a4ea0110de7c278f82c6586890243010f49ef` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.17.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.16

<!-- source-commit: a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be version: 0.0.1-develop.16 -->
Published 2026-12-25. Archive SHA-256 `c8c7cdcb9eb76002de51a3ab17882ee3c74267f54357ae1c4a006986f3b307eb`.

- Change: Merge pull request #20 from arnavam/feat/a2c-consent-request-routes
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@a0c9c5fd5b7b](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be)
- Changes since 0.0.1-develop.15: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be...a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.16@sha256:5e6e7788e0d4926ba7196c52b8158b9b11bbecaf9ed4ddfdaa3cc6a38b81cf5f` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.16.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.15

<!-- source-commit: a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be version: 0.0.1-develop.15 -->
Published 2026-12-14. Archive SHA-256 `a92a344f601ce5d2cfb553535fa9dbf9b8ca1496547b6d89e359415b081bac13`.

- Change: Merge pull request #20 from arnavam/feat/a2c-consent-request-routes
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@a0c9c5fd5b7b](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be)
- Changes since 0.0.1-develop.14: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/e045ec047361826ce4c8d7f260f0921cabb3e27f...a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.15@sha256:a55a59850f23e46cf861233ca5cf63f2d089ec4376dabca1268cd26a33ef55c6` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.15.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.14

<!-- source-commit: e045ec047361826ce4c8d7f260f0921cabb3e27f version: 0.0.1-develop.14 -->
Published 2026-12-10. Archive SHA-256 `5ab7acca18ceff479430e91c2e5ab5da63b2b1deb767ee1bb3d7204fa2ec44ad`.

- Change: Merge pull request #18 from arnavam/fix/seed-upstreams-to-db
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@e045ec047361](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/e045ec047361826ce4c8d7f260f0921cabb3e27f)
- Changes since 0.0.1-develop.13: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/e045ec047361826ce4c8d7f260f0921cabb3e27f...e045ec047361826ce4c8d7f260f0921cabb3e27f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.14@sha256:b80dacb557edc29651c3c0caf726e4bb73d4c83f191018665b61805185e84829` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.14.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.13

<!-- source-commit: e045ec047361826ce4c8d7f260f0921cabb3e27f version: 0.0.1-develop.13 -->
Published 2026-12-02. Archive SHA-256 `0b217e6bd4bf450ef97a2eaa10aa6cf31fdcc5f4987499a39eb38c63c1c6cf10`.

- Change: Merge pull request #18 from arnavam/fix/seed-upstreams-to-db
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@e045ec047361](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/e045ec047361826ce4c8d7f260f0921cabb3e27f)
- Changes since 0.0.1-develop.12: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/3bf5c442bb16905516ff6b61ad5de800b7c39e10...e045ec047361826ce4c8d7f260f0921cabb3e27f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.13@sha256:348d34ce91d70a21dbf29ece2db9fae42fbf7eae3f320173dd17f6528cb24e47` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.13.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.12

<!-- source-commit: 3bf5c442bb16905516ff6b61ad5de800b7c39e10 version: 0.0.1-develop.12 -->
Published 2026-12-01. Archive SHA-256 `b87510f4202f5a8fb9d220ea5a839f209c73bffc63dae779803a0f303087cd44`.

- Change: Merge pull request #17 from arnavam/fix/seed-upstreams-to-db
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@3bf5c442bb16](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/3bf5c442bb16905516ff6b61ad5de800b7c39e10)
- Changes since 0.0.1-develop.11: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0...3bf5c442bb16905516ff6b61ad5de800b7c39e10

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.12@sha256:7ef6331200ea26caa1c703b8e8f90aebf30250c8d5ccabf5b33258552bc0a7e2` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.12.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.11

<!-- source-commit: a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0 version: 0.0.1-develop.11 -->
Published 2026-12-01. Archive SHA-256 `ef94d0b701bb4b11d594cdcf816630e9d6acea9f327f79e95eca2fa0b65a9d02`.

- Change: Merge pull request #15 from arnavam/fix/seed-settings-defaults
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@a3e30dab151c](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0)
- Changes since 0.0.1-develop.10: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0...a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.11@sha256:49701eff04ecf8aeb508923fdcf4051510c4ea9a22dfe4b094c9f55af38ba284` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.11.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.10

<!-- source-commit: a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0 version: 0.0.1-develop.10 -->
Published 2026-12-01. Archive SHA-256 `cb7a8406498194046cf3063c9325c4c74d4117b35c036a5eb12233f51979843b`.

- Change: Merge pull request #15 from arnavam/fix/seed-settings-defaults
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@a3e30dab151c](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0)
- Changes since 0.0.1-develop.9: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/3bbf4b8807bdfde8edf90baecb2da41a47f24805...a3e30dab151c0af1a2f9ef4d7d4f0441cea340d0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.10@sha256:aedf39b15675f3f73f352cd1789418404d5c0c2ea0351e608318986127e4eb92` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.10.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.9

<!-- source-commit: 3bbf4b8807bdfde8edf90baecb2da41a47f24805 version: 0.0.1-develop.9 -->
Published 2026-11-30. Archive SHA-256 `fe699a5cd56cbabd8824ecb32c8f77e5a01d78ba448fbc8a8bff34c4d1c97918`.

- Change: Merge pull request #14 from arnavam/feat/marketplace-price-sync
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@3bbf4b8807bd](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/3bbf4b8807bdfde8edf90baecb2da41a47f24805)
- Changes since 0.0.1-develop.8: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/3bbf4b8807bdfde8edf90baecb2da41a47f24805...3bbf4b8807bdfde8edf90baecb2da41a47f24805

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.9@sha256:6cff96c9204a492b79260866bbc4bd7e9b2ea103e6cca41aed316eaa72cae6dd` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.9.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.8

<!-- source-commit: 3bbf4b8807bdfde8edf90baecb2da41a47f24805 version: 0.0.1-develop.8 -->
Published 2026-11-30. Archive SHA-256 `25982000f7be4a843d68f0cff0d8da905e4e64e94e70897db3b8abb0030cb3ad`.

- Change: Merge pull request #14 from arnavam/feat/marketplace-price-sync
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@3bbf4b8807bd](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/3bbf4b8807bdfde8edf90baecb2da41a47f24805)
- Changes since 0.0.1-develop.7: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/0d60d8a363221a1d79740e767adef93eb7e30447...3bbf4b8807bdfde8edf90baecb2da41a47f24805

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.8@sha256:2aa88e7db20c162ca521bb92b9cf8f35c4474b47491de986d821a6ebd7d9831a` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.8.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.7

<!-- source-commit: 0d60d8a363221a1d79740e767adef93eb7e30447 version: 0.0.1-develop.7 -->
Published 2026-11-26. Archive SHA-256 `76e577efc8a46d7ea1c28b34312d2effec4687a1d41c4dc9d013e3052c8b3af1`.

- Change: Merge pull request #12 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@0d60d8a36322](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/0d60d8a363221a1d79740e767adef93eb7e30447)
- Changes since 0.0.1-develop.6: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/992170dc48ffc7a31611c3e281f0d340298e543f...0d60d8a363221a1d79740e767adef93eb7e30447

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.7@sha256:dff745198ab0109db42feebfbf5dc9724fe64e246a3e1d0c04577b2c8dc0f27a` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.7.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.6

<!-- source-commit: 992170dc48ffc7a31611c3e281f0d340298e543f version: 0.0.1-develop.6 -->
Published 2026-11-26. Archive SHA-256 `f140de16540291094048dc12c6e28dd02279eaefac3308030ffe398f8fdbba4f`.

- Change: Merge pull request #10 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@992170dc48ff](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/992170dc48ffc7a31611c3e281f0d340298e543f)
- Changes since 0.0.1-develop.5: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/794b5f1333704d245d38573e83fa0ad2535022e0...992170dc48ffc7a31611c3e281f0d340298e543f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.6@sha256:5f684915c70b297954fe3176a86fa4db786054c50bfe0d81ad46a550ccbe8f5f` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.6.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.5

<!-- source-commit: 794b5f1333704d245d38573e83fa0ad2535022e0 version: 0.0.1-develop.5 -->
Published 2026-11-25. Archive SHA-256 `41cf266b53f385d4fa7caeff0d926aaf9b6172c2f1df232b25747be6f6905f72`.

- Change: Merge pull request #8 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@794b5f133370](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/794b5f1333704d245d38573e83fa0ad2535022e0)
- Changes since 0.0.1-develop.2: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/0bdcff4a353354d017b89ab22601d36e8ec2d52b...794b5f1333704d245d38573e83fa0ad2535022e0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.5@sha256:42c175dc823da405166a50154b4b8b31cd8b28a45d6a87c558adfbdd9ae54cf1` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.5.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.2

<!-- source-commit: 0bdcff4a353354d017b89ab22601d36e8ec2d52b version: 0.0.1-develop.2 -->
Published 2026-11-19. Archive SHA-256 `efaa6437036b2ab512f367fd38625433a497c91f783221f494fca3b58affe353`.

- Change: Merge pull request #4 from arnavam/chore/develop-chart-version
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@0bdcff4a3533](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/0bdcff4a353354d017b89ab22601d36e8ec2d52b)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-develop.2` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-farmer-app-service-0.0.1-develop.2.tgz -n farmer-app --reset-values -f helm/environments/dev/oan-farmer-app-service.yaml --wait --timeout 15m
```

