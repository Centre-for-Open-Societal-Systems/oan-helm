# oan-a2c-gateway: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-develop.190

<!-- source-commit: 7332d3a9f2c21967a9cf04a4be92163ea4afb921 version: 0.0.1-develop.190 -->
Published 2027-01-01. Archive SHA-256 `4f2bd479837b3c7c6422830e4c914ba610fef6430d162e7a4bfe6926a41213f6`.

- Change: Merge pull request #353 from arnavam/feat/visit-schedule-status-permissions
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@7332d3a9f2c2](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/7332d3a9f2c21967a9cf04a4be92163ea4afb921)
- Changes since 0.0.1-develop.188: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd...7332d3a9f2c21967a9cf04a4be92163ea4afb921

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.190.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.188

<!-- source-commit: ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd version: 0.0.1-develop.188 -->
Published 2026-12-30. Archive SHA-256 `117061dc63c4ff5a04e1575d8f5b691b46a682cfa04ffc863d0316d99413c66a`.

- Change: feat(leads): allow helpdesk to mark warned leads as Duplicate (#348)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@ee7e7fe1bf4d](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd)
- Changes since 0.0.1-develop.182: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/0edf999d0b3b8c88519c503be3d3d951d81cc7d0...ee7e7fe1bf4d7a070233de10dc6a84a6dda1a4fd

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.188.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.182

<!-- source-commit: 0edf999d0b3b8c88519c503be3d3d951d81cc7d0 version: 0.0.1-develop.182 -->
Published 2026-12-30. Archive SHA-256 `c5cbf2090c3aaf2660bb4be91581dd54947f458a24e39b1a3fc49ccdb00233e6`.

- Change: feat(loans): allow moves among Submitted, In Review, Approved and return allowed_stages (#338)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@0edf999d0b3b](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/0edf999d0b3b8c88519c503be3d3d951d81cc7d0)
- Changes since 0.0.1-develop.181: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/c06ff1586c90c3989b2fcd7ce494dc3fc57167de...0edf999d0b3b8c88519c503be3d3d951d81cc7d0

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.182.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.181

<!-- source-commit: c06ff1586c90c3989b2fcd7ce494dc3fc57167de version: 0.0.1-develop.181 -->
Published 2026-12-30. Archive SHA-256 `9326b77024163984070b4089d3d5b76ed5920670fe4de40667821c40462a9a5b`.

- Change: fix(webhook): verified-lead rules, canonical status codes and warnings (#337)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@c06ff1586c90](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/c06ff1586c90c3989b2fcd7ce494dc3fc57167de)
- Changes since 0.0.1-develop.176: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/0633b719143c41b2838c035f51dd0609887e05be...c06ff1586c90c3989b2fcd7ce494dc3fc57167de

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.181.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.176

<!-- source-commit: 0633b719143c41b2838c035f51dd0609887e05be version: 0.0.1-develop.176 -->
Published 2026-12-29. Archive SHA-256 `bfa9e635a5c9d892d2a952faef0d1557fd0e7773132bf4cfebd234626eaba641`.

- Change: Merge pull request #334 from arnavam/revert/332-331-webhook-conflict-refusal
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@0633b719143c](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/0633b719143c41b2838c035f51dd0609887e05be)
- Changes since 0.0.1-develop.175: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b...0633b719143c41b2838c035f51dd0609887e05be

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.176.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.175

<!-- source-commit: ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b version: 0.0.1-develop.175 -->
Published 2026-12-29. Archive SHA-256 `fe33c14e146413663af004124d32c5cf861c385f142e4be6a863266d1d2ab225`.

- Change: Merge pull request #332 from arnavam/fix/webhook-conflict-review-followups
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@ffe38fe0b861](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b)
- Changes since 0.0.1-develop.161: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/8d3e2f5b0220eb0b752da46e1af6e05340606205...ffe38fe0b86152ae0982f5744ad42e5b0c71ad3b

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.175.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.161

<!-- source-commit: 8d3e2f5b0220eb0b752da46e1af6e05340606205 version: 0.0.1-develop.161 -->
Published 2026-12-26. Archive SHA-256 `3868680abe88b3d96cc4ae00c5633c524199a83ee40c5c6a7e58e2d3046e1beb`.

- Change: Merge pull request #298 from arnavam/feat/rename-registration-number-to-tin
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@8d3e2f5b0220](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/8d3e2f5b0220eb0b752da46e1af6e05340606205)
- Changes since 0.0.1-develop.160: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/c6e8801db660ea99c1378e06d1631abd451f5471...8d3e2f5b0220eb0b752da46e1af6e05340606205

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.161.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.160

