# oan-farmer-app-service: main history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-rc.3

<!-- source-commit: f23114f2ed8fcd4fec9d9436592b3862a25731d2 version: 0.0.1-rc.3 -->
Published 2027-01-01. Archive SHA-256 `d3f0f4c7181a56d3ccd19a31955c42f5dcc93b544283b961365eb79c79a98a59`.

- Change: Merge pull request #38 from pavanns/ci/deploy-uat-from-main
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@f23114f2ed8f](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/f23114f2ed8fcd4fec9d9436592b3862a25731d2)
- Changes since 0.0.1-rc.2: https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/compare/786eff1cde0cbf77d28ab17266b5adf610a1f3c3...f23114f2ed8fcd4fec9d9436592b3862a25731d2

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-rc.3` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/main/oan-farmer-app-service-0.0.1-rc.3.tgz -n farmer-app --reset-values -f helm/environments/uat/oan-farmer-app-service.yaml --wait --timeout 15m
```

## 0.0.1-rc.2

<!-- source-commit: 786eff1cde0cbf77d28ab17266b5adf610a1f3c3 version: 0.0.1-rc.2 -->
Published 2026-12-30. Archive SHA-256 `6e11cf2d258b6430a6606d952e252beaba1005e6c253f431597f476a97786975`.

- Change: Merge pull request #35 from pavanns/fix/frappe-clear-cache-pull-secret
- Source: [Centre-for-Open-Societal-Systems/oan_farmer_app_service@786eff1cde0c](https://github.com/Centre-for-Open-Societal-Systems/oan_farmer_app_service/commit/786eff1cde0cbf77d28ab17266b5adf610a1f3c3)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-farmer-app-service/farmer-app-service:0.0.1-rc.2` |

Return to this version:

```sh
helm upgrade farmer-app https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/main/oan-farmer-app-service-0.0.1-rc.2.tgz -n farmer-app --reset-values -f helm/environments/uat/oan-farmer-app-service.yaml --wait --timeout 15m
```

