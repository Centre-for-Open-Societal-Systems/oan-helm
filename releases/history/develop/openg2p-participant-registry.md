# openg2p-participant-registry: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.1-develop.14

<!-- source-commit: c07104060beccc64d4fc1759f8068588cbd5efa9 version: 0.1.1-develop.14 -->
Published 2026-12-29. Archive SHA-256 `86aebee2995e073c1317e111d869e91643f1e4dd09c69e023d5fae6b9d9a52bf`.

- Change: Merge pull request #19 from nirmalnr/organisation-staff-tab
- Source: [Centre-for-Open-Societal-Systems/participant-registry@c07104060bec](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/c07104060beccc64d4fc1759f8068588cbd5efa9)
- Changes since 0.1.1-develop.13: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/50beb9a62d119123420c282eb2916ed60abdbda6...c07104060beccc64d4fc1759f8068588cbd5efa9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.1-develop.14@sha256:da1e3a42e2978823308a9a874d35e2c4f7e2d81acbb91f25f17cbe63db446261` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.1-develop.14@sha256:ffb337c351401da6501354805e693c55b955d8f83444dd0de7fca6ffd481c1fe` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.1-develop.14@sha256:cc53af5a972012da7e7de3dff0ae5866e7e0769ab4095b23bf8e36a93df249ce` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.1-develop.14@sha256:cc53af5a972012da7e7de3dff0ae5866e7e0769ab4095b23bf8e36a93df249ce` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.1-develop.14@sha256:28065b08e9a2a9e4ff75f2a5f8abe3107e3211a4daca4608051fc5e2a6c72145` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.1-develop.14@sha256:bc0a16a75746594866b37cb2abead84a7ae72d7220ba1d54e6f890c1b94e584f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.1-develop.14@sha256:7cdca875f9b4dbfab5259fe9970057b52ce62ebaf7346ccf8ca8fecd285902ae` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.1-develop.14.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.1-develop.13

<!-- source-commit: 50beb9a62d119123420c282eb2916ed60abdbda6 version: 0.1.1-develop.13 -->
Published 2026-12-28. Archive SHA-256 `410933f845b3b1d7fd647e1e8270adc518f828384ad8403c546a0f0eccb65dd9`.

- Change: Merge pull request #17 from nirmalnr/docs-staging-values
- Source: [Centre-for-Open-Societal-Systems/participant-registry@50beb9a62d11](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/50beb9a62d119123420c282eb2916ed60abdbda6)
- Changes since 0.1.0-develop.10: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/9bfc85f12f79de8d8e282824233c228b5504c09b...50beb9a62d119123420c282eb2916ed60abdbda6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.1-develop.13@sha256:7e65e066d9afbd167a4dc6c264c4b5bf14337bfb3437813d40b79758c0dae42b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.1-develop.13@sha256:4acdb9739df10c9eacad2282de652301de5e6809d75cccd6a29e9d52a20dfde2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.1-develop.13@sha256:313db1aa25990bb7d9404016611b43fb75d42f383fdf93949937749abcb2a2ee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.1-develop.13@sha256:313db1aa25990bb7d9404016611b43fb75d42f383fdf93949937749abcb2a2ee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.1-develop.13@sha256:d5bbfa704a6bfc177a95764e8e58c4efb3f76976a22c00d10ea338ce103fc647` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.1-develop.13@sha256:99e7e8b3acc8e56647a6cdba41ccc18f884004453c669b55767c525a35788ad4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.1-develop.13@sha256:87b36bc7be285f9d2be3ac4a7c5a899942e3a7515d1f877f2ae21df1598ae9ff` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.1-develop.13.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-develop.10

<!-- source-commit: 9bfc85f12f79de8d8e282824233c228b5504c09b version: 0.1.0-develop.10 -->
Published 2026-12-28. Archive SHA-256 `4800dd32318aba4b71b1e32416f4ef16f0d85592e34019395112accaf956b1e7`.