<!-- source-commit: c6e8801db660ea99c1378e06d1631abd451f5471 version: 0.0.1-develop.160 -->
Published 2026-12-26. Archive SHA-256 `93727349f55a8dd847876cec326af43b2e47df4fca87f9453103130a097ed455`.

- Change: Merge pull request #306 from arnavam/fix/profile-registry-phone
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@c6e8801db660](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/c6e8801db660ea99c1378e06d1631abd451f5471)
- Changes since 0.0.1-develop.153: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/b95004c8cbedbf0bff029609c5fe19384625b66c...c6e8801db660ea99c1378e06d1631abd451f5471

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.160.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.153

<!-- source-commit: b95004c8cbedbf0bff029609c5fe19384625b66c version: 0.0.1-develop.153 -->
Published 2026-12-26. Archive SHA-256 `880c19bae2dc37a1c561043b446b62f6bf1b9093f359848eacb6d2b137b79fb0`.

- Change: Merge pull request #293 from arnavam/fix/da-visit-payload
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@b95004c8cbed](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/b95004c8cbedbf0bff029609c5fe19384625b66c)
- Changes since 0.0.1-develop.147: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/90b7a79a1802285c05d168e69185e2109eb4f5e7...b95004c8cbedbf0bff029609c5fe19384625b66c

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.153.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.147

<!-- source-commit: 90b7a79a1802285c05d168e69185e2109eb4f5e7 version: 0.0.1-develop.147 -->
Published 2026-12-25. Archive SHA-256 `c4d58faef5dbc1a0a8b3eb3e64c67ae1f60332318ddd2dad5f7f48ef8e8b647e`.

- Change: Merge pull request #282 from arnavam/feat/desk-admin-access
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@90b7a79a1802](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/90b7a79a1802285c05d168e69185e2109eb4f5e7)
- Changes since 0.0.1-develop.143: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/fcb86131848bc7942993406c118e9251e96cad62...90b7a79a1802285c05d168e69185e2109eb4f5e7

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.147.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.143

<!-- source-commit: fcb86131848bc7942993406c118e9251e96cad62 version: 0.0.1-develop.143 -->
Published 2026-12-25. Archive SHA-256 `68ee06d421b2e232d78a36ed33dc57b0b9606bd39ac0ce9f336473d33b99986a`.

- Change: Merge pull request #273 from pavanns/feat/uat-release-from-main
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@fcb86131848b](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/fcb86131848bc7942993406c118e9251e96cad62)
- Changes since 0.0.1-develop.136: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/9636ed4e6b6b8b6331423921e2bcdb21eadf2f1b...fcb86131848bc7942993406c118e9251e96cad62

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.143.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.136

<!-- source-commit: 9636ed4e6b6b8b6331423921e2bcdb21eadf2f1b version: 0.0.1-develop.136 -->
Published 2026-12-24. Archive SHA-256 `a83202bf126232a5110cf340c468577e3387040c8669dc66a23b1ca1ab233a5e`.

- Change: Merge pull request #271 from arnavam/feat/lead-voice-note-download
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@9636ed4e6b6b](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/9636ed4e6b6b8b6331423921e2bcdb21eadf2f1b)
- Changes since 0.0.1-develop.133: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/618a8345be8a60a8ba6e3a6f2c5925e2ff0aa869...9636ed4e6b6b8b6331423921e2bcdb21eadf2f1b

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.136.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.133

<!-- source-commit: 618a8345be8a60a8ba6e3a6f2c5925e2ff0aa869 version: 0.0.1-develop.133 -->
Published 2026-12-24. Archive SHA-256 `6c236b463f456f04f80fbe3164b3f7560c8c7ee37c9651d3e8db8f0570bbdeb6`.

