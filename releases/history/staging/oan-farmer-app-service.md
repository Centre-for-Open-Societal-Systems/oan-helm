# oan-farmer-app-service: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-staging.13

<!-- source-commit: f23114f2ed8fcd4fec9d9436592b3862a25731d2 version: 0.0.1-staging.13 -->
Published 2027-01-01. Archive SHA-256 `0a50e2a7135312bdac2e64dceadaea9ee661d79285b7d0cdcf12fafa51a77b5b`.

- Change: Merge pull request #38 from pavanns/ci/deploy-uat-from-main
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@f23114f2ed8f](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/f23114f2ed8fcd4fec9d9436592b3862a25731d2)
- Changes since 0.0.1-staging.11: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/786eff1cde0cbf77d28ab17266b5adf610a1f3c3...f23114f2ed8fcd4fec9d9436592b3862a25731d2

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.13` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.13.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.11

<!-- source-commit: 786eff1cde0cbf77d28ab17266b5adf610a1f3c3 version: 0.0.1-staging.11 -->
Published 2026-12-30. Archive SHA-256 `640fe00531c0f2f084bd5a0977ae6e9f6abd249cff5e9b48aa1d36ca4980cd59`.

- Change: Merge pull request #35 from pavanns/fix/frappe-clear-cache-pull-secret
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@786eff1cde0c](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/786eff1cde0cbf77d28ab17266b5adf610a1f3c3)
- Changes since 0.0.1-rc.1: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1...786eff1cde0cbf77d28ab17266b5adf610a1f3c3

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.11` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.11.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-rc.1

<!-- source-commit: bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1 version: 0.0.1-rc.1 -->
Published 2026-12-29. Archive SHA-256 `15ef8d8a40efcd5aa775578a559bed35422a5067ff85da3af0741d71c537ac93`.

- Change: Merge pull request #33 from arnavam/fix/frappe-linter-findings
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@bfab2a11031d](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1)
- Changes since 0.0.1-staging.10: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1...bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-rc.1` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-rc.1.tgz -n farmer-app --reset-values -f helm/environments/uat/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.10

<!-- source-commit: bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1 version: 0.0.1-staging.10 -->
Published 2026-12-29. Archive SHA-256 `c95dfa587f7bdae53be2c14ae274a495ce4edb4c177d4eb398dc2eb0b9b7c701`.

- Change: Merge pull request #33 from arnavam/fix/frappe-linter-findings
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@bfab2a11031d](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1)
- Changes since 0.0.1-staging.9: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/83a27fd3152812f380571f517a04c7c32ea0b5e4...bfab2a11031d2ed01f88e0fbc0e4eced2a741bd1

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.10` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.10.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.9

<!-- source-commit: 83a27fd3152812f380571f517a04c7c32ea0b5e4 version: 0.0.1-staging.9 -->
Published 2026-12-28. Archive SHA-256 `97da7c9871b3553df739b35a07733953dbc07acf214432ab5bb7cf596ef43c14`.

- Change: Merge pull request #25 from arnavam/feat/consent-request-deny
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@83a27fd31528](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/83a27fd3152812f380571f517a04c7c32ea0b5e4)
- Changes since 0.0.1-staging.7: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be...83a27fd3152812f380571f517a04c7c32ea0b5e4

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.9` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.9.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.7

<!-- source-commit: a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be version: 0.0.1-staging.7 -->
Published 2026-12-16. Archive SHA-256 `511c4244adaee61b43ffd11f7d02b9ee207d68f31cc21aa75468f310aef865a8`.

- Change: Merge pull request #20 from arnavam/feat/a2c-consent-request-routes
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@a0c9c5fd5b7b](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be)
- Changes since 0.0.1-staging.6: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/e045ec047361826ce4c8d7f260f0921cabb3e27f...a0c9c5fd5b7be0a52bcb2490dd9f7328dddb88be

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.7@sha256:a55a59850f23e46cf861233ca5cf63f2d089ec4376dabca1268cd26a33ef55c6` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.7.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.6

