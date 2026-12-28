# oan-grievance-service: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-staging.42

<!-- source-commit: 1764613f477adcbcb0aa38f20ece1f223cf4546d version: 0.0.1-staging.42 -->
Published 2026-12-28. Archive SHA-256 `7f2a8ff098805409375752f32e3260d40a671140587b0fa170a72151b6f7d4cf`.

- Change: Merge pull request #242 from arnavam/feat/duplicate-reference-id
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1764613f477a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1764613f477adcbcb0aa38f20ece1f223cf4546d)
- Changes since 0.0.1-staging.41: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1b18e0c7ea6e022850c434ea9fccebb688099a59...1764613f477adcbcb0aa38f20ece1f223cf4546d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.42` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.42.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.41

<!-- source-commit: 1b18e0c7ea6e022850c434ea9fccebb688099a59 version: 0.0.1-staging.41 -->
Published 2026-12-27. Archive SHA-256 `8594f33a0c806d0f3ad77fad40444b9725259542c0260fce54f3775e5d326ba8`.

- Change: Merge pull request #239 from arnavam/fix/submitter-reassignment-notifications
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1b18e0c7ea6e](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1b18e0c7ea6e022850c434ea9fccebb688099a59)
- Changes since 0.0.1-staging.40: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/7932a31fa0a92d614dd1d10e9aea5b842fa4050c...1b18e0c7ea6e022850c434ea9fccebb688099a59

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.41` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.41.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.40

<!-- source-commit: 7932a31fa0a92d614dd1d10e9aea5b842fa4050c version: 0.0.1-staging.40 -->
Published 2026-12-27. Archive SHA-256 `44b6589452ea0ea2343d5343ad5a65453f25aa60a37fb38dbe2d18ae83dfe030`.

- Change: Merge pull request #238 from arnavam/refactor/remove-delete-attachment-api
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@7932a31fa0a9](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/7932a31fa0a92d614dd1d10e9aea5b842fa4050c)
- Changes since 0.0.1-staging.39: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/ca7160dc51dca645769724602ffc2504edf40619...7932a31fa0a92d614dd1d10e9aea5b842fa4050c

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.40` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.40.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.39

<!-- source-commit: ca7160dc51dca645769724602ffc2504edf40619 version: 0.0.1-staging.39 -->
Published 2026-12-27. Archive SHA-256 `c811ac5e5f828e7e2099c8dd0bf7101e3c550fc1f6b43aa006019c24dae3270e`.

- Change: Merge pull request #236 from arnavam/fix/hide-internal-files-by-id
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@ca7160dc51dc](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/ca7160dc51dca645769724602ffc2504edf40619)
- Changes since 0.0.1-staging.38: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/ca7160dc51dca645769724602ffc2504edf40619...ca7160dc51dca645769724602ffc2504edf40619

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.39` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.39.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.38

<!-- source-commit: ca7160dc51dca645769724602ffc2504edf40619 version: 0.0.1-staging.38 -->
Published 2026-12-27. Archive SHA-256 `4582bc8f2394bb0a22d1fe12674cc1e5319f0558ac1f1f88663e778d889801e4`.

- Change: Merge pull request #236 from arnavam/fix/hide-internal-files-by-id
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@ca7160dc51dc](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/ca7160dc51dca645769724602ffc2504edf40619)
- Changes since 0.0.1-staging.37: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/611b60a5768ef8142c90021ecad16490f0b3fb67...ca7160dc51dca645769724602ffc2504edf40619

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.38` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.38.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.37

<!-- source-commit: 611b60a5768ef8142c90021ecad16490f0b3fb67 version: 0.0.1-staging.37 -->
Published 2026-12-27. Archive SHA-256 `8aa13ec4dbac6831da11ff028f9ea98fe0ece6c180b04980a9f735608cfa06bf`.

- Change: Merge pull request #234 from arnavam/fix/hide-internal-attachments
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@611b60a5768e](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/611b60a5768ef8142c90021ecad16490f0b3fb67)
- Changes since 0.0.1-staging.36: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471...611b60a5768ef8142c90021ecad16490f0b3fb67

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.37` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.37.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.36

<!-- source-commit: 9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471 version: 0.0.1-staging.36 -->
Published 2026-12-27. Archive SHA-256 `74c172ddbf16c4b2d42b3c779928bbda5e5dfd70f603e958069c6a739ad9541f`.

- Change: Merge pull request #231 from arnavam/feat/officer-desk-capability
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@9bb1dfb7b4bb](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471)
- Changes since 0.0.1-staging.35: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/2a991faf9a66c86999ca073f48e8746ea8d93ba8...9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.36` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.36.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.35

<!-- source-commit: 2a991faf9a66c86999ca073f48e8746ea8d93ba8 version: 0.0.1-staging.35 -->
Published 2026-12-26. Archive SHA-256 `ad5195b3fb1a838f5a46e487b23c8149aae6d4be8bb1e9a3c6b1a9e0a5f469c9`.

- Change: Merge pull request #225 from arnavam/fix/officer-candidates-rate-limit
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@2a991faf9a66](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/2a991faf9a66c86999ca073f48e8746ea8d93ba8)
- Changes since 0.0.1-staging.34: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/65b82fd8112bf1d04b4259d087ae260d0a0a82bb...2a991faf9a66c86999ca073f48e8746ea8d93ba8

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.35` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.35.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.34

<!-- source-commit: 65b82fd8112bf1d04b4259d087ae260d0a0a82bb version: 0.0.1-staging.34 -->
Published 2026-12-26. Archive SHA-256 `797a6202493adaeb97115091740df2f96bda4ec3b873f74051f858d753520b3e`.

