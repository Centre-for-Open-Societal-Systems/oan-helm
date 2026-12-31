# oan-da-app-ui: main history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-rc.14

<!-- source-commit: fcfbf0dfd3b3c0d376eda03a09158d6634950331 version: 0.0.1-rc.14 -->
Published 2026-12-31. Archive SHA-256 `a573d6741e21d2f38d765a06396d11a92423d3fd8fb4241f354ede8e153aba68`.

- Change: Merge pull request #211 from Centre-for-Open-Societal-Systems/develop
- Source: [Centre-for-Open-Societal-Systems/oan_da_app_ui@fcfbf0dfd3b3](https://github.com/Centre-for-Open-Societal-Systems/oan_da_app_ui/commit/fcfbf0dfd3b3c0d376eda03a09158d6634950331)

| Values path | Image |
| --- | --- |
| `ui.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-da-app-ui/da-app-ui:0.0.1-rc.14` |

Return to this version:

```sh
helm upgrade da-app-ui https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/main/oan-da-app-ui-0.0.1-rc.14.tgz -n da-app --reset-values -f helm/environments/uat/oan-da-app-ui.yaml --wait --timeout 15m
```