- Change: Merge pull request #269 from arnavam/fix/farmer-data-exposure
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@618a8345be8a](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/618a8345be8a60a8ba6e3a6f2c5925e2ff0aa869)
- Changes since 0.0.1-develop.132: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/0c26f1245fe6d2988fb72511b141bebe2290d00a...618a8345be8a60a8ba6e3a6f2c5925e2ff0aa869

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.133.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.132

<!-- source-commit: 0c26f1245fe6d2988fb72511b141bebe2290d00a version: 0.0.1-develop.132 -->
Published 2026-12-24. Archive SHA-256 `0891a8e95c7163e98c78eb787daac6bbad0e0fa0d50dedeecf6f3f30decf578f`.

- Change: Merge pull request #268 from arnavam/refactor/openapi-from-routes
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@0c26f1245fe6](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/0c26f1245fe6d2988fb72511b141bebe2290d00a)
- Changes since 0.0.1-develop.130: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/c408259904e1778224b5d0a6be9b23aead84f73b...0c26f1245fe6d2988fb72511b141bebe2290d00a

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.132.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.130

<!-- source-commit: c408259904e1778224b5d0a6be9b23aead84f73b version: 0.0.1-develop.130 -->
Published 2026-12-24. Archive SHA-256 `b84e6ec606093307829177316cd7af37c8a3223768310b472de24aff93e21c28`.

- Change: Merge pull request #267 from arnavam/feat/bank-admin-loan-webhook
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@c408259904e1](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/c408259904e1778224b5d0a6be9b23aead84f73b)
- Changes since 0.0.1-develop.128: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/1ed9f5c0b0633f93b8d740f6649beab4b5a0469c...c408259904e1778224b5d0a6be9b23aead84f73b

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.130.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.128

<!-- source-commit: 1ed9f5c0b0633f93b8d740f6649beab4b5a0469c version: 0.0.1-develop.128 -->
Published 2026-12-24. Archive SHA-256 `8aa6265b411f489b5bef487a1a0789bd07e73149ae3ad11f1434706706609aa7`.

- Change: Merge pull request #259 from arnavam/feat/da-services-visits
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@1ed9f5c0b063](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/1ed9f5c0b0633f93b8d740f6649beab4b5a0469c)
- Changes since 0.0.1-develop.127: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/4a16d21978c059c771314b01485ddab6e173592f...1ed9f5c0b0633f93b8d740f6649beab4b5a0469c

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.128.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.127

<!-- source-commit: 4a16d21978c059c771314b01485ddab6e173592f version: 0.0.1-develop.127 -->
Published 2026-12-24. Archive SHA-256 `7f567f1ae9030ec80c455417b36078af8450dea231b25085bc43921a70eadbef`.

- Change: Merge pull request #264 from arnavam/fix/da-held-leads-username
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@4a16d21978c0](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/4a16d21978c059c771314b01485ddab6e173592f)
- Changes since 0.0.1-develop.124: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/0efb82da19385b32f22f90cee8233b094b0e9d16...4a16d21978c059c771314b01485ddab6e173592f

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.127.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.124

<!-- source-commit: 0efb82da19385b32f22f90cee8233b094b0e9d16 version: 0.0.1-develop.124 -->
Published 2026-12-23. Archive SHA-256 `e2b9f2638de853b76e011b3eaea8125d6ab23bfc68b8167e2c34fdc96ad3ab95`.

- Change: Merge pull request #260 from arnavam/refactor/remove-local-bank-staff
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@0efb82da1938](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/0efb82da19385b32f22f90cee8233b094b0e9d16)
- Changes since 0.0.1-develop.122: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/80cf2e2d0aaa68910a9bad54d056d06ac3254ac9...0efb82da19385b32f22f90cee8233b094b0e9d16

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.124.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.122

<!-- source-commit: 80cf2e2d0aaa68910a9bad54d056d06ac3254ac9 version: 0.0.1-develop.122 -->
Published 2026-12-23. Archive SHA-256 `3469762d5daa2badfe6d226a5e3a9d1b3decbab5c70605211a3074c73135791b`.

