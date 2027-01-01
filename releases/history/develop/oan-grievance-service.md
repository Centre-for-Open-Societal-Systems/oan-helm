# oan-grievance-service: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.0.1-develop.182

<!-- source-commit: 68c4782f84952d2312ca27e7b18a671361d49271 version: 0.0.1-develop.182 -->
Published 2027-01-01. Archive SHA-256 `4f50ec533c82c147f321ec641fcf784360db83b0b68b812967c8eff229df4b51`.

- Change: Add the Promote button (#246)
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@68c4782f8495](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/68c4782f84952d2312ca27e7b18a671361d49271)
- Changes since 0.0.1-develop.181: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1764613f477adcbcb0aa38f20ece1f223cf4546d...68c4782f84952d2312ca27e7b18a671361d49271

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.182` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.182.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.181

<!-- source-commit: 1764613f477adcbcb0aa38f20ece1f223cf4546d version: 0.0.1-develop.181 -->
Published 2026-12-28. Archive SHA-256 `d334c74cee5105a0d268e180185f7b496ab481564a83f273044256fb0e9cdfd1`.

- Change: Merge pull request #242 from arnavam/feat/duplicate-reference-id
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1764613f477a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1764613f477adcbcb0aa38f20ece1f223cf4546d)
- Changes since 0.0.1-develop.180: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1b18e0c7ea6e022850c434ea9fccebb688099a59...1764613f477adcbcb0aa38f20ece1f223cf4546d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.181` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.181.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.180

<!-- source-commit: 1b18e0c7ea6e022850c434ea9fccebb688099a59 version: 0.0.1-develop.180 -->
Published 2026-12-27. Archive SHA-256 `f0817094a79bc1d6a0fb73b3c82cca1bef9685bc86d43efd88b7e1f9e10bcf8c`.

- Change: Merge pull request #239 from arnavam/fix/submitter-reassignment-notifications
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1b18e0c7ea6e](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1b18e0c7ea6e022850c434ea9fccebb688099a59)
- Changes since 0.0.1-develop.179: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/7932a31fa0a92d614dd1d10e9aea5b842fa4050c...1b18e0c7ea6e022850c434ea9fccebb688099a59

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.180` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.180.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.179

<!-- source-commit: 7932a31fa0a92d614dd1d10e9aea5b842fa4050c version: 0.0.1-develop.179 -->
Published 2026-12-27. Archive SHA-256 `01843aa6c1c7b580ecdca95296508984f94653f12e251c3bb3260daf315aa99b`.

- Change: Merge pull request #238 from arnavam/refactor/remove-delete-attachment-api
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@7932a31fa0a9](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/7932a31fa0a92d614dd1d10e9aea5b842fa4050c)
- Changes since 0.0.1-develop.178: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/ca7160dc51dca645769724602ffc2504edf40619...7932a31fa0a92d614dd1d10e9aea5b842fa4050c

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.179` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.179.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.178

<!-- source-commit: ca7160dc51dca645769724602ffc2504edf40619 version: 0.0.1-develop.178 -->
Published 2026-12-27. Archive SHA-256 `cb9c87f9cda2250960dbbf0f479b50553bd6d94eed426210db177ff9820cd331`.

- Change: Merge pull request #236 from arnavam/fix/hide-internal-files-by-id
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@ca7160dc51dc](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/ca7160dc51dca645769724602ffc2504edf40619)
- Changes since 0.0.1-develop.177: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/ca7160dc51dca645769724602ffc2504edf40619...ca7160dc51dca645769724602ffc2504edf40619

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.178` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.178.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.177

<!-- source-commit: ca7160dc51dca645769724602ffc2504edf40619 version: 0.0.1-develop.177 -->
Published 2026-12-27. Archive SHA-256 `d69ec262535f3a5c924147421f2883bf70110041efd411bede7b53775c8d836c`.

- Change: Merge pull request #236 from arnavam/fix/hide-internal-files-by-id
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@ca7160dc51dc](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/ca7160dc51dca645769724602ffc2504edf40619)
- Changes since 0.0.1-develop.176: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/611b60a5768ef8142c90021ecad16490f0b3fb67...ca7160dc51dca645769724602ffc2504edf40619

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.177` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.177.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.176

<!-- source-commit: 611b60a5768ef8142c90021ecad16490f0b3fb67 version: 0.0.1-develop.176 -->
Published 2026-12-27. Archive SHA-256 `d3cdb9329463a274880746710a8bd4ecf07b559718193cea60b220084966c53d`.

- Change: Merge pull request #234 from arnavam/fix/hide-internal-attachments
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@611b60a5768e](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/611b60a5768ef8142c90021ecad16490f0b3fb67)
- Changes since 0.0.1-develop.175: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/9b7d6cb1a13fb2c19f4baa629a781899cdefbadd...611b60a5768ef8142c90021ecad16490f0b3fb67

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.176` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.176.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.175

<!-- source-commit: 9b7d6cb1a13fb2c19f4baa629a781899cdefbadd version: 0.0.1-develop.175 -->
Published 2026-12-27. Archive SHA-256 `8f7c372b36045f782167a2698ec71d9dca913bde3246cb7c38d6ab18c4381e73`.

- Change: Merge pull request #233 from arnavam/feat/reattach-same-file
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@9b7d6cb1a13f](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/9b7d6cb1a13fb2c19f4baa629a781899cdefbadd)
- Changes since 0.0.1-develop.174: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471...9b7d6cb1a13fb2c19f4baa629a781899cdefbadd

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.175` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.175.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.174

<!-- source-commit: 9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471 version: 0.0.1-develop.174 -->
Published 2026-12-27. Archive SHA-256 `78d3f5b661526b92b19dd07baa63d1fe4d21ef3a28532a4c0e9500217727695c`.

- Change: Merge pull request #231 from arnavam/feat/officer-desk-capability
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@9bb1dfb7b4bb](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471)
- Changes since 0.0.1-develop.173: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/69f3e87ba3c0dfa75a05eaf9aa8bfcfed075b654...9bb1dfb7b4bbeafc47168d5cbfd16e2c0e81b471

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.174` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.174.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.173

<!-- source-commit: 69f3e87ba3c0dfa75a05eaf9aa8bfcfed075b654 version: 0.0.1-develop.173 -->
Published 2026-12-27. Archive SHA-256 `c42c935f7f35e214a1b4b244a9b5b738a26abe429106cc877233560560dc9013`.

- Change: Merge pull request #230 from arnavam/fix/routing-conflict-and-reassign-status
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@69f3e87ba3c0](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/69f3e87ba3c0dfa75a05eaf9aa8bfcfed075b654)
- Changes since 0.0.1-develop.172: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/e44c0f5c7b672bf0f33b8c0590e99e4f91a3b0f0...69f3e87ba3c0dfa75a05eaf9aa8bfcfed075b654

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.173` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.173.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.172

<!-- source-commit: e44c0f5c7b672bf0f33b8c0590e99e4f91a3b0f0 version: 0.0.1-develop.172 -->
Published 2026-12-27. Archive SHA-256 `03f886920a239369604351624aea0aa0f66524237f9cd3004be5412740f6789f`.