<!-- source-commit: e045ec047361826ce4c8d7f260f0921cabb3e27f version: 0.0.1-staging.6 -->
Published 2026-12-02. Archive SHA-256 `9f04e222ecc51006c62e9a50da77233a915dd0126d27c38d4e37b5b8b0a85dfc`.

- Change: Merge pull request #18 from arnavam/fix/seed-upstreams-to-db
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@e045ec047361](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/e045ec047361826ce4c8d7f260f0921cabb3e27f)
- Changes since 0.0.1-staging.4: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/0d60d8a363221a1d79740e767adef93eb7e30447...e045ec047361826ce4c8d7f260f0921cabb3e27f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.6@sha256:348d34ce91d70a21dbf29ece2db9fae42fbf7eae3f320173dd17f6528cb24e47` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.6.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.4

<!-- source-commit: 0d60d8a363221a1d79740e767adef93eb7e30447 version: 0.0.1-staging.4 -->
Published 2026-11-27. Archive SHA-256 `f92c4ba2a047281ba5b2b21ea6990f4eb9446592b96e7850c15597289d5e04f1`.

- Change: Merge pull request #12 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@0d60d8a36322](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/0d60d8a363221a1d79740e767adef93eb7e30447)
- Changes since 0.0.1-staging.3: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/992170dc48ffc7a31611c3e281f0d340298e543f...0d60d8a363221a1d79740e767adef93eb7e30447

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.4@sha256:dff745198ab0109db42feebfbf5dc9724fe64e246a3e1d0c04577b2c8dc0f27a` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.4.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.3

<!-- source-commit: 992170dc48ffc7a31611c3e281f0d340298e543f version: 0.0.1-staging.3 -->
Published 2026-11-26. Archive SHA-256 `829b7b1c708aa33245a30a4f9542540f4baeadc1b2c84da97eb4f479ec4514ee`.

- Change: Merge pull request #10 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@992170dc48ff](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/992170dc48ffc7a31611c3e281f0d340298e543f)
- Changes since 0.0.1-staging.2: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/794b5f1333704d245d38573e83fa0ad2535022e0...992170dc48ffc7a31611c3e281f0d340298e543f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.3@sha256:5f684915c70b297954fe3176a86fa4db786054c50bfe0d81ad46a550ccbe8f5f` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.3.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.2

<!-- source-commit: 794b5f1333704d245d38573e83fa0ad2535022e0 version: 0.0.1-staging.2 -->
Published 2026-11-26. Archive SHA-256 `cf3dad9906a64ed9faa7ab9f63a205fc5222c265e7629f2cc42acaf67b90309d`.

- Change: Merge pull request #8 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@794b5f133370](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/794b5f1333704d245d38573e83fa0ad2535022e0)
- Changes since 0.0.1-staging.1: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/794b5f1333704d245d38573e83fa0ad2535022e0...794b5f1333704d245d38573e83fa0ad2535022e0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.2@sha256:42c175dc823da405166a50154b4b8b31cd8b28a45d6a87c558adfbdd9ae54cf1` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.2.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.1

<!-- source-commit: 794b5f1333704d245d38573e83fa0ad2535022e0 version: 0.0.1-staging.1 -->
Published 2026-11-25. Archive SHA-256 `82681b40ecd84f67c65e069924e47e754636d6943b9e8ea8d27ada5f57b443cf`.

- Change: Merge pull request #8 from arnavam/ci/staging-qa-pipeline
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@794b5f133370](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/794b5f1333704d245d38573e83fa0ad2535022e0)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-staging.1@sha256:42c175dc823da405166a50154b4b8b31cd8b28a45d6a87c558adfbdd9ae54cf1` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-farmer-app-service-0.0.1-staging.1.tgz -n farmer-app --reset-values -f helm/environments/staging/oan-farmer-app-service.yaml --wait --timeout 15m
```