- Change: Merge pull request #257 from arnavam/feat/lead-freeze-and-app-mismatch
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@80cf2e2d0aaa](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/80cf2e2d0aaa68910a9bad54d056d06ac3254ac9)
- Changes since 0.0.1-develop.108: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/bdb40066e6bec783dcdba1014b2d27cd43bea744...80cf2e2d0aaa68910a9bad54d056d06ac3254ac9

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.122.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.108

<!-- source-commit: bdb40066e6bec783dcdba1014b2d27cd43bea744 version: 0.0.1-develop.108 -->
Published 2026-12-19. Archive SHA-256 `2b6b74de8445dc6050437df726099351316090c47ef2746767307fe6e7074134`.

- Change: Merge pull request #242 from arnavam/feat/dashboard-access-check
- Source: [Centre-for-Open-Societal-Systems/oan_a2c_service@bdb40066e6be](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/commit/bdb40066e6bec783dcdba1014b2d27cd43bea744)
- Changes since 0.0.1-develop.102: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c_service/compare/87723b752b27b1a4fe4ef7afa01f256da956a0bf...bdb40066e6bec783dcdba1014b2d27cd43bea744

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.108.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.102

<!-- source-commit: 87723b752b27b1a4fe4ef7afa01f256da956a0bf version: 0.0.1-develop.102 -->
Published 2026-12-15. Archive SHA-256 `a1d9495177f8031ac8cda027fcaec962a39714a9ba1d6f9003ba4941b5289b16`.

- Change: Merge pull request #231 from dhruvbhatt701/fix/A2C-562-farmer-save-draft
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@87723b752b27](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/87723b752b27b1a4fe4ef7afa01f256da956a0bf)
- Changes since 0.0.1-develop.101: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/881a623bb5169b36a3a6bf66460a9bdb798ca82c...87723b752b27b1a4fe4ef7afa01f256da956a0bf

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.102.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.101

<!-- source-commit: 881a623bb5169b36a3a6bf66460a9bdb798ca82c version: 0.0.1-develop.101 -->
Published 2026-12-15. Archive SHA-256 `a869112c9d3783a68916c37701d1e8e607dbacb562d7e48f94ab2f483395941d`.

- Change: Merge pull request #230 from arnavam/feat/da-kebele-warning
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@881a623bb516](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/881a623bb5169b36a3a6bf66460a9bdb798ca82c)
- Changes since 0.0.1-develop.99: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/d1d98d84db1a9a6947c6ba08ee6afe75242c3e01...881a623bb5169b36a3a6bf66460a9bdb798ca82c

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.101.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.99

<!-- source-commit: d1d98d84db1a9a6947c6ba08ee6afe75242c3e01 version: 0.0.1-develop.99 -->
Published 2026-12-14. Archive SHA-256 `eeca6ba58095b26b411797b95330068a93248925dcdbe566bb8d3d051afa49db`.

- Change: Merge pull request #212 from arnavam/feat/api-doc-openapi-migration
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@d1d98d84db1a](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/d1d98d84db1a9a6947c6ba08ee6afe75242c3e01)
- Changes since 0.0.1-develop.97: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/edacb5dd3f6072236bb9c8004d40f8934a6d9353...d1d98d84db1a9a6947c6ba08ee6afe75242c3e01

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.99.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.97

<!-- source-commit: edacb5dd3f6072236bb9c8004d40f8934a6d9353 version: 0.0.1-develop.97 -->
Published 2026-12-14. Archive SHA-256 `41dbe8a0c092f5f449b51fa3bdf8799b1473bc4241f1812e74940dff5df771ca`.

- Change: Merge pull request #225 from dhruvbhatt701/fix/A2C-610-mask-fayda-id-for-da
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@edacb5dd3f60](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/edacb5dd3f6072236bb9c8004d40f8934a6d9353)
- Changes since 0.0.1-develop.94: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/1b8e4b8cf952b7e5f66d8f1b129d942e3a3080d8...edacb5dd3f6072236bb9c8004d40f8934a6d9353

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.97.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.94

<!-- source-commit: 1b8e4b8cf952b7e5f66d8f1b129d942e3a3080d8 version: 0.0.1-develop.94 -->
Published 2026-12-11. Archive SHA-256 `360eaf062edb5a5f3b1d0a443d241d76d6edfd6db62335ed0c6c11486f0b6d71`.

