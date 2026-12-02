# oan-campaigns-ui: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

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

