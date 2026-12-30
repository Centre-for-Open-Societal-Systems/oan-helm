# oan-a2c-service: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-staging.47

<!-- source-commit: 2cd0a9c259f6e6d678ac3d97198f88bf7e5f4e34 version: 0.0.1-staging.47 -->
Published 2026-12-30. Archive SHA-256 `c0d8fce9e0217ad95c351e482fe27f67093f7a26e5d7e2ed1c51063506f249c2`.

- Change: refactor(rbac): remove remaining hardcoded role checks and preserve lead workflow roles (#350)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@2cd0a9c259f6](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/2cd0a9c259f6e6d678ac3d97198f88bf7e5f4e34)
- Changes since 0.0.1-staging.46: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd...2cd0a9c259f6e6d678ac3d97198f88bf7e5f4e34

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.47` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.47.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.46

<!-- source-commit: ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd version: 0.0.1-staging.46 -->
Published 2026-12-30. Archive SHA-256 `a7b14ed3e28197200832858190b75370ebb4b43b0808dbad94a6f236953c7043`.

- Change: feat(leads): allow helpdesk to mark warned leads as Duplicate (#348)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@ee7e7fe1bf4d](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd)
- Changes since 0.0.1-staging.45: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/0edf999d0b3b8c88519c503be3d3d951d81cc7d0...ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.46` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.46.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.45

<!-- source-commit: 0edf999d0b3b8c88519c503be3d3d951d81cc7d0 version: 0.0.1-staging.45 -->
Published 2026-12-30. Archive SHA-256 `ac72d8cc92f45eafbdec55a89b88fc99e83c9961ed058bdbafa5dfe99afd4731`.

- Change: feat(loans): allow moves among Submitted, In Review, Approved and return allowed_stages (#338)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@0edf999d0b3b](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/0edf999d0b3b8c88519c503be3d3d951d81cc7d0)
- Changes since 0.0.1-staging.44: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/ec71f86600f3cce7e5e5b42549701ca4fbb9150a...0edf999d0b3b8c88519c503be3d3d951d81cc7d0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.45` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.45.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.44

<!-- source-commit: ec71f86600f3cce7e5e5b42549701ca4fbb9150a version: 0.0.1-staging.44 -->
Published 2026-12-30. Archive SHA-256 `adf090ca93c527546b333cf4e5740cd801c4f06265083a1879ccc9129c9674fc`.

- Change: fix(consent): open a new OTP request when the selected fields, purpose or validity change (A2C-661) (#340)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@ec71f86600f3](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/ec71f86600f3cce7e5e5b42549701ca4fbb9150a)
- Changes since 0.0.1-staging.43: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/0633b719143c41b2838c035f51dd0609887e05be...ec71f86600f3cce7e5e5b42549701ca4fbb9150a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.44` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.44.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.43

<!-- source-commit: 0633b719143c41b2838c035f51dd0609887e05be version: 0.0.1-staging.43 -->
Published 2026-12-29. Archive SHA-256 `2ee1053d339b21117e96fa2cd15ae9c55eff465c1e35d171e33bbe56e48d9282`.

- Change: Merge pull request #334 from arnavam/revert/332-331-webhook-conflict-refusal
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@0633b719143c](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/0633b719143c41b2838c035f51dd0609887e05be)
- Changes since 0.0.1-staging.42: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b...0633b719143c41b2838c035f51dd0609887e05be

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.43` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.43.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.42

<!-- source-commit: ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b version: 0.0.1-staging.42 -->
Published 2026-12-29. Archive SHA-256 `4ef18c7018a3db3349edcd093e6ad4aa20d54db3ab2af1e23e7ceac84205c900`.

- Change: Merge pull request #332 from arnavam/fix/webhook-conflict-review-followups
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@ffe38fe0b861](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b)
- Changes since 0.0.1-staging.41: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/66daaf224bc3241e4a670c65dce9d97b54a45c88...ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.42` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.42.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.41

<!-- source-commit: 66daaf224bc3241e4a670c65dce9d97b54a45c88 version: 0.0.1-staging.41 -->
Published 2026-12-28. Archive SHA-256 `10abeb5dbac61059e2026fdc3892b2980be6986dcd5053fbc50cb3b06652a064`.

- Change: Merge pull request #328 from arnavam/fix/otp-error-message
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@66daaf224bc3](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/66daaf224bc3241e4a670c65dce9d97b54a45c88)
- Changes since 0.0.1-staging.40: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/3dde3bf97d040ea2bbde1b1c6e989e3eb533de9d...66daaf224bc3241e4a670c65dce9d97b54a45c88

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.41` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.41.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.40

<!-- source-commit: 3dde3bf97d040ea2bbde1b1c6e989e3eb533de9d version: 0.0.1-staging.40 -->
Published 2026-12-28. Archive SHA-256 `57c189f4043b78d9337461ce19b56226db5beb56d70b7366dd3be831c4ee6629`.

- Change: Merge pull request #326 from arnavam/fix/webhook-invalid-audit-in-lead-details
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@3dde3bf97d04](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/3dde3bf97d040ea2bbde1b1c6e989e3eb533de9d)
- Changes since 0.0.1-staging.39: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/3101653ba8e6758a1001f78bd6795277771f7d6d...3dde3bf97d040ea2bbde1b1c6e989e3eb533de9d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.40` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.40.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.39