- Change: Merge pull request #224 from dhruvbhatt701/fix/A2C-605-status-hierarchy
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@1b8e4b8cf952](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/1b8e4b8cf952b7e5f66d8f1b129d942e3a3080d8)
- Changes since 0.0.1-develop.93: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/7f47c108b1b276680fe9847c4286681a537d3dd5...1b8e4b8cf952b7e5f66d8f1b129d942e3a3080d8

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.94.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.93

<!-- source-commit: 7f47c108b1b276680fe9847c4286681a537d3dd5 version: 0.0.1-develop.93 -->
Published 2026-12-11. Archive SHA-256 `028c4452ffea8ade731103d600d21ec380949ae6fabf4a47479a266b2f028579`.

- Change: Merge pull request #220 from dhruvbhatt701/fix/A2C-604-blank-max-interest-rate
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@7f47c108b1b2](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/7f47c108b1b276680fe9847c4286681a537d3dd5)
- Changes since 0.0.1-develop.90: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/dc8488416b6491258003294bf468baad7fb63fd1...7f47c108b1b276680fe9847c4286681a537d3dd5

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.93.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.90

<!-- source-commit: dc8488416b6491258003294bf468baad7fb63fd1 version: 0.0.1-develop.90 -->
Published 2026-12-10. Archive SHA-256 `3ddf1fadfe9f74cc478cef0ab44bf0b0cbc9a93b4cba5fdf239a84f5b0d9d0ca`.

- Change: Merge pull request #216 from dhruvbhatt701/fix/A2C-603-admin-edit-pending-product
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@dc8488416b64](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/dc8488416b6491258003294bf468baad7fb63fd1)
- Changes since 0.0.1-develop.88: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/027a697c20e588eef59d69deeb1a932d0238121c...dc8488416b6491258003294bf468baad7fb63fd1

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.90.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.88

<!-- source-commit: 027a697c20e588eef59d69deeb1a932d0238121c version: 0.0.1-develop.88 -->
Published 2026-12-10. Archive SHA-256 `41fc4b5feef1b23fedc1ef3c99db94fc4d4f09445c11a410591e56c8c93694e6`.

- Change: Merge pull request #210 from arnavam/fix/trim-additional-info-fields
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@027a697c20e5](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/027a697c20e588eef59d69deeb1a932d0238121c)
- Changes since 0.0.1-develop.87: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/c42462a12a895287014f56864b404ac2f0405cc8...027a697c20e588eef59d69deeb1a932d0238121c

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.88.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.87

<!-- source-commit: c42462a12a895287014f56864b404ac2f0405cc8 version: 0.0.1-develop.87 -->
Published 2026-12-10. Archive SHA-256 `5c5dd9e5e13d6653c3e0cbb512ee7d2c19e2d0b2976f0faa2c039697de110824`.

- Change: Merge pull request #211 from dhruvbhatt701/fix/A2C-597-tin-digits
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@c42462a12a89](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/c42462a12a895287014f56864b404ac2f0405cc8)
- Changes since 0.0.1-develop.86: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/293e652b8113fa61757d3066e52b1fb3c1118b05...c42462a12a895287014f56864b404ac2f0405cc8

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.87.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.86

<!-- source-commit: 293e652b8113fa61757d3066e52b1fb3c1118b05 version: 0.0.1-develop.86 -->
Published 2026-12-10. Archive SHA-256 `fae2c5463a90dc23b6af08b6735dd19981930850b08defac7435bb2022de8145`.

- Change: Merge pull request #209 from dhruvbhatt701/fix/A2C-596-postal-website-contact
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@293e652b8113](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/293e652b8113fa61757d3066e52b1fb3c1118b05)
- Changes since 0.0.1-develop.85: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/9085c03f7c181f02c4ff631dff6ad2fe8018611c...293e652b8113fa61757d3066e52b1fb3c1118b05

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.86.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.85

<!-- source-commit: 9085c03f7c181f02c4ff631dff6ad2fe8018611c version: 0.0.1-develop.85 -->
Published 2026-12-10. Archive SHA-256 `b88cda9f90dfa6e48837b6b4c3e9759d2ffdbeeb27957429e3a04f9460a05d4f`.