- Change: Merge pull request #227 from arnavam/chore/drop-login-user-type
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@e44c0f5c7b67](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/e44c0f5c7b672bf0f33b8c0590e99e4f91a3b0f0)
- Changes since 0.0.1-develop.171: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/c01ac1a6ce7fee09033beb65c6996d82cead0f27...e44c0f5c7b672bf0f33b8c0590e99e4f91a3b0f0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.172` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.172.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.171

<!-- source-commit: c01ac1a6ce7fee09033beb65c6996d82cead0f27 version: 0.0.1-develop.171 -->
Published 2026-12-26. Archive SHA-256 `ae19890db28471814b16265a38d2204908d81f887bfc52e95b7bd445159f5c81`.

- Change: Merge pull request #229 from arnavam/fix/same-file-twice-message
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@c01ac1a6ce7f](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/c01ac1a6ce7fee09033beb65c6996d82cead0f27)
- Changes since 0.0.1-develop.170: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/53323246e27a3c046adef63dcf815c501edc72c4...c01ac1a6ce7fee09033beb65c6996d82cead0f27

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.171` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.171.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.170

<!-- source-commit: 53323246e27a3c046adef63dcf815c501edc72c4 version: 0.0.1-develop.170 -->
Published 2026-12-26. Archive SHA-256 `5a62368e7407bedb5ac8e197e227e41b1fc20bf0221172148e09b80f8a69289d`.

- Change: Merge pull request #228 from arnavam/fix/submitter-move-own-case
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@53323246e27a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/53323246e27a3c046adef63dcf815c501edc72c4)
- Changes since 0.0.1-develop.169: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/3826a87d6365d6ce051e9842e5510a809158a9a8...53323246e27a3c046adef63dcf815c501edc72c4

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.170` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.170.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.169

<!-- source-commit: 3826a87d6365d6ce051e9842e5510a809158a9a8 version: 0.0.1-develop.169 -->
Published 2026-12-26. Archive SHA-256 `2f748819f0f6bc64c82494d01c862cc5e5203af679720703d2cd45999e002171`.

- Change: Merge pull request #226 from arnavam/fix/integration-admin-perm-race
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@3826a87d6365](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/3826a87d6365d6ce051e9842e5510a809158a9a8)
- Changes since 0.0.1-develop.168: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/2a991faf9a66c86999ca073f48e8746ea8d93ba8...3826a87d6365d6ce051e9842e5510a809158a9a8

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.169` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.169.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.168

<!-- source-commit: 2a991faf9a66c86999ca073f48e8746ea8d93ba8 version: 0.0.1-develop.168 -->
Published 2026-12-26. Archive SHA-256 `d417d0aa333c38323802e3bebb0f5d03dc1c76c51021d54c76a6b57abdac4ccf`.

- Change: Merge pull request #225 from arnavam/fix/officer-candidates-rate-limit
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@2a991faf9a66](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/2a991faf9a66c86999ca073f48e8746ea8d93ba8)
- Changes since 0.0.1-develop.167: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0e54ee28ea924619b64b5a9668816d606bc4a337...2a991faf9a66c86999ca073f48e8746ea8d93ba8

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.168` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.168.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.167

<!-- source-commit: 0e54ee28ea924619b64b5a9668816d606bc4a337 version: 0.0.1-develop.167 -->
Published 2026-12-26. Archive SHA-256 `1ac767a3557b4ef3b8503b4fd29c2911aeabd33243913c490f5f450cd8809c0b`.

- Change: Merge pull request #223 from arnavam/fix/frappe-service-no-xtrace
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0e54ee28ea92](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0e54ee28ea924619b64b5a9668816d606bc4a337)
- Changes since 0.0.1-develop.166: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4d38efe0a29779a5842c2de0d52705040d59c2e5...0e54ee28ea924619b64b5a9668816d606bc4a337

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.167` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.167.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.166

<!-- source-commit: 4d38efe0a29779a5842c2de0d52705040d59c2e5 version: 0.0.1-develop.166 -->
Published 2026-12-26. Archive SHA-256 `af066f998edf6de94fdd121ee08f28086e70323a9d6b989c3d4b40107067afcb`.

- Change: Merge pull request #222 from arnavam/fix/stg-549-reassign-officer-list
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4d38efe0a297](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4d38efe0a29779a5842c2de0d52705040d59c2e5)
- Changes since 0.0.1-develop.165: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/65b82fd8112bf1d04b4259d087ae260d0a0a82bb...4d38efe0a29779a5842c2de0d52705040d59c2e5

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.166` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.166.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.165

<!-- source-commit: 65b82fd8112bf1d04b4259d087ae260d0a0a82bb version: 0.0.1-develop.165 -->
Published 2026-12-26. Archive SHA-256 `8e20ade6a9f5e6c60b9903277a8e4ac91cbdd0caa8de3e86d493975c90026369`.

- Change: Merge pull request #220 from arnavam/feat/user-type-view
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@65b82fd8112b](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/65b82fd8112bf1d04b4259d087ae260d0a0a82bb)
- Changes since 0.0.1-develop.164: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/16dc92c915805fc8c8ab422ea9a702c27d022fcd...65b82fd8112bf1d04b4259d087ae260d0a0a82bb

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.165` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.165.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.164

<!-- source-commit: 16dc92c915805fc8c8ab422ea9a702c27d022fcd version: 0.0.1-develop.164 -->
Published 2026-12-26. Archive SHA-256 `e65f6adca6d98ebd8038479a24385d0c75654d6db10a7895840ab12785602edc`.

- Change: Merge pull request #216 from arnavam/feat/da-lower-level-self-resolution
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@16dc92c91580](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/16dc92c915805fc8c8ab422ea9a702c27d022fcd)
- Changes since 0.0.1-develop.163: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1eae9f1c281924108265060a6bcadd0afec8eaa9...16dc92c915805fc8c8ab422ea9a702c27d022fcd

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.164` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.164.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.163

<!-- source-commit: 1eae9f1c281924108265060a6bcadd0afec8eaa9 version: 0.0.1-develop.163 -->
Published 2026-12-26. Archive SHA-256 `71c2b3291daea4bd8877be7473189b4470ef455128eb3c320564a83cf6ddd0f4`.

- Change: Merge pull request #218 from arnavam/chore/qa-seed-off
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1eae9f1c2819](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1eae9f1c281924108265060a6bcadd0afec8eaa9)
- Changes since 0.0.1-develop.162: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/e65917a78c6ef5372189b0c933acf439b8068dd3...1eae9f1c281924108265060a6bcadd0afec8eaa9

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.163` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.163.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.162

<!-- source-commit: e65917a78c6ef5372189b0c933acf439b8068dd3 version: 0.0.1-develop.162 -->
Published 2026-12-25. Archive SHA-256 `76c76877f98e20f0ea416001e32cfe7ec012a66dda9c622dec485e4f68484dc1`.

- Change: Merge pull request #215 from arnavam/feat/skip-duplicate-check-voice
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@e65917a78c6e](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/e65917a78c6ef5372189b0c933acf439b8068dd3)
- Changes since 0.0.1-develop.161: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/c8f58ea7c5e5ebbef4176ec2e60f94f1bc98511a...e65917a78c6ef5372189b0c933acf439b8068dd3

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.162` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.162.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.161

<!-- source-commit: c8f58ea7c5e5ebbef4176ec2e60f94f1bc98511a version: 0.0.1-develop.161 -->
Published 2026-12-25. Archive SHA-256 `1498c50512f514f90af5991078509c164f840bbc41b5339f50f3835d6252bf8c`.

- Change: Merge pull request #210 from arnavam/feat/officer-keycloak-prefill
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@c8f58ea7c5e5](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/c8f58ea7c5e5ebbef4176ec2e60f94f1bc98511a)
- Changes since 0.0.1-develop.160: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/e495a7296ba66236039532ef2b1ecb2098532a55...c8f58ea7c5e5ebbef4176ec2e60f94f1bc98511a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.161` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.161.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.160

