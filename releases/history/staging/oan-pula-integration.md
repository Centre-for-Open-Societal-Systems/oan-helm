# oan-pula-integration: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-staging.3

<!-- source-commit: bd682d3b90b20d4f6b0902a47f55334b9eebacbc version: 0.1.0-staging.3 -->
Published 2026-12-17. Archive SHA-256 `2c5a07c17e174d0dbc96a63fab1c91c492f80499491127e0c937369660ba9fe8`.

- Change: Merge pull request #14 from pavanns/promote/develop-to-staging-13
- Source: [Centre-for-Open-Societal-Systems/oan-pula-integration@bd682d3b90b2](https://github.com/Centre-for-Open-Societal-Systems/oan-pula-integration/commit/bd682d3b90b20d4f6b0902a47f55334b9eebacbc)

| Values path | Image |
| --- | --- |
| `image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/pula-integration/mavuno-import-api:0.1.0-staging.3@sha256:80114c5bb03a13cbc0b5d8fe404ca4558b2e574f88914baace498db113f4acf2` |

Return to this version:

```sh
helm upgrade oan-pula-integration https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/oan-pula-integration-0.1.0-staging.3.tgz -n farmer-services --reset-values -f helm/environments/staging.yaml --wait --timeout 15m
```