<!-- source-commit: 3101653ba8e6758a1001f78bd6795277771f7d6d version: 0.0.1-staging.39 -->
Published 2026-12-28. Archive SHA-256 `bfaefed03902c4307ce92f1e15f380904ecda60565a58838d284081561890f97`.

- Change: Merge pull request #324 from arnavam/fix/a2c-661-otp-attempts
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@3101653ba8e6](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/3101653ba8e6758a1001f78bd6795277771f7d6d)
- Changes since 0.0.1-staging.38: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/d5d83df47599a89de9cbd41907f1b4ee6249d305...3101653ba8e6758a1001f78bd6795277771f7d6d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.39` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.39.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.38

<!-- source-commit: d5d83df47599a89de9cbd41907f1b4ee6249d305 version: 0.0.1-staging.38 -->
Published 2026-12-28. Archive SHA-256 `362b791b289166d97bdad7aa3f3035f0d234abd034e7a0642f69a4f80d3d40fc`.

- Change: Merge pull request #322 from arnavam/feat/loan-status-webhook-log
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@d5d83df47599](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/d5d83df47599a89de9cbd41907f1b4ee6249d305)
- Changes since 0.0.1-staging.37: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/8b39d30f30f2a72e758c7e1413db78f3d235dcae...d5d83df47599a89de9cbd41907f1b4ee6249d305

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.38` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.38.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.37

<!-- source-commit: 8b39d30f30f2a72e758c7e1413db78f3d235dcae version: 0.0.1-staging.37 -->
Published 2026-12-28. Archive SHA-256 `f5339f4642bbc1419c021769904b0f42f81114064e43509c8ddc46556b6d5fd7`.

- Change: Merge pull request #320 from arnavam/fix/a2c-654-lead-phone-and-webhook-routing
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@8b39d30f30f2](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/8b39d30f30f2a72e758c7e1413db78f3d235dcae)
- Changes since 0.0.1-staging.36: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/6e84bde25a486cbeeb863bf90271add0cf59f985...8b39d30f30f2a72e758c7e1413db78f3d235dcae

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.37` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.37.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.36

<!-- source-commit: 6e84bde25a486cbeeb863bf90271add0cf59f985 version: 0.0.1-staging.36 -->
Published 2026-12-27. Archive SHA-256 `e2865a84b04801d2e1e01ba93dc59b88b6cc8d87a265b6e4b438e4352e8aa915`.

- Change: Merge pull request #317 from arnavam/chore/rebuild-with-auth-69
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@6e84bde25a48](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/6e84bde25a486cbeeb863bf90271add0cf59f985)
- Changes since 0.0.1-staging.35: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/917f9f2766b9116db2a2a986b323b781a692ac6f...6e84bde25a486cbeeb863bf90271add0cf59f985

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.36` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.36.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.35

