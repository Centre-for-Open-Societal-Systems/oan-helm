# oan-da-services: main history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.11-rc.1

<!-- source-commit: 9c2912e3c91935e9c34b487e11efbce16905ae04 version: 0.0.11-rc.1 -->
Published 2026-12-31. Archive SHA-256 `80d5450fd6682335ee0180630e755fd26bb84fc907a77ddef4544139e7bebe9f`.

- Change: Merge pull request #255 from arnavam/feat/charts-visits-iam-auth
- Source: [Centre-for-Open-Societal-Systems/oan_da_app_services@9c2912e3c919](https://github.com/Centre-for-Open-Societal-Systems/oan_da_app_services/commit/9c2912e3c91935e9c34b487e11efbce16905ae04)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-da-services/da-services:0.0.11-rc.1` |

Return to this version:

```sh
helm upgrade da-services https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/main/oan-da-services-0.0.11-rc.1.tgz -n da-app --reset-values -f helm/environments/uat/oan-da-services.yaml --wait --timeout 15m
```