<!-- source-commit: e495a7296ba66236039532ef2b1ecb2098532a55 version: 0.0.1-develop.160 -->
Published 2026-12-25. Archive SHA-256 `da26d57788d831837f6980143d4c66070159e9b35a50b87b90312e33d9cc61b4`.

- Change: Merge pull request #212 from arnavam/fix/stg-549-officer-list
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@e495a7296ba6](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/e495a7296ba66236039532ef2b1ecb2098532a55)
- Changes since 0.0.1-develop.159: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/3280f586c8f52082621a838b58657eea8476e845...e495a7296ba66236039532ef2b1ecb2098532a55

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.160` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.160.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.159

<!-- source-commit: 3280f586c8f52082621a838b58657eea8476e845 version: 0.0.1-develop.159 -->
Published 2026-12-25. Archive SHA-256 `cefa31ab3c73d06b309c0720bdbf45a4bf0ec48dde7162f6d792a3abb2dca64d`.

- Change: Merge pull request #213 from arnavam/fix/seed-area-match-by-code
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@3280f586c8f5](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/3280f586c8f52082621a838b58657eea8476e845)
- Changes since 0.0.1-develop.158: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/8dea5f8b55d4fc034dff20bbd73cf96cdb8e63a5...3280f586c8f52082621a838b58657eea8476e845

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.159` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.159.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.158

<!-- source-commit: 8dea5f8b55d4fc034dff20bbd73cf96cdb8e63a5 version: 0.0.1-develop.158 -->
Published 2026-12-25. Archive SHA-256 `0969d5057b1bb7ba634ca08d2ed089321b9fc502eb745e4e5038886e226c0ed9`.

- Change: Merge pull request #211 from arnavam/fix/evidence-upload-limits
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@8dea5f8b55d4](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/8dea5f8b55d4fc034dff20bbd73cf96cdb8e63a5)
- Changes since 0.0.1-develop.157: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/d8a7d2dcb83a7cdec99955a29b220143df61f90a...8dea5f8b55d4fc034dff20bbd73cf96cdb8e63a5

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.158` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.158.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.157

<!-- source-commit: d8a7d2dcb83a7cdec99955a29b220143df61f90a version: 0.0.1-develop.157 -->
Published 2026-12-25. Archive SHA-256 `676c29b9da5085361071a90a93789aff14fc8d8e158d7c4e7a71d57c4d93a0c0`.

- Change: Merge pull request #207 from arnavam/feat/integration-admin
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@d8a7d2dcb83a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/d8a7d2dcb83a7cdec99955a29b220143df61f90a)
- Changes since 0.0.1-develop.156: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/e060aff547c4c1260ecd8f4105a9b386a738c897...d8a7d2dcb83a7cdec99955a29b220143df61f90a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.157` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.157.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.156

<!-- source-commit: e060aff547c4c1260ecd8f4105a9b386a738c897 version: 0.0.1-develop.156 -->
Published 2026-12-25. Archive SHA-256 `2f8b4fe3ec97d3d5db5b803319b6e709fbeca2d89a64128494126279ad93e04f`.

- Change: Merge pull request #206 from arnavam/fix/apisix-delegated-users
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@e060aff547c4](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/e060aff547c4c1260ecd8f4105a9b386a738c897)
- Changes since 0.0.1-develop.155: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4986a02e6fcfb7b03bcaaee01afe8db19b372721...e060aff547c4c1260ecd8f4105a9b386a738c897

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.156` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.156.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.155

<!-- source-commit: 4986a02e6fcfb7b03bcaaee01afe8db19b372721 version: 0.0.1-develop.155 -->
Published 2026-12-25. Archive SHA-256 `5ed7a415c774882c689adfaed70f1a0a880e8b043dc0f85f64dc7bb946a2dcd2`.

- Change: Merge pull request #204 from arnavam/fix/reassign-one-level-up
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4986a02e6fcf](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4986a02e6fcfb7b03bcaaee01afe8db19b372721)
- Changes since 0.0.1-develop.154: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0a488db0c6fbcee6db03d18e508a676a4c585bc6...4986a02e6fcfb7b03bcaaee01afe8db19b372721

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.155` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.155.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.154

<!-- source-commit: 0a488db0c6fbcee6db03d18e508a676a4c585bc6 version: 0.0.1-develop.154 -->
Published 2026-12-18. Archive SHA-256 `94d13cb621e3bd7c27af8e14b5ef22da1eab2cf72ada28cf3b354e892bee58d4`.

- Change: Merge pull request #201 from arnavam/ci/migrate-to-app-chart
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0a488db0c6fb](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0a488db0c6fbcee6db03d18e508a676a4c585bc6)
- Changes since 0.0.1-develop.153: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/7bec3e9c3c08232e94d1075694806b07ecb9f1cc...0a488db0c6fbcee6db03d18e508a676a4c585bc6

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.154` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.154.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.153

<!-- source-commit: 7bec3e9c3c08232e94d1075694806b07ecb9f1cc version: 0.0.1-develop.153 -->
Published 2026-12-17. Archive SHA-256 `b17ac3ccdbee3c28aba104ee577c0ead63d039e07b3f98f65535229169c1315c`.

- Change: Merge pull request #198 from arnavam/fix/socketio-webserver-config
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@7bec3e9c3c08](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/7bec3e9c3c08232e94d1075694806b07ecb9f1cc)
- Changes since 0.0.1-develop.149: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/6ced27b04346cfe3a2aceca5a128e2c9e8861902...7bec3e9c3c08232e94d1075694806b07ecb9f1cc

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.153` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.153.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.149

<!-- source-commit: 6ced27b04346cfe3a2aceca5a128e2c9e8861902 version: 0.0.1-develop.149 -->
Published 2026-12-16. Archive SHA-256 `83f3867efe6ff52d5ec86d8d9087388d8c7c67310cbe0d2cf55bf78628d54602`.

- Change: Merge pull request #194 from arnavam/fix/ivr-skip-jurisdiction-check
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@6ced27b04346](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/6ced27b04346cfe3a2aceca5a128e2c9e8861902)
- Changes since 0.0.1-develop.148: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/ffabeddd9c718b455cc15d207663c4f72f1be02a...6ced27b04346cfe3a2aceca5a128e2c9e8861902

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.149` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.149.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.148

<!-- source-commit: ffabeddd9c718b455cc15d207663c4f72f1be02a version: 0.0.1-develop.148 -->
Published 2026-12-15. Archive SHA-256 `5c2cd56a66d539e0290101c67f5bb8ccc0d421db7e4564ae74a03cbf61e527ca`.

- Change: Merge pull request #193 from dhruvbhatt701/feature/STG-540-charts-da-registry-scope
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@ffabeddd9c71](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/ffabeddd9c718b455cc15d207663c4f72f1be02a)
- Changes since 0.0.1-develop.147: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4767f546602f0f6bea81b62cc627bd5023ae9690...ffabeddd9c718b455cc15d207663c4f72f1be02a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.148` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.148.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.147

<!-- source-commit: 4767f546602f0f6bea81b62cc627bd5023ae9690 version: 0.0.1-develop.147 -->
Published 2026-12-11. Archive SHA-256 `84b41f22b7bffb8ecae583e961c32a7f40ee7c8aa2ec0c4a31f69705f6a81654`.