<!-- source-commit: 917f9f2766b9116db2a2a986b323b781a692ac6f version: 0.0.1-staging.35 -->
Published 2026-12-27. Archive SHA-256 `ed6d9bb9e7a7b20a7265411c25993b1068a6ad7c936b8f68abb6c501a978841f`.

- Change: Merge pull request #315 from arnavam/fix/da-picker-signed-in-on-da
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@917f9f2766b9](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/917f9f2766b9116db2a2a986b323b781a692ac6f)
- Changes since 0.0.1-staging.34: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/4ce71f172cc817add8f3e846fc493a6f834da90e...917f9f2766b9116db2a2a986b323b781a692ac6f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.35` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.35.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.34

<!-- source-commit: 4ce71f172cc817add8f3e846fc493a6f834da90e version: 0.0.1-staging.34 -->
Published 2026-12-27. Archive SHA-256 `b597e52beef0ff01094795c84dbd1c799bd0c575bbc07c15e56c2d1f310afd98`.

- Change: Merge pull request #313 from arnavam/feat/lead-current-loan-amount
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@4ce71f172cc8](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/4ce71f172cc817add8f3e846fc493a6f834da90e)
- Changes since 0.0.1-staging.33: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/1fb0328228326897704bc441f074327946df7fc7...4ce71f172cc817add8f3e846fc493a6f834da90e

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.34` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.34.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.33

<!-- source-commit: 1fb0328228326897704bc441f074327946df7fc7 version: 0.0.1-staging.33 -->
Published 2026-12-26. Archive SHA-256 `2f5ad9d465d49b8826d38d77830ddf3fe8b714e98b9379c13a2eb8dd0863604f`.

- Change: Merge pull request #311 from arnavam/fix/da-services-gateway
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@1fb032822832](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/1fb0328228326897704bc441f074327946df7fc7)
- Changes since 0.0.1-staging.32: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/8d3e2f5b0220eb0b752da46e1af6e05340606205...1fb0328228326897704bc441f074327946df7fc7

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.33` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.33.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.32

<!-- source-commit: 8d3e2f5b0220eb0b752da46e1af6e05340606205 version: 0.0.1-staging.32 -->
Published 2026-12-26. Archive SHA-256 `8dd8de3fb50b1c1f92977c0bd1b93ecbe1ae38eae19afc6f2a323e274f581568`.

- Change: Merge pull request #298 from arnavam/feat/rename-registration-number-to-tin
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@8d3e2f5b0220](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/8d3e2f5b0220eb0b752da46e1af6e05340606205)
- Changes since 0.0.1-staging.31: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/baeb8c1b6a58fd1a3169460e4d769e9ed14910c1...8d3e2f5b0220eb0b752da46e1af6e05340606205

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.32` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.32.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.31

<!-- source-commit: baeb8c1b6a58fd1a3169460e4d769e9ed14910c1 version: 0.0.1-staging.31 -->
Published 2026-12-26. Archive SHA-256 `1645446427c90c7da5a3be973d4c8d574a7e7c0b90f88e320178079e5d615a5c`.

- Change: Merge pull request #299 from arnavam/feat/dashboard-location-codes
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@baeb8c1b6a58](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/baeb8c1b6a58fd1a3169460e4d769e9ed14910c1)
- Changes since 0.0.1-staging.30: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/d70734dbe203367dcd73a6ea86a8bd23669d28cd...baeb8c1b6a58fd1a3169460e4d769e9ed14910c1

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.31` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.31.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.30

<!-- source-commit: d70734dbe203367dcd73a6ea86a8bd23669d28cd version: 0.0.1-staging.30 -->
Published 2026-12-25. Archive SHA-256 `86d781010d25c0ae8e2c6241d1ba4c6b196fceaee2dba6b1c838e2e83e3690b4`.

- Change: Merge pull request #288 from arnavam/fix/bank-status-product-terms-only
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@d70734dbe203](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/d70734dbe203367dcd73a6ea86a8bd23669d28cd)
- Changes since 0.0.1-staging.29: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/90b7a79a1802285c05d168e69185e2109eb4f5e7...d70734dbe203367dcd73a6ea86a8bd23669d28cd

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.30` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.30.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.29