- Change: Merge pull request #208 from arnavam/feat/consent-selection-options
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@9085c03f7c18](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/9085c03f7c181f02c4ff631dff6ad2fe8018611c)
- Changes since 0.0.1-develop.84: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/46886267579cfc82520f72787754c6e78dd7cef1...9085c03f7c181f02c4ff631dff6ad2fe8018611c

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.85.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.84

<!-- source-commit: 46886267579cfc82520f72787754c6e78dd7cef1 version: 0.0.1-develop.84 -->
Published 2026-12-10. Archive SHA-256 `de1f5b6bb92fcea4947e45cc973d4069cd01e48cffc79b6e5b6589fd99cfb9d1`.

- Change: Merge pull request #207 from dhruvbhatt701/fix/A2C-595-org-field-lengths
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@46886267579c](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/46886267579cfc82520f72787754c6e78dd7cef1)
- Changes since 0.0.1-develop.83: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/eb8b9b84dfee798d942789def30c64532fb675bb...46886267579cfc82520f72787754c6e78dd7cef1

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.84.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.83

<!-- source-commit: eb8b9b84dfee798d942789def30c64532fb675bb version: 0.0.1-develop.83 -->
Published 2026-12-10. Archive SHA-256 `6667f2424285d88a087e4b6ae9cdc12ca7458e5790e52d3b44b60db231169241`.

- Change: Merge pull request #206 from dhruvbhatt701/fix/A2C-565-invite-agent-fields
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@eb8b9b84dfee](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/eb8b9b84dfee798d942789def30c64532fb675bb)
- Changes since 0.0.1-develop.81: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/17f7576eddb94fc51699afd0ea0cc78863852f6f...eb8b9b84dfee798d942789def30c64532fb675bb

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.83.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.81

<!-- source-commit: 17f7576eddb94fc51699afd0ea0cc78863852f6f version: 0.0.1-develop.81 -->
Published 2026-12-10. Archive SHA-256 `d91376b5428ae4b64e8e665105c4891f3ce0bacf053afebe2a83a0ebd595fa69`.

- Change: Merge pull request #205 from dhruvbhatt701/fix/A2C-564-kyc-upload-size-limit
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@17f7576eddb9](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/17f7576eddb94fc51699afd0ea0cc78863852f6f)
- Changes since 0.0.1-develop.77: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/89cca3a217ad642fd20d91c1d99eac38ab411928...17f7576eddb94fc51699afd0ea0cc78863852f6f

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.81.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.77

<!-- source-commit: 89cca3a217ad642fd20d91c1d99eac38ab411928 version: 0.0.1-develop.77 -->
Published 2026-12-09. Archive SHA-256 `72357726d6f14e3e953f155e1addc68ade3ffc12d7989e71d94b5e699d0a5b1c`.

- Change: Merge pull request #204 from dhruvbhatt701/fix/A2C-566-full-name-validation
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@89cca3a217ad](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/89cca3a217ad642fd20d91c1d99eac38ab411928)
- Changes since 0.0.1-develop.74: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/5a15c9ea133259ef49b5a1211de2ac1c26f82b68...89cca3a217ad642fd20d91c1d99eac38ab411928

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.77.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.74

<!-- source-commit: 5a15c9ea133259ef49b5a1211de2ac1c26f82b68 version: 0.0.1-develop.74 -->
Published 2026-12-09. Archive SHA-256 `7a42aae7a3bc1e2bd31227087498433a518991f35c2f1d9441b0a62f8257204d`.

- Change: Merge pull request #200 from dhruvbhatt701/fix/A2C-570-loan-product-required-fields
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@5a15c9ea1332](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/5a15c9ea133259ef49b5a1211de2ac1c26f82b68)
- Changes since 0.0.1-develop.72: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/27fc379f3d604c236e0e7175fc5347acc48e4b8d...5a15c9ea133259ef49b5a1211de2ac1c26f82b68

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.74.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.72

<!-- source-commit: 27fc379f3d604c236e0e7175fc5347acc48e4b8d version: 0.0.1-develop.72 -->
Published 2026-12-08. Archive SHA-256 `2a304c7e7d5e67a2e80633cbd045d0ef0021d5b3955b2bb0c9cac4ae9e71ecf0`.