- Change: Merge pull request #190 from dhruvbhatt701/feature/options-grievance-type-is-sensitive
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4767f546602f](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4767f546602f0f6bea81b62cc627bd5023ae9690)
- Changes since 0.0.1-develop.146: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0d6a99d71967a7b5192dda72f4f35dfba369657d...4767f546602f0f6bea81b62cc627bd5023ae9690

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.147` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.147.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.146

<!-- source-commit: 0d6a99d71967a7b5192dda72f4f35dfba369657d version: 0.0.1-develop.146 -->
Published 2026-12-10. Archive SHA-256 `fa14cf5ab4f59e9bd6e0240e29702c385ca22d850126364ff322e094c5f29f9f`.

- Change: Merge pull request #188 from dhruvbhatt701/feature/STG-535-guest-access-settings
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0d6a99d71967](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0d6a99d71967a7b5192dda72f4f35dfba369657d)
- Changes since 0.0.1-develop.145: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0d6a99d71967a7b5192dda72f4f35dfba369657d...0d6a99d71967a7b5192dda72f4f35dfba369657d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.146` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.146.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.145

<!-- source-commit: 0d6a99d71967a7b5192dda72f4f35dfba369657d version: 0.0.1-develop.145 -->
Published 2026-12-09. Archive SHA-256 `8c3a926acc945da0f4274a174047c689d6aa3d63a7d33f13d8118fbbf81e5ecc`.

- Change: Merge pull request #188 from dhruvbhatt701/feature/STG-535-guest-access-settings
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0d6a99d71967](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0d6a99d71967a7b5192dda72f4f35dfba369657d)
- Changes since 0.0.1-develop.144: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0d6a99d71967a7b5192dda72f4f35dfba369657d...0d6a99d71967a7b5192dda72f4f35dfba369657d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.145` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.145.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.144

<!-- source-commit: 0d6a99d71967a7b5192dda72f4f35dfba369657d version: 0.0.1-develop.144 -->
Published 2026-12-09. Archive SHA-256 `997c5106af801af58bce0ecb1131f66b69874ed9e755677405c20111caaa5699`.

- Change: Merge pull request #188 from dhruvbhatt701/feature/STG-535-guest-access-settings
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0d6a99d71967](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0d6a99d71967a7b5192dda72f4f35dfba369657d)
- Changes since 0.0.1-develop.143: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/7bc551e85e4e12c7340d04089f188f04fbf5d8ca...0d6a99d71967a7b5192dda72f4f35dfba369657d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.144` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.144.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.143

<!-- source-commit: 7bc551e85e4e12c7340d04089f188f04fbf5d8ca version: 0.0.1-develop.143 -->
Published 2026-12-09. Archive SHA-256 `37ba965012054bcf292f0c9563eb4145562b37f1d6fda9848fef5f05b9fc264c`.

- Change: Merge pull request #187 from arnavam/fix/submission-email-and-da-search
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@7bc551e85e4e](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/7bc551e85e4e12c7340d04089f188f04fbf5d8ca)
- Changes since 0.0.1-develop.142: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/73f9f4b111506c2f9fc2d9de77d2b70665766898...7bc551e85e4e12c7340d04089f188f04fbf5d8ca

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.143` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.143.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.142

<!-- source-commit: 73f9f4b111506c2f9fc2d9de77d2b70665766898 version: 0.0.1-develop.142 -->
Published 2026-12-08. Archive SHA-256 `f212fef0ae348b48f26c011747304ee454acd7cef3687eb981818ce321606a81`.

- Change: Merge pull request #186 from dhruvbhatt701/fix/sensitive-single-pin
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@73f9f4b11150](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/73f9f4b111506c2f9fc2d9de77d2b70665766898)
- Changes since 0.0.1-develop.141: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/806df31598de1ec1976bb49fa6d0669b32fe35d5...73f9f4b111506c2f9fc2d9de77d2b70665766898

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.142` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.142.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.141

<!-- source-commit: 806df31598de1ec1976bb49fa6d0669b32fe35d5 version: 0.0.1-develop.141 -->
Published 2026-12-08. Archive SHA-256 `f98f88b7af2316709ad19e70e4610ceb63fbfb929cdedcf4de38b435e55c6234`.

- Change: Merge pull request #184 from arnavam/chore/seed-load-master-only
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@806df31598de](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/806df31598de1ec1976bb49fa6d0669b32fe35d5)
- Changes since 0.0.1-develop.140: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/dc4b62af743531a7a77417879a7a30af138676d1...806df31598de1ec1976bb49fa6d0669b32fe35d5

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.141` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.141.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.140

<!-- source-commit: dc4b62af743531a7a77417879a7a30af138676d1 version: 0.0.1-develop.140 -->
Published 2026-12-07. Archive SHA-256 `d01ca477f42fdbb2784f1953b9e6ff662ec137be541dd399e404328f247051db`.

- Change: Merge pull request #182 from arnavam/fix/mds-geo-sync-dedup
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@dc4b62af7435](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/dc4b62af743531a7a77417879a7a30af138676d1)
- Changes since 0.0.1-develop.139: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/95e53579071dda0e3955bf2255f8c992ffa454ef...dc4b62af743531a7a77417879a7a30af138676d1

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.140` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.140.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.139

<!-- source-commit: 95e53579071dda0e3955bf2255f8c992ffa454ef version: 0.0.1-develop.139 -->
Published 2026-12-04. Archive SHA-256 `d327b88a4777b6139b871ec7f84540f43363fe70099afc1ca13e6d9c4768ac41`.

- Change: Merge pull request #183 from arnavam/feat/split-seed-master-demo
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@95e53579071d](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/95e53579071dda0e3955bf2255f8c992ffa454ef)
- Changes since 0.0.1-develop.138: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4e14b8d672d6855c15dab20154859dc865287537...95e53579071dda0e3955bf2255f8c992ffa454ef

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.139` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.139.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.138

<!-- source-commit: 4e14b8d672d6855c15dab20154859dc865287537 version: 0.0.1-develop.138 -->
Published 2026-12-03. Archive SHA-256 `c2bb5afffb1246867a29dea831cc24791b89eb105471e805c250956500b3607b`.

- Change: Merge pull request #181 from arnavam/feat/staging-attachment-storage-secret
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4e14b8d672d6](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4e14b8d672d6855c15dab20154859dc865287537)
- Changes since 0.0.1-develop.136: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/82d67106be4ae2f3d720fb31112c7f9c4f4fa6b6...4e14b8d672d6855c15dab20154859dc865287537

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.138` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.138.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.136

<!-- source-commit: 82d67106be4ae2f3d720fb31112c7f9c4f4fa6b6 version: 0.0.1-develop.136 -->
Published 2026-12-02. Archive SHA-256 `cacc40b81892f8ad03d8f118c2c8adbba2be0f2fbe22e08f60b730ecd862f7f3`.

- Change: Merge pull request #178 from arnavam/fix/registry-profile-sync-and-assisted-overrides
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@82d67106be4a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/82d67106be4ae2f3d720fb31112c7f9c4f4fa6b6)
- Changes since 0.0.1-develop.135: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/3d49515880cc96eeee6fb9ff3d494c7172e685b0...82d67106be4ae2f3d720fb31112c7f9c4f4fa6b6

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.136` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.136.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.135

<!-- source-commit: 3d49515880cc96eeee6fb9ff3d494c7172e685b0 version: 0.0.1-develop.135 -->
Published 2026-12-02. Archive SHA-256 `2001ba9e7d8087a62d32f6014f44400abac2312f91ee19b6a0da63fbdd61dad2`.

- Change: Merge pull request #177 from dhruvbhatt701/feature/STG-528-voice-note-sensitive-guest-link
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@3d49515880cc](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/3d49515880cc96eeee6fb9ff3d494c7172e685b0)
- Changes since 0.0.1-develop.134: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/dbff9365ed10f06cf2ca424f0fd5faa12e9f30b2...3d49515880cc96eeee6fb9ff3d494c7172e685b0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.135` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.135.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.134