- Change: Merge pull request #220 from arnavam/feat/user-type-view
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@65b82fd8112b](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/65b82fd8112bf1d04b4259d087ae260d0a0a82bb)
- Changes since 0.0.1-staging.33: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1eae9f1c281924108265060a6bcadd0afec8eaa9...65b82fd8112bf1d04b4259d087ae260d0a0a82bb

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.34` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.34.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.33

<!-- source-commit: 1eae9f1c281924108265060a6bcadd0afec8eaa9 version: 0.0.1-staging.33 -->
Published 2026-12-26. Archive SHA-256 `d0bcdbf52ccebc88e86b6bcd6f1949f716ffff6521f7577c5d162c471a38edca`.

- Change: Merge pull request #218 from arnavam/chore/qa-seed-off
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1eae9f1c2819](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1eae9f1c281924108265060a6bcadd0afec8eaa9)
- Changes since 0.0.1-staging.29: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/469dcaab52a1c9b0921742ec1fe1e6dbcea03d8c...1eae9f1c281924108265060a6bcadd0afec8eaa9

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.33` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.33.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.29

<!-- source-commit: 469dcaab52a1c9b0921742ec1fe1e6dbcea03d8c version: 0.0.1-staging.29 -->
Published 2026-12-11. Archive SHA-256 `f2aceaf7f6f62e13ec91c73d4be4909b56ea8a387d4a8233b0b10149c10db01b`.

- Change: Merge pull request #191 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@469dcaab52a1](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/469dcaab52a1c9b0921742ec1fe1e6dbcea03d8c)
- Changes since 0.0.1-staging.28: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66...469dcaab52a1c9b0921742ec1fe1e6dbcea03d8c

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.29` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.29.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.28

<!-- source-commit: 1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66 version: 0.0.1-staging.28 -->
Published 2026-12-10. Archive SHA-256 `afccf4c13b43c1f3ef905c8dcb08b8da94ad359fe774b06cc558d365ca24c882`.

- Change: Merge pull request #185 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1e3d24fc7d42](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66)
- Changes since 0.0.1-staging.27: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66...1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.28` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.28.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.27

<!-- source-commit: 1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66 version: 0.0.1-staging.27 -->
Published 2026-12-08. Archive SHA-256 `df3f2461a86d818717f9980886d9852abe9bd3503990eae269c388ed51347345`.

- Change: Merge pull request #185 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1e3d24fc7d42](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66)
- Changes since 0.0.1-staging.21: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4aeed7b26e27d057f631f9ebd17480797f5c46d7...1e3d24fc7d420d51fc3b60b9e9a1e759a0728c66

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.27` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.27.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.21

<!-- source-commit: 4aeed7b26e27d057f631f9ebd17480797f5c46d7 version: 0.0.1-staging.21 -->
Published 2026-12-01. Archive SHA-256 `3fefbc621407e345774d8a2de880a5a92bc83d573d6ffe487fbd8bbca4930be9`.

- Change: Merge pull request #176 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4aeed7b26e27](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4aeed7b26e27d057f631f9ebd17480797f5c46d7)
- Changes since 0.0.1-staging.19: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/5cdcf3b88060b0615b77f43c27bc3be62e8b5d28...4aeed7b26e27d057f631f9ebd17480797f5c46d7

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.21` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.21.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.19

<!-- source-commit: 5cdcf3b88060b0615b77f43c27bc3be62e8b5d28 version: 0.0.1-staging.19 -->
Published 2026-12-01. Archive SHA-256 `dcb871a3ecb43c59afeea5d437a7b50b8395919f8a6d6fef15ad3e73f0a8dfc1`.

- Change: Merge pull request #173 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@5cdcf3b88060](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/5cdcf3b88060b0615b77f43c27bc3be62e8b5d28)
- Changes since 0.0.1-staging.16: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1b285c9d5f729f392d22baadc8c2bc3c04c8d8d6...5cdcf3b88060b0615b77f43c27bc3be62e8b5d28

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.19` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.19.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.16

<!-- source-commit: 1b285c9d5f729f392d22baadc8c2bc3c04c8d8d6 version: 0.0.1-staging.16 -->
Published 2026-11-28. Archive SHA-256 `8a2fb316c592cbaba4366dc68569487d155e6e8d4eae0f53ed206dfd77674f0c`.

- Change: Merge pull request #167 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1b285c9d5f72](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1b285c9d5f729f392d22baadc8c2bc3c04c8d8d6)
- Changes since 0.0.1-staging.15: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/711b081ebd710a9b868b9f07a1e96f16c89c5178...1b285c9d5f729f392d22baadc8c2bc3c04c8d8d6

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.16` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.16.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.15

<!-- source-commit: 711b081ebd710a9b868b9f07a1e96f16c89c5178 version: 0.0.1-staging.15 -->
Published 2026-11-25. Archive SHA-256 `f0610d4e0fc2ce7a765bc4cd65dbb75cfb224f198084d1c91a32f1c1b5c56b72`.

- Change: Merge pull request #155 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@711b081ebd71](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/711b081ebd710a9b868b9f07a1e96f16c89c5178)
- Changes since 0.0.1-staging.14: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93...711b081ebd710a9b868b9f07a1e96f16c89c5178

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.15` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.15.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-staging.14

<!-- source-commit: f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93 version: 0.0.1-staging.14 -->
Published 2026-11-24. Archive SHA-256 `a086455ac0422ec288135f78ad3e519b9ee552f2579b147ca271123bd84a3365`.

- Change: Merge pull request #151 from arnavam/resync/staging-into-develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@f4b2bda4b44a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-staging.14` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-grievance-service-0.0.1-staging.14.tgz -n grievance --reset-values -f helm/environments/staging/oan-grievance-service.yaml --wait --timeout 15m
```