- Change: Merge pull request #198 from dhruvbhatt701/fix/A2C-563-farmer-own-fayda-id
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@27fc379f3d60](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/27fc379f3d604c236e0e7175fc5347acc48e4b8d)
- Changes since 0.0.1-develop.69: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/bcfec99ee98cddd5d55a433e9efded9b0871844f...27fc379f3d604c236e0e7175fc5347acc48e4b8d

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.72.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.69

<!-- source-commit: bcfec99ee98cddd5d55a433e9efded9b0871844f version: 0.0.1-develop.69 -->
Published 2026-12-07. Archive SHA-256 `dc1ab328c18e31ef941093b27011f66b272c72ff7d2c33218a87b778321e08d0`.

- Change: Merge pull request #192 from dhruvbhatt701/fix/A2C-561-single-credit-info
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@bcfec99ee98c](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/bcfec99ee98cddd5d55a433e9efded9b0871844f)
- Changes since 0.0.1-develop.65: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/515cd0a804e6574fe6b6f6567d9e332ebfe80c29...bcfec99ee98cddd5d55a433e9efded9b0871844f

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.69.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.65

<!-- source-commit: 515cd0a804e6574fe6b6f6567d9e332ebfe80c29 version: 0.0.1-develop.65 -->
Published 2026-12-04. Archive SHA-256 `71da50274f61c0cfa9615361ddc5d17590fed845575f9901b9aedae19b5add66`.

- Change: Merge pull request #187 from arnavam/feat/loan-documents-in-full-profile
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@515cd0a804e6](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/515cd0a804e6574fe6b6f6567d9e332ebfe80c29)
- Changes since 0.0.1-develop.55: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/6732d94838b4763b20545e099bb693c7548f2c9a...515cd0a804e6574fe6b6f6567d9e332ebfe80c29

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.65.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.55

<!-- source-commit: 6732d94838b4763b20545e099bb693c7548f2c9a version: 0.0.1-develop.55 -->
Published 2026-11-30. Archive SHA-256 `407a08f6fe19c0516043763d1d366f93455c27b13db6b040d403371d7160ec11`.

- Change: Merge pull request #175 from arnavam/feat/bank-application-consent-details
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@6732d94838b4](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/6732d94838b4763b20545e099bb693c7548f2c9a)
- Changes since 0.0.1-develop.52: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/8d9565171a2056ea0123b7943c3483a0fd0c38f2...6732d94838b4763b20545e099bb693c7548f2c9a

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.55.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.52

<!-- source-commit: 8d9565171a2056ea0123b7943c3483a0fd0c38f2 version: 0.0.1-develop.52 -->
Published 2026-11-30. Archive SHA-256 `32c73380bdeefee397667a9247af4f6bc33771e2889b7238cc8cb11ece125aee`.

- Change: Merge pull request #172 from arnavam/feat/webhook-country-code
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@8d9565171a20](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/8d9565171a2056ea0123b7943c3483a0fd0c38f2)
- Changes since 0.0.1-develop.49: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/32722531be055189c9c1a9f6c967642213f6f52e...8d9565171a2056ea0123b7943c3483a0fd0c38f2

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.52.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.49

<!-- source-commit: 32722531be055189c9c1a9f6c967642213f6f52e version: 0.0.1-develop.49 -->
Published 2026-11-28. Archive SHA-256 `a2b1ba84da5fa8b0d61facd81bdff68ce5b7a8336a1d9c3dc294c535eb1fe008`.

- Change: Merge pull request #166 from arnavam/chore/open-partner-ip-allowlist-dev-staging
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@32722531be05](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/32722531be055189c9c1a9f6c967642213f6f52e)
- Changes since 0.0.1-develop.39: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/032ebd39577b3942637a44d1879064f6d68ce495...32722531be055189c9c1a9f6c967642213f6f52e

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.49.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.39

<!-- source-commit: 032ebd39577b3942637a44d1879064f6d68ce495 version: 0.0.1-develop.39 -->
Published 2026-11-24. Archive SHA-256 `4c7e95157d021c5e14118d4d27542711d300ba265fb7280aa4bb920d80d44ecd`.