<!-- source-commit: dbff9365ed10f06cf2ca424f0fd5faa12e9f30b2 version: 0.0.1-develop.134 -->
Published 2026-12-02. Archive SHA-256 `f543436abc297a89b1a7016eb5a642df6c9c02efbd668f872a2d6264506215e8`.

- Change: Merge pull request #168 from arnavam/feat/s3-attachment-storage
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@dbff9365ed10](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/dbff9365ed10f06cf2ca424f0fd5faa12e9f30b2)
- Changes since 0.0.1-develop.133: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/de771b466d77464e8a9e641f589aacedc0687e3e...dbff9365ed10f06cf2ca424f0fd5faa12e9f30b2

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.134` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.134.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.133

<!-- source-commit: de771b466d77464e8a9e641f589aacedc0687e3e version: 0.0.1-develop.133 -->
Published 2026-12-01. Archive SHA-256 `4099f796431bf939fff26d6741c94cb8e39adda25c09b803a6dd10cd48f6c6be`.

- Change: Merge pull request #175 from arnavam/fix/sensitive-flag-for-assisted-receipt
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@de771b466d77](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/de771b466d77464e8a9e641f589aacedc0687e3e)
- Changes since 0.0.1-develop.132: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/fc05c00966f24ceda1b55fb0d46bc59d5fe27f5a...de771b466d77464e8a9e641f589aacedc0687e3e

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.133` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.133.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.132

<!-- source-commit: fc05c00966f24ceda1b55fb0d46bc59d5fe27f5a version: 0.0.1-develop.132 -->
Published 2026-12-01. Archive SHA-256 `c8ea8a4e67fca1871e2109682521b86a178fa47906ba88bac610d0019e3d1635`.

- Change: Merge pull request #174 from arnavam/fix/reassignment-approver-receiving-desk-senior
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@fc05c00966f2](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/fc05c00966f24ceda1b55fb0d46bc59d5fe27f5a)
- Changes since 0.0.1-develop.131: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/62c3b77d4bb92d123bb281b62f27d658ae4f063e...fc05c00966f24ceda1b55fb0d46bc59d5fe27f5a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.132` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.132.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.131

<!-- source-commit: 62c3b77d4bb92d123bb281b62f27d658ae4f063e version: 0.0.1-develop.131 -->
Published 2026-12-01. Archive SHA-256 `a0983a054b8d43a39e994f7fa948061e18575022ac1b9befa060a0fbd171a270`.

- Change: Merge pull request #172 from arnavam/fix/submitter-profile-area-fallback
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@62c3b77d4bb9](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/62c3b77d4bb92d123bb281b62f27d658ae4f063e)
- Changes since 0.0.1-develop.127: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/9b2877e5b40fa65dc34c9a6449f3be5608977256...62c3b77d4bb92d123bb281b62f27d658ae4f063e

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.131` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.131.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.127

<!-- source-commit: 9b2877e5b40fa65dc34c9a6449f3be5608977256 version: 0.0.1-develop.127 -->
Published 2026-11-28. Archive SHA-256 `bd7287e510d7d159363c04de9b6fde61bebb6998b57880cf3fc8269bc7581eb9`.

- Change: Merge pull request #165 from arnavam/feat/sla-rule-cluster-endpoints
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@9b2877e5b40f](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/9b2877e5b40fa65dc34c9a6449f3be5608977256)
- Changes since 0.0.1-develop.126: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/9b2877e5b40fa65dc34c9a6449f3be5608977256...9b2877e5b40fa65dc34c9a6449f3be5608977256

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.127` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.127.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.126

<!-- source-commit: 9b2877e5b40fa65dc34c9a6449f3be5608977256 version: 0.0.1-develop.126 -->
Published 2026-11-28. Archive SHA-256 `29f5ab21002cfe4e54f9ebd4f61e8478acf63cd3fefd433d60b49b527f784dd5`.

- Change: Merge pull request #165 from arnavam/feat/sla-rule-cluster-endpoints
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@9b2877e5b40f](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/9b2877e5b40fa65dc34c9a6449f3be5608977256)
- Changes since 0.0.1-develop.125: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/05fc0c373c99e863845f602af2f27a5c217a3c3a...9b2877e5b40fa65dc34c9a6449f3be5608977256

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.126` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.126.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.125

<!-- source-commit: 05fc0c373c99e863845f602af2f27a5c217a3c3a version: 0.0.1-develop.125 -->
Published 2026-11-27. Archive SHA-256 `8856f77f3cffdc8e07b85f82c9589e134b70a6f8860481dee52f75e9d9ae32ed`.

- Change: Merge pull request #163 from dhruvbhatt701/feature/STG-518-guest-link-pin-access
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@05fc0c373c99](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/05fc0c373c99e863845f602af2f27a5c217a3c3a)
- Changes since 0.0.1-develop.124: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/1810153fedf82b6945cbee93400faa31dacc13b7...05fc0c373c99e863845f602af2f27a5c217a3c3a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.125` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.125.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.124

<!-- source-commit: 1810153fedf82b6945cbee93400faa31dacc13b7 version: 0.0.1-develop.124 -->
Published 2026-11-26. Archive SHA-256 `281f34cc6d3912ed5d27bf1342262370c926a321a3a1907a91b49979e5136658`.

- Change: Merge pull request #162 from dhruvbhatt701/STG-521-reopen-escalation-assign-senior-officer
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@1810153fedf8](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/1810153fedf82b6945cbee93400faa31dacc13b7)
- Changes since 0.0.1-develop.123: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/08c341978b516b4ed01d40feb622d6371859a855...1810153fedf82b6945cbee93400faa31dacc13b7

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.124` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.124.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.123

<!-- source-commit: 08c341978b516b4ed01d40feb622d6371859a855 version: 0.0.1-develop.123 -->
Published 2026-11-26. Archive SHA-256 `a74e4cc4128d312b1e8b230ee9a8c9d186862c71eb879c1fd8bb0572eb2e7207`.

- Change: Merge pull request #161 from arnavam/chore/iam-application-grievance-service
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@08c341978b51](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/08c341978b516b4ed01d40feb622d6371859a855)
- Changes since 0.0.1-develop.122: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4a4997c704468f60bf32102512743a430eabe3ae...08c341978b516b4ed01d40feb622d6371859a855

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.123` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.123.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.122

<!-- source-commit: 4a4997c704468f60bf32102512743a430eabe3ae version: 0.0.1-develop.122 -->
Published 2026-11-26. Archive SHA-256 `3a48b7153fbf8d066cfb5eff897f69193147bfe54874be696b17adc474f4af4c`.

- Change: Merge pull request #160 from arnavam/chore/helm-install-oan-messaging-connector
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4a4997c70446](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4a4997c704468f60bf32102512743a430eabe3ae)
- Changes since 0.0.1-develop.121: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/634cebba7dcb20e2452330182cd42dd8c736c1bb...4a4997c704468f60bf32102512743a430eabe3ae

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.122` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.122.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.121

