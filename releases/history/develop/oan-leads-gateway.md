# oan-leads-gateway: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.0-develop.11

<!-- source-commit: 3652ef5ea55904ab06359b2c50976f9961838487 version: 0.1.0-develop.11 -->
Published 2026-12-10. Archive SHA-256 `74241ffa1c4a12b5be201dc151d2f8ffb17381aec85736003983ee972f2c0334`.

- Change: Merge pull request #45 from pavanns/fix/staging-a2c-key-from-leads-ns
- Source: [Centre-for-Open-Societal-Systems/leads-api@3652ef5ea559](https://github.com/Centre-for-Open-Societal-Systems/leads-api/commit/3652ef5ea55904ab06359b2c50976f9961838487)
- Changes since 0.1.0-develop.10: https://github.com/Centre-for-Open-Societal-Systems/leads-api/compare/5ac5f87a7ffab731170a8f33312658aa873fb492...3652ef5ea55904ab06359b2c50976f9961838487

Return to this version:

```sh
helm upgrade leads-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-leads-gateway-0.1.0-develop.11.tgz -n leads --reset-values -f helm/environments/dev/oan-leads-gateway.yaml --wait --timeout 15m
```

## 0.1.0-develop.10

<!-- source-commit: 5ac5f87a7ffab731170a8f33312658aa873fb492 version: 0.1.0-develop.10 -->
Published 2026-12-08. Archive SHA-256 `989ee165c798d93feb40bebfb451363747749724fd7dafed640830e5d759abdf`.

- Change: Merge pull request #42 from pavanns/feat/publish-leads-gateway-chart
- Source: [Centre-for-Open-Societal-Systems/leads-api@5ac5f87a7ffa](https://github.com/Centre-for-Open-Societal-Systems/leads-api/commit/5ac5f87a7ffab731170a8f33312658aa873fb492)

Return to this version:

```sh
helm upgrade leads-gateway https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-leads-gateway-0.1.0-develop.10.tgz -n leads --reset-values -f helm/environments/dev/oan-leads-gateway.yaml --wait --timeout 15m
```