- Change: Merge staging into develop (keep develop's tree) (#152)
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@032ebd39577b](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/032ebd39577b3942637a44d1879064f6d68ce495)
- Changes since 0.0.1-develop.27: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/f6bb735f0f0f93dc24c34fa50b8c35e6dab6f3c0...032ebd39577b3942637a44d1879064f6d68ce495

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.39.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.27

<!-- source-commit: f6bb735f0f0f93dc24c34fa50b8c35e6dab6f3c0 version: 0.0.1-develop.27 -->
Published 2026-11-15. Archive SHA-256 `0498565eb66e60a1119d4463ff89bd7fb81ec54ce7663bf8c1a919091d3b252c`.

- Change: Merge pull request #138 from arnavam/feat/frappe-desk-host
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@f6bb735f0f0f](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/f6bb735f0f0f93dc24c34fa50b8c35e6dab6f3c0)
- Changes since 0.0.1-develop.26: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/a5c55dc65fad64cb5a9deba03784dbba70fcfe20...f6bb735f0f0f93dc24c34fa50b8c35e6dab6f3c0

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.27.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.26

<!-- source-commit: a5c55dc65fad64cb5a9deba03784dbba70fcfe20 version: 0.0.1-develop.26 -->
Published 2026-11-15. Archive SHA-256 `d1cf9d14b6e5d3cd7cd6e0631be8d0c0005ffeb968fcaea5db4302db1d73e817`.

- Change: Merge pull request #137 from arnavam/feat/a2c-iam-gateway-routes
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@a5c55dc65fad](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/a5c55dc65fad64cb5a9deba03784dbba70fcfe20)
- Changes since 0.0.1-develop.25: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/3887b8bce3ebeb457007f35b9b414c0e66310056...a5c55dc65fad64cb5a9deba03784dbba70fcfe20

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.26.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.25

<!-- source-commit: 3887b8bce3ebeb457007f35b9b414c0e66310056 version: 0.0.1-develop.25 -->
Published 2026-11-14. Archive SHA-256 `eb0705203b38c2107208a237799bd5c1388def1cec74d1e792ef8bb933b797b8`.

- Change: Merge pull request #136 from arnavam/chore/gateway-wildcard-tls
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@3887b8bce3eb](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/3887b8bce3ebeb457007f35b9b414c0e66310056)
- Changes since 0.0.1-develop.24: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/ad5a842e1fbe24e263b975e10ca4efe7b2a65d3f...3887b8bce3ebeb457007f35b9b414c0e66310056

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.25.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.24

<!-- source-commit: ad5a842e1fbe24e263b975e10ca4efe7b2a65d3f version: 0.0.1-develop.24 -->
Published 2026-11-13. Archive SHA-256 `d56bb7b8dd030efaae682620026af58e7f3c0e73cc87cff6d99b71d389632fce`.

- Change: Merge pull request #135 from arnavam/fix/gateway-limit-count-no-group
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@ad5a842e1fbe](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/ad5a842e1fbe24e263b975e10ca4efe7b2a65d3f)
- Changes since 0.0.1-develop.23: https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/compare/f7744a10cbf66e2990c200fd4f62436cb6b1d3bc...ad5a842e1fbe24e263b975e10ca4efe7b2a65d3f

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.24.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

## 0.0.1-develop.23

<!-- source-commit: f7744a10cbf66e2990c200fd4f62436cb6b1d3bc version: 0.0.1-develop.23 -->
Published 2026-11-13. Archive SHA-256 `f25e821e0dd3530544405c6d334c9c276887c9ad2efa379dd1be86e4d7323583`.

- Change: Merge pull request #134 from arnavam/feat/publish-gateway-chart
- Source: [Centre-for-Open-Societal-Systems/oan_a2c@f7744a10cbf6](https://github.com/Centre-for-Open-Societal-Systems/oan_a2c/commit/f7744a10cbf66e2990c200fd4f62436cb6b1d3bc)

Return to this version:

```sh
helm upgrade a2c-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-a2c-gateway-0.0.1-develop.23.tgz -n a2c --reset-values -f helm/environments/dev/oan-a2c-gateway.yaml --wait --timeout 15m
```