<!-- source-commit: 634cebba7dcb20e2452330182cd42dd8c736c1bb version: 0.0.1-develop.121 -->
Published 2026-11-26. Archive SHA-256 `68eb34bde856e323434f648b68438e3a10262ccfe04d486fb840a98062a27bd3`.

- Change: Merge pull request #159 from arnavam/fix/expose-external-area-code
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@634cebba7dcb](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/634cebba7dcb20e2452330182cd42dd8c736c1bb)
- Changes since 0.0.1-develop.120: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/87d14cd768a7fedf421799ea53b1506d4021a4f5...634cebba7dcb20e2452330182cd42dd8c736c1bb

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.121` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.121.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.120

<!-- source-commit: 87d14cd768a7fedf421799ea53b1506d4021a4f5 version: 0.0.1-develop.120 -->
Published 2026-11-26. Archive SHA-256 `449b1989114ae4783428be8de96b8cdfabd2a2094d8e5a795144f4f92a813c94`.

- Change: Merge pull request #158 from arnavam/oan-messaging
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@87d14cd768a7](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/87d14cd768a7fedf421799ea53b1506d4021a4f5)
- Changes since 0.0.1-develop.119: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/028ee11d5945417ebccbb9341a05e19b13675c82...87d14cd768a7fedf421799ea53b1506d4021a4f5

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.120` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.120.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.119

<!-- source-commit: 028ee11d5945417ebccbb9341a05e19b13675c82 version: 0.0.1-develop.119 -->
Published 2026-11-25. Archive SHA-256 `3af8c3c9980756c88875a86f83ead17ee04aeef86c31f6c243ed34a496e070fd`.

- Change: Merge pull request #157 from arnavam/feat/helm-clamav
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@028ee11d5945](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/028ee11d5945417ebccbb9341a05e19b13675c82)
- Changes since 0.0.1-develop.118: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/a4360c79413b3d2220f4d17ea910b6a1ce22d1b6...028ee11d5945417ebccbb9341a05e19b13675c82

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.119` |
| `clamav.image` | `clamav/clamav:stable` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.119.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.118

<!-- source-commit: a4360c79413b3d2220f4d17ea910b6a1ce22d1b6 version: 0.0.1-develop.118 -->
Published 2026-11-25. Archive SHA-256 `0d7fd928d752c5e2b103bf84beb2774ec37418a29231f4e6a09515c7190d7bc5`.

- Change: Merge pull request #156 from arnavam/feat/ivr-credential-secret
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@a4360c79413b](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/a4360c79413b3d2220f4d17ea910b6a1ce22d1b6)
- Changes since 0.0.1-develop.117: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/115d0566d4a1f7472c775ff12485a9da15aaeb51...a4360c79413b3d2220f4d17ea910b6a1ce22d1b6

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.118` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.118.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.117

<!-- source-commit: 115d0566d4a1f7472c775ff12485a9da15aaeb51 version: 0.0.1-develop.117 -->
Published 2026-11-25. Archive SHA-256 `c14ee8da07f1153a2cce0e5c98b4e632817fa0bbafb7c0d1cf075f09686758f3`.

- Change: Merge pull request #152 from arnavam/feat/sla-rule-clusters
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@115d0566d4a1](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/115d0566d4a1f7472c775ff12485a9da15aaeb51)
- Changes since 0.0.1-develop.116: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/27f48ae8e6bd394d40777aeda7b468584cf13b5a...115d0566d4a1f7472c775ff12485a9da15aaeb51

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.117` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.117.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.116

<!-- source-commit: 27f48ae8e6bd394d40777aeda7b468584cf13b5a version: 0.0.1-develop.116 -->
Published 2026-11-24. Archive SHA-256 `e46a74b65867cc0e48302258f243c3de310e8420388c80c54f5fada85bd9ec5f`.

- Change: Merge pull request #154 from arnavam/fix/qa-desk-public
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@27f48ae8e6bd](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/27f48ae8e6bd394d40777aeda7b468584cf13b5a)
- Changes since 0.0.1-develop.115: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/673d96c61f039a708175b6b8fb2daaab7ac57e5e...27f48ae8e6bd394d40777aeda7b468584cf13b5a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.116` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.116.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.115

<!-- source-commit: 673d96c61f039a708175b6b8fb2daaab7ac57e5e version: 0.0.1-develop.115 -->
Published 2026-11-24. Archive SHA-256 `26189c075502a5918e9369bc73a7b4b20cffcf88e767e63f310fdc7532e089ea`.

- Change: Merge pull request #153 from arnavam/feat/grievance-admin-role
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@673d96c61f03](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/673d96c61f039a708175b6b8fb2daaab7ac57e5e)
- Changes since 0.0.1-develop.114: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93...673d96c61f039a708175b6b8fb2daaab7ac57e5e

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.115` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.115.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.114

<!-- source-commit: f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93 version: 0.0.1-develop.114 -->
Published 2026-11-24. Archive SHA-256 `6703a880cced7b8af073d6fcf76836f375b9a8763357df7f01a411966bd4ce6e`.

- Change: Merge pull request #151 from arnavam/resync/staging-into-develop
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@f4b2bda4b44a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93)
- Changes since 0.0.1-develop.113: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/a4a551b714ceebe1ba7901aef380e0889df86cbc...f4b2bda4b44a3a4e012d74b94fa8cc09c238ea93

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.114` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.114.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.113

<!-- source-commit: a4a551b714ceebe1ba7901aef380e0889df86cbc version: 0.0.1-develop.113 -->
Published 2026-11-24. Archive SHA-256 `2841e049d2570bce2fe08a8f309359ec94ae71f45527ba0f562ed679fbdf24cd`.

- Change: Merge pull request #148 from arnavam/ci/promote-staging-workflow
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@a4a551b714ce](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/a4a551b714ceebe1ba7901aef380e0889df86cbc)
- Changes since 0.0.1-develop.112: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/e1687d2746733a1b4f1562e973871de9602d7b1a...a4a551b714ceebe1ba7901aef380e0889df86cbc

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.113` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.113.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.112

<!-- source-commit: e1687d2746733a1b4f1562e973871de9602d7b1a version: 0.0.1-develop.112 -->
Published 2026-11-24. Archive SHA-256 `19a7cfbd5d7b49523dd19d18876bec0ac8eb96b883e6db10cddd3f1a75f3508c`.

- Change: Merge pull request #139 from arnavam/feat/retire-sla-configuration
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@e1687d274673](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/e1687d2746733a1b4f1562e973871de9602d7b1a)
- Changes since 0.0.1-develop.111: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0bbae7676cc5024397a97576d51a09a84b13001f...e1687d2746733a1b4f1562e973871de9602d7b1a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.112` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.112.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.111

<!-- source-commit: 0bbae7676cc5024397a97576d51a09a84b13001f version: 0.0.1-develop.111 -->
Published 2026-11-24. Archive SHA-256 `9692b9df7e3ce024f4025f643c655a8287350a39a1a6eb1b7bdc5616c259647d`.

- Change: fix(helm): drop CAP_CHOWN and disable privilege escalation for PodSecurity baseline (#146)
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0bbae7676cc5](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0bbae7676cc5024397a97576d51a09a84b13001f)
- Changes since 0.0.1-develop.110: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/91e5db4e6de5762c30a1c970e88efd386363bf8a...0bbae7676cc5024397a97576d51a09a84b13001f

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.111` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.111.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.110

<!-- source-commit: 91e5db4e6de5762c30a1c970e88efd386363bf8a version: 0.0.1-develop.110 -->
Published 2026-11-24. Archive SHA-256 `2914721268696feb644f0af2642650a849e564a060b677eb79339c67085633dd`.

- Change: fix(STG-516): devtest bug fixes for SLA, deferral, attachments and officer pickers (#130)
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@91e5db4e6de5](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/91e5db4e6de5762c30a1c970e88efd386363bf8a)
- Changes since 0.0.1-develop.109: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/e0e06dccb56d11dd9cc861b76306b5da2c808fb6...91e5db4e6de5762c30a1c970e88efd386363bf8a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.110` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.110.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.109

