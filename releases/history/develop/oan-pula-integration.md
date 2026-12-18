# oan-pula-integration: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-develop.9

<!-- source-commit: cf1e8b288ffe07d0aaa331ac70baa2c9699ed0e0 version: 0.1.0-develop.9 -->
Published 2026-12-18. Archive SHA-256 `77963d24ef7e075786a44cb9bc0cff917d5d7ca61cbcfe7ec59f391fa910576e`.

- Change: Merge pull request #12 from Rediet-Ferew/fix/registry-form-fields
- Source: [Centre-for-Open-Societal-Systems/oan-pula-integration@cf1e8b288ffe](https://github.com/Centre-for-Open-Societal-Systems/oan-pula-integration/commit/cf1e8b288ffe07d0aaa331ac70baa2c9699ed0e0)
- Changes since 0.1.0-develop.8: https://github.com/Centre-for-Open-Societal-Systems/oan-pula-integration/compare/3ad6c344710f52adf1636a2fb7f97996910e2171...cf1e8b288ffe07d0aaa331ac70baa2c9699ed0e0

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/pula-integration/mavuno-import-api:0.1.0-develop.9@sha256:3235a5e95bdb9b5a1de9f883b3a41bd34e7f3903f4ff641563a0aec64e9e617c` |

Return to this version:

```sh
helm upgrade oan-pula-integration https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-pula-integration-0.1.0-develop.9.tgz -n farmer-services --reset-values -f helm/environments/dev.yaml --wait --timeout 15m
```

## 0.1.0-develop.8

<!-- source-commit: 3ad6c344710f52adf1636a2fb7f97996910e2171 version: 0.1.0-develop.8 -->
Published 2026-12-17. Archive SHA-256 `f2e0225c13737a84c6fa29fedb871b19f9b6e7c264b42c4e4f56a1e9e8583b1a`.

- Change: Merge pull request #13 from pavanns/ci/publish-chart-channels
- Source: [Centre-for-Open-Societal-Systems/oan-pula-integration@3ad6c344710f](https://github.com/Centre-for-Open-Societal-Systems/oan-pula-integration/commit/3ad6c344710f52adf1636a2fb7f97996910e2171)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/pula-integration/mavuno-import-api:0.1.0-develop.8@sha256:f0f486050f4999492f229775b9ff28517bef8d00ce599ef7c67bc3844b7850be` |

Return to this version:

```sh
helm upgrade oan-pula-integration https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-pula-integration-0.1.0-develop.8.tgz -n farmer-services --reset-values -f helm/environments/dev.yaml --wait --timeout 15m
```

