# oan-farmer-app-service: main history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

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