<!-- source-commit: e0e06dccb56d11dd9cc861b76306b5da2c808fb6 version: 0.0.1-develop.109 -->
Published 2026-11-24. Archive SHA-256 `d7962ea4c6a32898da416756a7c693e47464e887955393359e3aae57784df8e1`.

- Change: feat(helm): add the staff login option, with the agent's provider (#145)
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@e0e06dccb56d](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/e0e06dccb56d11dd9cc861b76306b5da2c808fb6)
- Changes since 0.0.1-develop.108: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/b1e82d09eb253e7b0e0bfbc4966f0b15964b1ced...e0e06dccb56d11dd9cc861b76306b5da2c808fb6

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.109` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.109.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.108

<!-- source-commit: b1e82d09eb253e7b0e0bfbc4966f0b15964b1ced version: 0.0.1-develop.108 -->
Published 2026-11-24. Archive SHA-256 `436dd972d1b4848f8f0670ee27e79654f153a5bbbe0fb7b0595021a17543cd59`.

- Change: fix(ci): fetch develop so the staging promote can read the chart's source trees (#142)
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@b1e82d09eb25](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/b1e82d09eb253e7b0e0bfbc4966f0b15964b1ced)
- Changes since 0.0.1-develop.106: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/c9aee7c3f26aa19d4c04824136ba65c1bbc140ff...b1e82d09eb253e7b0e0bfbc4966f0b15964b1ced

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.108` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.108.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.106

<!-- source-commit: c9aee7c3f26aa19d4c04824136ba65c1bbc140ff version: 0.0.1-develop.106 -->
Published 2026-11-23. Archive SHA-256 `9edf87a15b965cfe47367e5c4a6ee0f5f275b9ad01f84b2860c0587402908ef0`.

- Change: Merge pull request #138 from arnavam/feat/sla-rule-levels
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@c9aee7c3f26a](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/c9aee7c3f26aa19d4c04824136ba65c1bbc140ff)
- Changes since 0.0.1-develop.105: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/029eae42ce2b06e5dab516bf35eefb7d6c0a12d5...c9aee7c3f26aa19d4c04824136ba65c1bbc140ff

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.106` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.106.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.105

<!-- source-commit: 029eae42ce2b06e5dab516bf35eefb7d6c0a12d5 version: 0.0.1-develop.105 -->
Published 2026-11-23. Archive SHA-256 `74a76c0e7c55e4a0152db03fcd73e5dbb4d806999406d4ea2c1c18d76f4310d5`.

- Change: Merge pull request #137 from arnavam/feat/position-assignments
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@029eae42ce2b](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/029eae42ce2b06e5dab516bf35eefb7d6c0a12d5)
- Changes since 0.0.1-develop.104: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/511c3e23ce24471656e8ac79f49449403c73eeb0...029eae42ce2b06e5dab516bf35eefb7d6c0a12d5

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.105` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.105.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.104

<!-- source-commit: 511c3e23ce24471656e8ac79f49449403c73eeb0 version: 0.0.1-develop.104 -->
Published 2026-11-21. Archive SHA-256 `c0f9965498ce3f91f6f0dc751ea2a7a3bb6966fc349ffc552babf9df93f454b2`.

- Change: Merge pull request #134 from arnavam/feat/shared-openapi-generator
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@511c3e23ce24](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/511c3e23ce24471656e8ac79f49449403c73eeb0)
- Changes since 0.0.1-develop.103: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/0d170098627340875985337151a4f3fdff07b8a8...511c3e23ce24471656e8ac79f49449403c73eeb0

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.104` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.104.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.103

<!-- source-commit: 0d170098627340875985337151a4f3fdff07b8a8 version: 0.0.1-develop.103 -->
Published 2026-11-21. Archive SHA-256 `f0173e9b29a8de31293197326d55caf5befa42ffda3e2a91f27a81e03402e315`.

- Change: Merge pull request #135 from dhruvbhatt701/feature/STG-514-sensitive-urgent-grievance-flags
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@0d1700986273](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/0d170098627340875985337151a4f3fdff07b8a8)
- Changes since 0.0.1-develop.102: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/67fbee832f12851e3ca38ce3bd6fcef11bcb335d...0d170098627340875985337151a4f3fdff07b8a8

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.103` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.103.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.102

<!-- source-commit: 67fbee832f12851e3ca38ce3bd6fcef11bcb335d version: 0.0.1-develop.102 -->
Published 2026-11-20. Archive SHA-256 `cbba9b18ce04148f4fbff7ae9fd3b7576dc0302ec0a5d47c244bb00f26532769`.

- Change: Merge pull request #124 from dhruvbhatt701/feature/STG-514-sensitive-urgent-flags
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@67fbee832f12](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/67fbee832f12851e3ca38ce3bd6fcef11bcb335d)
- Changes since 0.0.1-develop.101: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/a08caa29ce905ba57a66a72210fea020b33fc573...67fbee832f12851e3ca38ce3bd6fcef11bcb335d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.102` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.102.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.101

<!-- source-commit: a08caa29ce905ba57a66a72210fea020b33fc573 version: 0.0.1-develop.101 -->
Published 2026-11-20. Archive SHA-256 `5d9d246f9732e296320423e543126cfeadae1c64107942a2db54a4a2ec0d1006`.

- Change: Merge pull request #133 from arnavam/fix/gateway-deploy-every-build
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@a08caa29ce90](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/a08caa29ce905ba57a66a72210fea020b33fc573)
- Changes since 0.0.1-develop.100: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/a962e29b911cb5f31c9247a8db665acc5358c7dc...a08caa29ce905ba57a66a72210fea020b33fc573

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.101` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.101.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.100

<!-- source-commit: a962e29b911cb5f31c9247a8db665acc5358c7dc version: 0.0.1-develop.100 -->
Published 2026-11-20. Archive SHA-256 `c1bac4bd4b0e46837e7907db80b6ea9d841b4dec865cb318f98bdaf235ecfded`.

- Change: Merge pull request #132 from arnavam/fix/dev-forcecreate-stop-workloads
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@a962e29b911c](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/a962e29b911cb5f31c9247a8db665acc5358c7dc)
- Changes since 0.0.1-develop.96: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/68fdbc3949680a1e6a50d386fa336481bbe36e8a...a962e29b911cb5f31c9247a8db665acc5358c7dc

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.100` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.100.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.96

<!-- source-commit: 68fdbc3949680a1e6a50d386fa336481bbe36e8a version: 0.0.1-develop.96 -->
Published 2026-11-19. Archive SHA-256 `944b1b277df7cb1a2996beff9669666f343ff779431d43ebedb3e0b93d9b18bd`.

- Change: Merge pull request #128 from arnavam/fix/auth-service-prefix
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@68fdbc394968](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/68fdbc3949680a1e6a50d386fa336481bbe36e8a)
- Changes since 0.0.1-develop.95: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/61e4e2057a21c14394de47605ab31c27e87c8917...68fdbc3949680a1e6a50d386fa336481bbe36e8a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.96` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.96.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.95