- Change: Merge pull request #14 from nirmalnr/carry-staff-email-to-keycloak
- Source: [Centre-for-Open-Societal-Systems/participant-registry@9bfc85f12f79](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/9bfc85f12f79de8d8e282824233c228b5504c09b)
- Changes since 0.1.0-develop.9: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/4fa91af57c810e1c8d70fae1038b68c8cf3f604e...9bfc85f12f79de8d8e282824233c228b5504c09b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.10@sha256:c7320ea21767f92da4f80bd5856626acaf453006b8d5f6c32f64c57876ee25ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.10@sha256:a7840dfaa49f47eaffa9679a8c5f9cd923b42d25dd568c1f3ce2dedf98638578` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.10@sha256:89db7a5531fd4b3306f335368c8f114a61f51ccd2e05e71208063e2efa446ee4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.10@sha256:89db7a5531fd4b3306f335368c8f114a61f51ccd2e05e71208063e2efa446ee4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.10@sha256:f983ff958096e60a0e8b38946b544aaac37764b6d55703eda37b46cc2250af7f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.10@sha256:dc2834ea4f258a0b61420d3c78a6d133cc3a9c83c15a9c60cfa095568585a6ff` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.10@sha256:c74e928baf264d705f31d7f78a75d7c81fd8a2232915b9b5640124e97d7b7d08` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.10.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-develop.9

<!-- source-commit: 4fa91af57c810e1c8d70fae1038b68c8cf3f604e version: 0.1.0-develop.9 -->
Published 2026-12-24. Archive SHA-256 `b4adcb1e4fd5e6ecc55b7498f0e2aac5ddff4c1c181d72737bbb5896b13bfbc7`.

- Change: Merge pull request #7 from nirmalnr/staging-deploy-account
- Source: [Centre-for-Open-Societal-Systems/participant-registry@4fa91af57c81](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/4fa91af57c810e1c8d70fae1038b68c8cf3f604e)
- Changes since 0.1.0-develop.8: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/7720de6d169ff9b6ac0a78998b88cd5fe9f26a85...4fa91af57c810e1c8d70fae1038b68c8cf3f604e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.9@sha256:a747832d62894a96c6d819b3177f3b5357399e2315e90cc25bc0314abea4c5c6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.9@sha256:bc9d9a62cf76c1a19df0fc1efc136b817a9aee09865176dd33e9391ed86dc20e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.9@sha256:8875caffeece43a16543142ab3e43890f48462060ee316ed3b425c9400097cde` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.9@sha256:8875caffeece43a16543142ab3e43890f48462060ee316ed3b425c9400097cde` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.9@sha256:5d1ee748247f76bb849fda3cba0426bd687ae4e7ce8672627b3044475f4ee6d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.9@sha256:3397c40f86d944e6235c0766c1c3a3a6eaae3b913d82074a649f03cfb78d5f45` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.9@sha256:4f999edc569f6a9a88857176f6600ab276fbd076f96a2120b6f386be852e5777` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.9.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-develop.8

<!-- source-commit: 7720de6d169ff9b6ac0a78998b88cd5fe9f26a85 version: 0.1.0-develop.8 -->
Published 2026-12-24. Archive SHA-256 `83b1ef196363636b2965d5333285a9b55ef1da4cc4cbd4f83345a53ba2ff5503`.

- Change: Merge pull request #6 from nirmalnr/general-organisation-types
- Source: [Centre-for-Open-Societal-Systems/participant-registry@7720de6d169f](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/7720de6d169ff9b6ac0a78998b88cd5fe9f26a85)
- Changes since 0.1.0-develop.7: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/28aec16728a7d586668b562244d8b11719e5cb20...7720de6d169ff9b6ac0a78998b88cd5fe9f26a85

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.8@sha256:83bc38317efd8ed4e645b25429b58d063de7e87b5f3496de5a22bbcaec4ecd9e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.8@sha256:7c99cc24b76c07934bdf5cca92da9305b2f30bd3daa2b83eaaa71315f06b8880` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.8@sha256:9b2769b6fb30266597d6b787d7dd184869751aa5126736c3f5749ba4e6b9dedb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.8@sha256:9b2769b6fb30266597d6b787d7dd184869751aa5126736c3f5749ba4e6b9dedb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.8@sha256:cd7b367663fbe1bb541797bc96ecc8da3b2a426227752e31c559fb30d1e00da4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.8@sha256:b55853ebcff9a8792f6dee72c7bc666f31584866ef27dfbac20f20617bc6ec0b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.8@sha256:78b7a873f80a40b61809e9e038a11ae41c57f89553e2e125b413adcdaf8a9690` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.8.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-develop.7

<!-- source-commit: 28aec16728a7d586668b562244d8b11719e5cb20 version: 0.1.0-develop.7 -->
Published 2026-12-23. Archive SHA-256 `2f322328a94c050fc30b07dd0307070a981a539cfde51ff060420f6f438d7584`.

- Change: Merge pull request #4 from nirmalnr/first-admin-org-id
- Source: [Centre-for-Open-Societal-Systems/participant-registry@28aec16728a7](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/28aec16728a7d586668b562244d8b11719e5cb20)
- Changes since 0.1.0-develop.6: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/30dce2864acd25f8b9bb07c352a1b12ce6d19d7a...28aec16728a7d586668b562244d8b11719e5cb20

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.7@sha256:dae4f1713e5a21bf19e7205219ee6e0c9b0e8a75869176675160c06985cad7d1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.7@sha256:4224f8dc38ce424ff4465d91cb0e62cc258eec28437a2ce9b1d15b30103346c1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.7@sha256:0fe1bb3db9d8debc00633926967db838e320de3226299c55347caedcfb92006b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.7@sha256:0fe1bb3db9d8debc00633926967db838e320de3226299c55347caedcfb92006b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.7@sha256:2877d14c17cabac8a10ed28c91c365af8ffcd74375ce9b9b9600fc8175a784a8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.7@sha256:8148c3d3fb9a9c4cbd362e9a478431066c524a4a7b4e322605db33d825423c61` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.7@sha256:441488d6cdbbae173e1d20f5a3e89408c6199ee18af15fa0ff65239c487e6007` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.7.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-develop.6

<!-- source-commit: 30dce2864acd25f8b9bb07c352a1b12ce6d19d7a version: 0.1.0-develop.6 -->
Published 2026-12-23. Archive SHA-256 `68fb0c2a727e744d773bbdf4e012da996785312b17bba00867041dd98184888f`.

- Change: Merge pull request #3 from nirmalnr/a2c-staff-api
- Source: [Centre-for-Open-Societal-Systems/participant-registry@30dce2864acd](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/30dce2864acd25f8b9bb07c352a1b12ce6d19d7a)
- Changes since 0.1.0-develop.5: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/cb2dd02e35d2e3be8871cf8d4cfb87865ad97855...30dce2864acd25f8b9bb07c352a1b12ce6d19d7a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.6@sha256:77641715e9295a33c78ab26de180ec94a543669de6353ee53725fa343ec81007` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.6@sha256:ee927c01da0c2d72e3bd3b1de00c388120f857f9a3d0b48b4300851bb5913596` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.6@sha256:049af831d12791ec448d4df3f3e3f898fff3a239b15fa9b5586a61a22ac3fa9a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.6@sha256:049af831d12791ec448d4df3f3e3f898fff3a239b15fa9b5586a61a22ac3fa9a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.6@sha256:27839c63bb824212fc8caa0e777af429820b0b51756482da33ad251f8ba1ed0a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.6@sha256:fa07632b974b00cd0adfe43b72823a744dd683fcb56b0221e36cb4931703a1af` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.6@sha256:ee496912a94c67fad975af9fe534aa4f58fe9be963cc859911fa620f276707d2` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.6.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-develop.5

<!-- source-commit: cb2dd02e35d2e3be8871cf8d4cfb87865ad97855 version: 0.1.0-develop.5 -->
Published 2026-12-21. Archive SHA-256 `985812957fec87ea343c12b649dbd9bcdb3cc6724ac3a922912aece24a0cb178`.

- Change: Merge pull request #2 from nirmalnr/first-install-history
- Source: [Centre-for-Open-Societal-Systems/participant-registry@cb2dd02e35d2](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/cb2dd02e35d2e3be8871cf8d4cfb87865ad97855)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-develop.5@sha256:10b1a66f5be9b895b80319284a2b7e5b8437ca534524d53fb5957cdeada4dffe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-develop.5@sha256:27f9e4155b5f3d7578fb3cd63676cad045d4e7a470b892736ddd9de9ed4dfaaf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.5@sha256:9760a5719e7d1b28be2aec417a01f4e4862796c26099320b1ee331b2d243e729` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-develop.5@sha256:9760a5719e7d1b28be2aec417a01f4e4862796c26099320b1ee331b2d243e729` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-develop.5@sha256:14a467fe9ec21beb05445ec7f2d4e691f694d90bb4ab8fb99a4bac15d10f90f2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-develop.5@sha256:74d200691df12c709e9356d5c7ab322bc459da09d08daaaefa9ed8be80a14b76` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-develop.5@sha256:2c4f7254a4475224d4958c3f9c6946fbe00461251a7d47279aa651a63fb52fca` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-participant-registry-0.1.0-develop.5.tgz -n participant-registry --reset-values -f environments/dev/values/participant-registry.yaml --wait --timeout 15m
```