<!-- source-commit: 90b7a79a1802285c05d168e69185e2109eb4f5e7 version: 0.0.1-staging.29 -->
Published 2026-12-25. Archive SHA-256 `aebd01650fc8c96e9e8225d8b7b279a6e82d54de3c847f5422991376fcd2e0fb`.

- Change: Merge pull request #282 from arnavam/feat/desk-admin-access
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@90b7a79a1802](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/90b7a79a1802285c05d168e69185e2109eb4f5e7)
- Changes since 0.0.1-staging.28: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/3833746ca08e9b6cbc9b19f4c8165eae30c35d85...90b7a79a1802285c05d168e69185e2109eb4f5e7

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.29` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.29.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.28

<!-- source-commit: 3833746ca08e9b6cbc9b19f4c8165eae30c35d85 version: 0.0.1-staging.28 -->
Published 2026-12-25. Archive SHA-256 `c8398563faae2839bf72fca6a28a7f8c4586db9af29ef95dd37d7005164e6615`.

- Change: Merge pull request #284 from arnavam/fix/consent-scoped-basic-profile
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@3833746ca08e](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/3833746ca08e9b6cbc9b19f4c8165eae30c35d85)
- Changes since 0.0.1-staging.27: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/4af2ec2c1388bb318f5b669279b6604fcb0ddaf2...3833746ca08e9b6cbc9b19f4c8165eae30c35d85

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.28` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.28.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.27

<!-- source-commit: 4af2ec2c1388bb318f5b669279b6604fcb0ddaf2 version: 0.0.1-staging.27 -->
Published 2026-12-24. Archive SHA-256 `850fd6e6ebbf9695de235249d09508df44e2389e4c035c011739bb108ddd9a5f`.

- Change: Merge pull request #280 from arnavam/fix/pin-image-digest
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@4af2ec2c1388](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/4af2ec2c1388bb318f5b669279b6604fcb0ddaf2)
- Changes since 0.0.1-staging.24: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/832350f90b3ecac29ac81089c6d4cc0d701109f9...4af2ec2c1388bb318f5b669279b6604fcb0ddaf2

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.27@sha256:9acbee563b0205b1511e6f4a2ce5cf4badcb065e922207c839ecce7dee894c97` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.27.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.24

<!-- source-commit: 832350f90b3ecac29ac81089c6d4cc0d701109f9 version: 0.0.1-staging.24 -->
Published 2026-12-17. Archive SHA-256 `5b530a4704d655f3dc6f65e7ffaf3549c2f02a18d2681944e182896c5effa436`.

- Change: Merge pull request #241 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@832350f90b3e](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/832350f90b3ecac29ac81089c6d4cc0d701109f9)
- Changes since 0.0.1-staging.22: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/a683978b0054b2dcb74a11fa0bed135e682e9545...832350f90b3ecac29ac81089c6d4cc0d701109f9

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.24` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.24.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.22

<!-- source-commit: a683978b0054b2dcb74a11fa0bed135e682e9545 version: 0.0.1-staging.22 -->
Published 2026-12-15. Archive SHA-256 `4a0d67bde968cd9e106b197dbf55418e0afbab9811606b66f39d111b3c60e8d6`.