<!-- source-commit: 61e4e2057a21c14394de47605ab31c27e87c8917 version: 0.0.1-develop.95 -->
Published 2026-11-19. Archive SHA-256 `cdc2709f6f128c0b193f97eeabc36ce30b76bf43c933bb9515a5d0eafe73d022`.

- Change: Merge pull request #127 from arnavam/fix/ci-gateway-deploy-chart-selection
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@61e4e2057a21](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/61e4e2057a21c14394de47605ab31c27e87c8917)
- Changes since 0.0.1-develop.89: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/6b17aa28b6ad0c241c015e88f8920ee8cf824beb...61e4e2057a21c14394de47605ab31c27e87c8917

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.95` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.95.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.89

<!-- source-commit: 6b17aa28b6ad0c241c015e88f8920ee8cf824beb version: 0.0.1-develop.89 -->
Published 2026-11-17. Archive SHA-256 `8552aad06282f1d7c9fea2333238bf0a387769fb405234059227c822730562de`.

- Change: Merge pull request #119 from Centre-for-Open-Societal-Systems/perf/grievance-dev-resource-requests
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@6b17aa28b6ad](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/6b17aa28b6ad0c241c015e88f8920ee8cf824beb)
- Changes since 0.0.1-develop.87: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/5afb43d83bc80418bcc841fee101cd9ec7aaa0df...6b17aa28b6ad0c241c015e88f8920ee8cf824beb

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.89` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.89.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.87

<!-- source-commit: 5afb43d83bc80418bcc841fee101cd9ec7aaa0df version: 0.0.1-develop.87 -->
Published 2026-11-15. Archive SHA-256 `1b05ba7268991b112b45c9b6eaf74a40ebccb703385ab2c9d94c1d8e65ec2da6`.

- Change: Merge pull request #117 from arnavam/feat/frappe-desk-host
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@5afb43d83bc8](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/5afb43d83bc80418bcc841fee101cd9ec7aaa0df)
- Changes since 0.0.1-develop.86: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/4d0341200dcbf66697824198c659e39643c5a22d...5afb43d83bc80418bcc841fee101cd9ec7aaa0df

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.87` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.87.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.86

<!-- source-commit: 4d0341200dcbf66697824198c659e39643c5a22d version: 0.0.1-develop.86 -->
Published 2026-11-15. Archive SHA-256 `6f3d985f132687f5fb219ae95aded6df59ca59896aa1f846874ec2fc55ad5f1c`.

- Change: Merge pull request #116 from arnavam/feat/iam-agent-beneficiary-rows
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@4d0341200dcb](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/4d0341200dcbf66697824198c659e39643c5a22d)
- Changes since 0.0.1-develop.85: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/d8e7c9097ff1c3beb8d00e3bdc7b0173cea2ba4a...4d0341200dcbf66697824198c659e39643c5a22d

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.86` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.86.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.85

<!-- source-commit: d8e7c9097ff1c3beb8d00e3bdc7b0173cea2ba4a version: 0.0.1-develop.85 -->
Published 2026-11-14. Archive SHA-256 `7172fc3840b050616387ea12a9a7690634dd73b9a186dd309636a126b3327b09`.

- Change: Merge pull request #114 from arnavam/chore/gateway-wildcard-tls
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@d8e7c9097ff1](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/d8e7c9097ff1c3beb8d00e3bdc7b0173cea2ba4a)
- Changes since 0.0.1-develop.84: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/7118e820e48709714b01ba6b7a8c8eae2f8eaa03...d8e7c9097ff1c3beb8d00e3bdc7b0173cea2ba4a

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.85` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.85.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.84

<!-- source-commit: 7118e820e48709714b01ba6b7a8c8eae2f8eaa03 version: 0.0.1-develop.84 -->
Published 2026-11-13. Archive SHA-256 `417e6b59a6dfb913b4911c746eff932ac31acde67121e14a4e3f734c9c778436`.

- Change: Merge pull request #112 from arnavam/fix/gateway-limit-count-no-group
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@7118e820e487](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/7118e820e48709714b01ba6b7a8c8eae2f8eaa03)
- Changes since 0.0.1-develop.83: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/9718a2878d4f3296a9630897716f2789c571dd58...7118e820e48709714b01ba6b7a8c8eae2f8eaa03

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.84` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.84.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.83

<!-- source-commit: 9718a2878d4f3296a9630897716f2789c571dd58 version: 0.0.1-develop.83 -->
Published 2026-11-13. Archive SHA-256 `76de8c7b4ba888cf79f90c0cb225fa689754794b9bb23ecc04b9157d994b960a`.

- Change: Merge pull request #115 from dhruvbhatt701/fix/category-admin-duplicate-message
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@9718a2878d4f](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/9718a2878d4f3296a9630897716f2789c571dd58)
- Changes since 0.0.1-develop.82: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/031d425de8bf4bd4f8b6c2bc9d5ec68f9be12c25...9718a2878d4f3296a9630897716f2789c571dd58

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.83` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.83.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.82

<!-- source-commit: 031d425de8bf4bd4f8b6c2bc9d5ec68f9be12c25 version: 0.0.1-develop.82 -->
Published 2026-11-13. Archive SHA-256 `26a57ef8e1d1c21fa8d808f06f0a2cf2bfb16b12ce90c33b48480006724642ad`.

- Change: Merge pull request #111 from arnavam/feat/publish-gateway-chart
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@031d425de8bf](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/031d425de8bf4bd4f8b6c2bc9d5ec68f9be12c25)
- Changes since 0.0.1-develop.81: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/6c6922f765acf9a30c0361fb9b05ace2e9f4b631...031d425de8bf4bd4f8b6c2bc9d5ec68f9be12c25

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.82` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.82.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.1-develop.81

<!-- source-commit: 6c6922f765acf9a30c0361fb9b05ace2e9f4b631 version: 0.0.1-develop.81 -->
Published 2026-11-13. Archive SHA-256 `57941a67c9bfed97a49b36a01f2fd0ad3da0afc8d006258b66b0833751aee710`.

- Change: Merge pull request #110 from arnavam/chore/trigger-gateway-deploy
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@6c6922f765ac](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/6c6922f765acf9a30c0361fb9b05ace2e9f4b631)
- Changes since 0.0.0-develop.79: https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/compare/c84d8e9af2eee60773b0346581af810a49125859...6c6922f765acf9a30c0361fb9b05ace2e9f4b631

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/oan-grievance-service/grievance-service:0.0.1-develop.81` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.1-develop.81.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

## 0.0.0-develop.79

<!-- source-commit: c84d8e9af2eee60773b0346581af810a49125859 version: 0.0.0-develop.79 -->
Published 2026-11-12. Archive SHA-256 `251af7392ec29c4225dfd6c0ffd0b5c6111e2e1f5b588dd3cedfe892ccbabb95`.

- Change: Merge pull request #108 from arnavam/fix/grievance-develop-chart-version
- Source: [Centre-for-Open-Societal-Systems/oan_grievance_service@c84d8e9af2ee](https://github.com/Centre-for-Open-Societal-Systems/oan_grievance_service/commit/c84d8e9af2eee60773b0346581af810a49125859)

| Values path | Image |
| --- | --- |
| `frappe.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/oan/oan-grievance-service/grievance-service:0.0.0-develop.79` |

Return to this version:

```sh
helm upgrade grievance https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/oan-grievance-service-0.0.0-develop.79.tgz -n grievance --reset-values -f helm/environments/dev/oan-grievance-service.yaml --wait --timeout 15m
```