- Change: Merge pull request #232 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@a683978b0054](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/a683978b0054b2dcb74a11fa0bed135e682e9545)
- Changes since 0.0.1-staging.21: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/94fba2a8b20646581a0caa94271c35355d6754ac...a683978b0054b2dcb74a11fa0bed135e682e9545

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.22` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.22.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.21

<!-- source-commit: 94fba2a8b20646581a0caa94271c35355d6754ac version: 0.0.1-staging.21 -->
Published 2026-12-14. Archive SHA-256 `efe6a870fc03273577a33f09d21b6418062f8ef351554c5d63b3e1dfba156ff1`.

- Change: Merge pull request #229 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@94fba2a8b206](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/94fba2a8b20646581a0caa94271c35355d6754ac)
- Changes since 0.0.1-staging.20: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/6e601a392fbac171c2ae73544a2923bc372dd59d...94fba2a8b20646581a0caa94271c35355d6754ac

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.21` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.21.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.20

<!-- source-commit: 6e601a392fbac171c2ae73544a2923bc372dd59d version: 0.0.1-staging.20 -->
Published 2026-12-13. Archive SHA-256 `61d867c2d17ccae9840534cae4f7cd796eec8f9f9e05bc470320f60cffe6bce9`.

- Change: Merge pull request #227 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@6e601a392fba](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/6e601a392fbac171c2ae73544a2923bc372dd59d)
- Changes since 0.0.1-staging.19: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/a3cf7f1df4fbeca68cc654622674f415165a1d03...6e601a392fbac171c2ae73544a2923bc372dd59d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.20` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.20.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.19

<!-- source-commit: a3cf7f1df4fbeca68cc654622674f415165a1d03 version: 0.0.1-staging.19 -->
Published 2026-12-10. Archive SHA-256 `55702ad137cd76329e5009dd4ee6ac4bfb62ab40b1b74cb1ac528bd6b4b4a698`.

- Change: Merge pull request #217 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@a3cf7f1df4fb](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/a3cf7f1df4fbeca68cc654622674f415165a1d03)
- Changes since 0.0.1-staging.18: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae...a3cf7f1df4fbeca68cc654622674f415165a1d03

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.19` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.19.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.18

<!-- source-commit: 943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae version: 0.0.1-staging.18 -->
Published 2026-12-10. Archive SHA-256 `e2766eceab9ccd96c6721471deab241caf3006972187853b4b71092ee34396ad`.

- Change: Merge pull request #195 from arnavam/promote/develop-through-2026-12-05
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@943d64f94ed7](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae)
- Changes since 0.0.1-staging.17: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae...943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.18` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.18.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.17

<!-- source-commit: 943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae version: 0.0.1-staging.17 -->
Published 2026-12-07. Archive SHA-256 `7879068efdd690cb0228ec4bcc21e51c8caddf0971559037536baf038d578e26`.

- Change: Merge pull request #195 from arnavam/promote/develop-through-2026-12-05
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@943d64f94ed7](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae)
- Changes since 0.0.1-staging.16: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/97afcc3b02d6d8e92407a74dde96472ceed6b044...943d64f94ed76f7f327bf2a1a9d6ec3bf564b3ae

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.17` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.17.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.16

<!-- source-commit: 97afcc3b02d6d8e92407a74dde96472ceed6b044 version: 0.0.1-staging.16 -->
Published 2026-12-04. Archive SHA-256 `84fe5218ca79656c84651a547cb336385ae9208dcf4a025e30601e7fc7f8c685`.

- Change: Merge pull request #186 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@97afcc3b02d6](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/97afcc3b02d6d8e92407a74dde96472ceed6b044)
- Changes since 0.0.1-staging.11: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/63553818cc2801fe10d0fb92f0209736991edf4e...97afcc3b02d6d8e92407a74dde96472ceed6b044

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.16` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.16.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.11

<!-- source-commit: 63553818cc2801fe10d0fb92f0209736991edf4e version: 0.0.1-staging.11 -->
Published 2026-12-01. Archive SHA-256 `4d7d8fe97e93802a54ab69cd32460982c9821bcaff89f101220f6d20e03afad9`.

- Change: Merge pull request #179 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@63553818cc28](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/63553818cc2801fe10d0fb92f0209736991edf4e)
- Changes since 0.0.1-staging.10: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/9f4883384a60d3e0262102c398f26f86974ef477...63553818cc2801fe10d0fb92f0209736991edf4e

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.11` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.11.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.10

<!-- source-commit: 9f4883384a60d3e0262102c398f26f86974ef477 version: 0.0.1-staging.10 -->
Published 2026-11-30. Archive SHA-256 `a58058a9aabec26e249846a4058f60656387047606b14e4d08a102a70aa67cb3`.

- Change: Merge pull request #176 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@9f4883384a60](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/9f4883384a60d3e0262102c398f26f86974ef477)
- Changes since 0.0.1-staging.9: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/b6ef3ff75e23964a3307ccf4615b0095ca9f11e1...9f4883384a60d3e0262102c398f26f86974ef477

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.10` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.10.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.9

<!-- source-commit: b6ef3ff75e23964a3307ccf4615b0095ca9f11e1 version: 0.0.1-staging.9 -->
Published 2026-11-30. Archive SHA-256 `ce42db153603bef98c0960c836de4474cc1be623e60e8f02ec3dc51c2aa07bf7`.

- Change: Merge pull request #171 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@b6ef3ff75e23](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/b6ef3ff75e23964a3307ccf4615b0095ca9f11e1)
- Changes since 0.0.1-staging.8: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/49ce592575833fef73bd506529b950fccab80c22...b6ef3ff75e23964a3307ccf4615b0095ca9f11e1

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.9` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.9.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.8

<!-- source-commit: 49ce592575833fef73bd506529b950fccab80c22 version: 0.0.1-staging.8 -->
Published 2026-11-28. Archive SHA-256 `be6691b947e75e024feb9e5aff643f97c134e7d6ba18e3f28e61ff96c965a9d8`.

- Change: Merge pull request #165 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@49ce59257583](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/49ce592575833fef73bd506529b950fccab80c22)
- Changes since 0.0.1-staging.6: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/1d2250caad74908ee08b3f6dc689e71eb7aa93ce...49ce592575833fef73bd506529b950fccab80c22

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.8` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.8.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.6

<!-- source-commit: 1d2250caad74908ee08b3f6dc689e71eb7aa93ce version: 0.0.1-staging.6 -->
Published 2026-11-25. Archive SHA-256 `0c2466238283694573c0310791022cfb8865cbcd8bed58a4e0eb5d93fd3db496`.

- Change: Merge pull request #157 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@1d2250caad74](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/1d2250caad74908ee08b3f6dc689e71eb7aa93ce)
- Changes since 0.0.1-staging.4: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/f53c54d4a911c1c437eaaef15184599b23afa517...1d2250caad74908ee08b3f6dc689e71eb7aa93ce

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.6` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.6.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.4

<!-- source-commit: f53c54d4a911c1c437eaaef15184599b23afa517 version: 0.0.1-staging.4 -->
Published 2026-11-25. Archive SHA-256 `ad21a66cacb7d76aeafe1f3d825428c3ee1c25c1478699b469f2130b828349c2`.

- Change: Merge pull request #155 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@f53c54d4a911](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/f53c54d4a911c1c437eaaef15184599b23afa517)
- Changes since 0.0.1-staging.3: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/4ea6aa41582366a4b2c5cdcce87d8d71c6581975...f53c54d4a911c1c437eaaef15184599b23afa517

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.4` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.4.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.3

<!-- source-commit: 4ea6aa41582366a4b2c5cdcce87d8d71c6581975 version: 0.0.1-staging.3 -->
Published 2026-11-24. Archive SHA-256 `33b377993ab2c437b53fe3954d1ca29f7a4327faecade70d84ad5ae0676edcf1`.

- Change: Merge pull request #153 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@4ea6aa415823](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/4ea6aa41582366a4b2c5cdcce87d8d71c6581975)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-a2c-service/a2c-service:0.0.1-staging.3` |

Return to this version:

```sh
helm upgrade a2c https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-a2c-service-0.0.1-staging.3.tgz -n a2c --reset-values -f helm/environments/staging/oan-a2c-service.yaml --wait --timeout 15m
```

