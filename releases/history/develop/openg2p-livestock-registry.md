# openg2p-livestock-registry: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.8-develop.101

<!-- source-commit: 9473897f47c1fc4065e755254bf443f33eeec02d version: 1.0.8-develop.101 -->
Published 2027-01-01. Archive SHA-256 `e28ece1a885e988dab2a0573f5767a0e96b250a36c030770b74f7d145bbbf34c`.

- Change: Clear an old estimated age when a birth date arrives (#428)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@9473897f47c1](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/9473897f47c1fc4065e755254bf443f33eeec02d)
- Changes since 1.0.8-develop.100: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/294582927551414a5144af2be21eca371bc99112...9473897f47c1fc4065e755254bf443f33eeec02d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.8-develop.101@sha256:68160409b1c7eb520285eb4b205512f6069b45f8e48047a3f313d7bf2c943b5b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.8-develop.101@sha256:510e80646ca9f4551046d5007751c2a8768dd5540dd3550e552fc14c30e42435` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.101@sha256:42a3a5030569b6572632e12b00faa8b010096d76bccd2ae9f41dfbd774af17a2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.101@sha256:42a3a5030569b6572632e12b00faa8b010096d76bccd2ae9f41dfbd774af17a2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.8-develop.101@sha256:8d38b3cbdcfe538fd43d6bbfc97c4b1ae970cf0c6873bbde799340721a86d5e8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.101@sha256:bf7902b8eee6e164e7a0be5863f619a0e86ea2b2e97128b34b3029bcb667268b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.101@sha256:76f88989b8c4fdb2320d8bac8faae2f5b754ba57ff421795d9411c7ffd2500a9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.8-develop.101@sha256:1de57d7737b4baf78f39396b6515e656873ac2a70fe72f1ad97e4ff1c5ba4994` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.8-develop.101.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.8-develop.100

<!-- source-commit: 294582927551414a5144af2be21eca371bc99112 version: 1.0.8-develop.100 -->
Published 2027-01-01. Archive SHA-256 `7f49ad176a9870a072892eb18441db7d945c1c17db4b243e0b540b8d6b251d4d`.

- Change: Show the farmer's estimated age in the identity section (#427)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@294582927551](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/294582927551414a5144af2be21eca371bc99112)
- Changes since 1.0.8-develop.99: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/82b4b8cc18c4078b5b4f750529ed377b942b6650...294582927551414a5144af2be21eca371bc99112

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.8-develop.100@sha256:7707c8c7a339fb3b1f8f2cb6e1dee98583f448e2b133cf2ad78aa051989240dd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.8-develop.100@sha256:fd7d46019aca0d2eb85b2dd9c724686ca35125c3f4f8fbb991bcdc30fb7f9ef1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.100@sha256:c81862520ad3d7e4c8a41f142454121852cf395ed35141439bca086a53109764` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.100@sha256:c81862520ad3d7e4c8a41f142454121852cf395ed35141439bca086a53109764` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.8-develop.100@sha256:48897143e9b8b01c9c6dd481eb5c8923eb9ddff68f1ea97ea5c78b62dd93238e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.100@sha256:8c04cf8a4a5edae5c340591dfe26e564f62fe5fbdadbbe357dc0078b50131cfb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.100@sha256:425b06dee176c61b89771f88c1fa91b971ee4bce909baa996677a8a3e44624f0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.8-develop.100@sha256:4580ae642ca9c66c4e5306173efcf4a71c86f272943448d2ea995da930b53c76` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.8-develop.100.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.8-develop.99

<!-- source-commit: 82b4b8cc18c4078b5b4f750529ed377b942b6650 version: 1.0.8-develop.99 -->
Published 2027-01-01. Archive SHA-256 `59907fdd7ef155f714397db1d6a5367d6fad6baffa608018831e3d1cc6339514`.

- Change: Repeat the staff screen build after a font download error (#426)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@82b4b8cc18c4](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/82b4b8cc18c4078b5b4f750529ed377b942b6650)
- Changes since 1.0.8-develop.98: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/9a81968fc2ed23350cca41ef2c979dcae19700bf...82b4b8cc18c4078b5b4f750529ed377b942b6650

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.8-develop.99@sha256:ad6fc1bd9b2f6db6b2e0c603a315f01fed51d601df12eae981f9f364e3d01781` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.8-develop.99@sha256:5413046e4b85590ebd64f20dd422e1928ebf7b56385b58fc292655d93a6fb81c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.99@sha256:53b73775b96cb269462e8deb5660492763e5b7682dd3b2dedebdc40fe10797f0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.99@sha256:53b73775b96cb269462e8deb5660492763e5b7682dd3b2dedebdc40fe10797f0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.8-develop.99@sha256:5d9ffb6e78adb6979ff628a3c82c5e01e73105aed18fe159e4d8d1cbaad91ace` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.99@sha256:56cb7276e57ad117aeda3e2364f786b199b7ed27acf9e5faa66a048273079ecc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.99@sha256:e9ad211525367bcdff63d86c938ce96afd9a300056d12415e2998a988579a51f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.8-develop.99@sha256:224c57941d1e87f69d21ec85692f96c748f545cea50a97758d17ee8617d6d585` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.8-develop.99.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.8-develop.98

<!-- source-commit: 9a81968fc2ed23350cca41ef2c979dcae19700bf version: 1.0.8-develop.98 -->
Published 2027-01-01. Archive SHA-256 `32e199c29037c4104695abdff3940fa8110b4e9815398c33ee7ead024103d4fc`.

- Change: Fix the helper images of the chart to an exact version (#423)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@9a81968fc2ed](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/9a81968fc2ed23350cca41ef2c979dcae19700bf)
- Changes since 1.0.8-develop.97: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2df7389ae5122441b516d7508db5a06502688f40...9a81968fc2ed23350cca41ef2c979dcae19700bf

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.8-develop.98@sha256:7fe90e42b132dcb62d113057d9faa093227e82e875767cf63108036cdf3e426e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.8-develop.98@sha256:0e8bb5e7ba211d397de5b0e9e8ec840913d454a1ece1c976282faf303150e350` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.98@sha256:16191169256438718dd48fcb6aaec7ff9f36d69cc716ba097d8c3e0beea5cf94` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.98@sha256:16191169256438718dd48fcb6aaec7ff9f36d69cc716ba097d8c3e0beea5cf94` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.8-develop.98@sha256:869774e2d6a2f015eee9e567f925778c2caceb37d7151ba6f4f7a713c378e06d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.98@sha256:2d04a7807bcf6812509559182f9ea898b2ccef4a725b4605b1f4fbb0ae2fb4d2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.98@sha256:dba88733b4e5b7dcfe174702629f7bb9a913b499028ccb3896c7be3d3168e9a9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.8-develop.98@sha256:a3e9f668b2a6c2021ed1509055ef1bea07988c9b69d423c6876ddf7fded30ffe` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.8-develop.98.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.8-develop.97

<!-- source-commit: 2df7389ae5122441b516d7508db5a06502688f40 version: 1.0.8-develop.97 -->
Published 2027-01-01. Archive SHA-256 `746bcff2578a5155849300276f3b493272ac2c0f9aa7b688bf503f8db80c424f`.

- Change: chore: raise the version to 1.0.8
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2df7389ae512](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2df7389ae5122441b516d7508db5a06502688f40)
- Changes since 1.0.7-develop.96: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/148975ec5e2841af6a0dfa53247449a8641e4a6a...2df7389ae5122441b516d7508db5a06502688f40

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.8-develop.97@sha256:508fe303f5374af7a0adbff3e0a6b72e82e24b746cb56e345f508fe0fa6daac5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.8-develop.97@sha256:b23e01ed8a2c9d48e59a802f8aef33f626cc7d2806525841f1043c61ce99ce2f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.97@sha256:db3dfc81d385a571dbd237f900d43cd26388539ccf8ae7bac54a1cdf40d79397` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.8-develop.97@sha256:db3dfc81d385a571dbd237f900d43cd26388539ccf8ae7bac54a1cdf40d79397` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.8-develop.97@sha256:35af0c3a03d72d925f059e5057682844396bee2e6e245f30fd3042f825bb44eb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.97@sha256:08fd73ccab4761c5ce87f8c054d7aad0ff7850d4082adb2606f06971275be3b3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.97@sha256:b657819b4d570f8f8738159d45710d95559d02224a58ad40d8ea95cc3b2748be` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.8-develop.97@sha256:d798481d28ee184b873ecab411bc89236cc431bf3dbd1e82696cdadd2aad4856` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.8-develop.97.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.7-develop.96

<!-- source-commit: 148975ec5e2841af6a0dfa53247449a8641e4a6a version: 1.0.7-develop.96 -->
Published 2026-12-31. Archive SHA-256 `d29e3cac943f07ca61453fe260bc4f048be0a33047b9788dad4d8db1bf4f9ac3`.

- Change: Keep idle connections to the staff and partner APIs open (#420)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@148975ec5e28](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/148975ec5e2841af6a0dfa53247449a8641e4a6a)
- Changes since 1.0.7-develop.95: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/e69e78cf6da18abe35444744add5662215bd9876...148975ec5e2841af6a0dfa53247449a8641e4a6a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.7-develop.96@sha256:b891355c4e47b4e5ea73997be092479dddf4a2bd3ee1d700f647cdcd0ff01208` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.7-develop.96@sha256:868e4975ba017de3cb27b1fbf5a0e04c58bfec792696accf325aa8e41f1ac41e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.7-develop.96@sha256:3fb9f5dd2055cecc6b1312c022b1275feab23522e60dcd3e3212cd8021ba5cfc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.7-develop.96@sha256:3fb9f5dd2055cecc6b1312c022b1275feab23522e60dcd3e3212cd8021ba5cfc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.7-develop.96@sha256:4a936a9570c52dd005eff542549c199052e048409ab05a6f1a78f23320f2f220` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.96@sha256:7ebad162f8d27c60ded1a81c142215ead887fe9830469810d23f69771b6ce222` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.96@sha256:4062c10c3b75a3bf866ad13c3f5655d08c6c0763a5cc349edbffa991a408b897` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.7-develop.96@sha256:eba1b069ad20e6f9d207e1e57a646e0df5c5044ace762fd111f2a529df55de2a` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.7-develop.96.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.7-develop.95

<!-- source-commit: e69e78cf6da18abe35444744add5662215bd9876 version: 1.0.7-develop.95 -->
Published 2026-12-31. Archive SHA-256 `e601d354a4242edba281385f13811abc99371c68fe63cc2d0e85b7c39c1b017e`.

- Change: Suggest the expected calving date, and keep it when somebody changes it (#419)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@e69e78cf6da1](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/e69e78cf6da18abe35444744add5662215bd9876)
- Changes since 1.0.6-develop.93: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5d56bc8e2dab73df6cc1532b164903c8921c9228...e69e78cf6da18abe35444744add5662215bd9876

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.7-develop.95@sha256:5a217fc3967389872b3947af29ce2f2d12c5813b2639d8b7ee8b2d279073215c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.7-develop.95@sha256:4f504aa11a6aa5973225519d8dd57320dd97d526c1175360c82ad3312ed25092` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.7-develop.95@sha256:5e064f9c44102ca7dda0181ab25a19caf42d082a73e002fe5540322c3935b210` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.7-develop.95@sha256:5e064f9c44102ca7dda0181ab25a19caf42d082a73e002fe5540322c3935b210` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.7-develop.95@sha256:c710fda524462bb2194d86f27b93b750b6697a05e272cfd498570fdb57585477` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.95@sha256:cbfa1258d4c7ae18733e9d763c8ace735e14136238416df05e902e8874e5e6d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.95@sha256:4716ae5cf825082f581ec5eca38fb115a7f90e22a8bf63fb97f0a67adf06d619` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.7-develop.95@sha256:291544cf8e27442c3bbfab582840e88a9ba2690915470524f8ce9b5013bb9e43` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.7-develop.95.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.93

<!-- source-commit: 5d56bc8e2dab73df6cc1532b164903c8921c9228 version: 1.0.6-develop.93 -->
Published 2026-12-31. Archive SHA-256 `ba7cfd8941e736ede85dd04c4ff6aa90dea88ccaf755afb1ecf3aad1843bb309`.

- Change: Keep a cleared date empty instead of filling in today again (#417)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5d56bc8e2dab](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5d56bc8e2dab73df6cc1532b164903c8921c9228)
- Changes since 1.0.6-develop.92: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/bcf5a2536e9164a4c37765e30dd9c29ee8b9e3cb...5d56bc8e2dab73df6cc1532b164903c8921c9228

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.93@sha256:f19adacb955d72b13588ac662b6fc576e147f08607e9af823df45e3517389c2e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.93@sha256:eec966d0a83a71dea7150603df4d203f8f6000057197a0df5960f384557ec0bf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.93@sha256:c4bf7c58ba765645ee5e14023872226da2a50e2c3c5c20f4f7ece5deaf15c512` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.93@sha256:c4bf7c58ba765645ee5e14023872226da2a50e2c3c5c20f4f7ece5deaf15c512` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.93@sha256:57309132c4951a4fdfc361adc1340b583a9b20ade1c469b9e9cb0abcbafbd480` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.93@sha256:e56ea56bfdc824bc5eb551142ebd2ed4b504b2a72a8af709574352f9e8962f54` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.93@sha256:5c1e7fd851ba000ccf9c1a70eb6500ab5f8115d392736b2f2b68fbbff99b774e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.93@sha256:34aa7d8b8f82213c5cf4a2431727f6357831d0afb61cce61fcbd3f74ddb0433e` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.93.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.92

<!-- source-commit: bcf5a2536e9164a4c37765e30dd9c29ee8b9e3cb version: 1.0.6-develop.92 -->
Published 2026-12-31. Archive SHA-256 `e3050ded3d2d208c4712dd4efce369c4d40a7879a4f8a2abe1526ca17fa3a5f9`.

- Change: Hold Save while a date is outside its limits, also in a row window (#416)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@bcf5a2536e91](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/bcf5a2536e9164a4c37765e30dd9c29ee8b9e3cb)
- Changes since 1.0.6-develop.91: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/0d55e30e4a9b42b2cbad0fa9a6f83e28fbf1ecdc...bcf5a2536e9164a4c37765e30dd9c29ee8b9e3cb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.92@sha256:ec852ada42075d612553a971fb9df65178c07ddae7cf0dae5ed8bc2f050e5608` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.92@sha256:3bb39119034094978cc7d9ca76b39b476c54cca179fa33db182abc3756c642e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.92@sha256:d9ce6ea3908d4cae231e87e32d24d968ecf1b20d7c5739bc01dd7adbdba49187` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.92@sha256:d9ce6ea3908d4cae231e87e32d24d968ecf1b20d7c5739bc01dd7adbdba49187` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.92@sha256:1ed79344b1c664c5d45326d02f22cd40eddf0a3571f86b8a9765fcbef5c25271` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.92@sha256:c2789e804b5557a83b190013ef4b663f0c2142d1d5a2d482af7134942e3bd769` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.92@sha256:7a2f1a5a7df353a5085249e881285d79328e06819391869114699de40d425bb9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.92@sha256:7ec40053cd7cb8938b923b27cf968b9f3d1efc9bba4d25d63aae3a8e0f516f22` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.92.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.91

<!-- source-commit: 0d55e30e4a9b42b2cbad0fa9a6f83e28fbf1ecdc version: 1.0.6-develop.91 -->
Published 2026-12-31. Archive SHA-256 `206a6eedca8e9fc9f94fdc3cda9efa0326f559e475ee4019947ba27b8daee01b`.

- Change: Pick Gregorian dates and show the Ethiopian date beside them (#410)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@0d55e30e4a9b](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/0d55e30e4a9b42b2cbad0fa9a6f83e28fbf1ecdc)
- Changes since 1.0.6-develop.90: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/73998894dc4862c8e0b29e56a9c26b0a91e25f7d...0d55e30e4a9b42b2cbad0fa9a6f83e28fbf1ecdc

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.91@sha256:70705f758369fd14c56a3e1821dc47e18fe31622235f78c51a3d561323f4144d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.91@sha256:396dccf04091cd1267f2d0b7b697df1bbc86ec3255b5190a79690fc84b1f3239` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.91@sha256:2a545cfebe58f3b609db4ed4f27b9e05d24c7d936f503fe075e787db843e193e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.91@sha256:2a545cfebe58f3b609db4ed4f27b9e05d24c7d936f503fe075e787db843e193e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.91@sha256:5932e1c0e6940718e16aa6e5a2bbc5322cfe88f21a7fcdd87e0781137daaca2a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.91@sha256:f00f6126d95710dc963e38f7fa0d66cb4a5b78ea929e6f337410d4ad7bfb25b0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.91@sha256:9a7e325a2320df5ecea37a8166f7310535d4ca8f3ca58beea5e531f3091afba5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.91@sha256:c3c869156e7caf6bc63716a10dc88b01eb7d6e43b7807d01d6f314903bfa1a03` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.91.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.90

<!-- source-commit: 73998894dc4862c8e0b29e56a9c26b0a91e25f7d version: 1.0.6-develop.90 -->
Published 2026-12-31. Archive SHA-256 `e3e13b4e3ab82845a8e88ad473427c123ea04f41a8889849327ec68a428be5ba`.

- Change: Take the worker's connection setting from the chart on New Dev (#415)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@73998894dc48](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/73998894dc4862c8e0b29e56a9c26b0a91e25f7d)
- Changes since 1.0.6-develop.89: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/3a6ab4337def52cd2adaa326e48d93b4c9d5a74b...73998894dc4862c8e0b29e56a9c26b0a91e25f7d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.90@sha256:88e9e0bdbfc318a676e32e00e746024903ea4c72bd13d79345aeaf77b46654dd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.90@sha256:005c060b88f9bee51fb2a8a79299268f6bd1f85074f34c971d55a09869845efa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.90@sha256:bf2b681a2f35660e3ca316c881b847ebbaaa09d4da5c7dd3890fff769b85cde5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.90@sha256:bf2b681a2f35660e3ca316c881b847ebbaaa09d4da5c7dd3890fff769b85cde5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.90@sha256:eb7c4c93629a9caea1c19cfbc2db9ab311cd8730ae15b20c23526d9823e7baaf` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.90@sha256:f3debcd302094b8811df636b5f9905d4e925544ae59788d5a65fa20f4f954ad0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.90@sha256:cad6231c94dd92b6499e0c7a197482710d35997b744770ba4d2f260ceb9e68e4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.90@sha256:829b440d81bdff2f0c14cea5ceb238ba48133c7896992ec93a0760711ee7a655` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.90.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.89

<!-- source-commit: 3a6ab4337def52cd2adaa326e48d93b4c9d5a74b version: 1.0.6-develop.89 -->
Published 2026-12-30. Archive SHA-256 `f6b371016ccb373e1e7fd37b72463be830f22712e709297fad68033b54f8422f`.

- Change: Promote a branch with one choice, without a pull request (#414)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@3a6ab4337def](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/3a6ab4337def52cd2adaa326e48d93b4c9d5a74b)
- Changes since 1.0.6-develop.88: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/ffd6a75d5acbef3b709119aa51c812773823db54...3a6ab4337def52cd2adaa326e48d93b4c9d5a74b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.89@sha256:3bebd55e514addb595a13ecfabea94e262b4cf16479f1266679570a1afa6095f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.89@sha256:99d8fd27cf315efd0eebd3a3f2130d9058639d5c3bf11262311a305ee7d667f9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.89@sha256:2d102cf5a4e6dd50e9a5ac2cecb908517dd76eb5884d5a20e265989c2c27f502` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.89@sha256:2d102cf5a4e6dd50e9a5ac2cecb908517dd76eb5884d5a20e265989c2c27f502` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.89@sha256:822a76ff04c106ab148c427c2f0609a0010b53c821bb1375811591c0c4526215` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.89@sha256:79cf045267eb9ead5b97a907fbe23c84af1ac8ac3e81d846a3197e21d40c2f24` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.89@sha256:6fdf515214a1810a2f9b265c4f5e8d4dd2f2ac9306a204d5d123cc379d0695b0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.89@sha256:f1412ac9bf35ef4901e42c3d8264d1d12419c9f2f0f434b81160f59a502efa20` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.89.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.88

<!-- source-commit: ffd6a75d5acbef3b709119aa51c812773823db54 version: 1.0.6-develop.88 -->
Published 2026-12-30. Archive SHA-256 `1cb49568f2f80113ec03eddb309b235086762e563eb8f8336d87a148cec0f1e7`.

- Change: Say in plain words why an imported row is refused (#413)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@ffd6a75d5acb](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/ffd6a75d5acbef3b709119aa51c812773823db54)
- Changes since 1.0.6-develop.87: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b4b8afdf95a025a3b480a6a65d5ce3c4e5a2c099...ffd6a75d5acbef3b709119aa51c812773823db54

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.88@sha256:c50f72220ace764a45cb1711d6e4335f1d347a362234aa6b1f26ee061c713302` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.88@sha256:421aa3fc616343f67c9df4179b6de9d1462ae8ac51b6ffb5894832e036947606` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.88@sha256:c240bec7814f6cef7312410e6b7098ce62614cddc61dbf0a09f2f37c0d0d2879` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.88@sha256:c240bec7814f6cef7312410e6b7098ce62614cddc61dbf0a09f2f37c0d0d2879` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.88@sha256:d78ffbfe94fecfd070f21bca647776654f969639996558f228077f1da28ed58e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.88@sha256:e115b1dcac1067c7d5b79c8560161ffc027358ce3770230336d987378cd8e730` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.88@sha256:ac4359530e5298e5e96a5eff832d1e35363a2b863105feb68344f3518402f949` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.88@sha256:1c53a77ecf1df5835c94a8ac772e91ece40a28e9d64db673448f4c21a7a64c0d` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.88.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.87

<!-- source-commit: b4b8afdf95a025a3b480a6a65d5ce3c4e5a2c099 version: 1.0.6-develop.87 -->
Published 2026-12-30. Archive SHA-256 `c69fba47cf57258cdfb47d5ef9e79dba63a32d7c590a50833ab93f6808e495a3`.

- Change: Livestock: remove the Audit tab (#361)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b4b8afdf95a0](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b4b8afdf95a025a3b480a6a65d5ce3c4e5a2c099)
- Changes since 1.0.6-develop.86: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b8407f98023563e59263bf389771912faaa98bc8...b4b8afdf95a025a3b480a6a65d5ce3c4e5a2c099

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.87@sha256:752fa4e83f9cdd2a2d49aa1103de583e87b26cabcfa24646d4ba1002e6aa717d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.87@sha256:94a5fd7de4395017a25bcd24ca94fa3b5e0097c421732e304cf97517d1e6e82c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.87@sha256:8d5c5210b6b05be16b42c52922d80829af38a268afd8a6f9de79cbbe03b9b765` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.87@sha256:8d5c5210b6b05be16b42c52922d80829af38a268afd8a6f9de79cbbe03b9b765` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.87@sha256:f1b3f23f44cdb0e25930f8dfa18a25e135f3b78e1b3379e19c2a64eeb8fffe6a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.87@sha256:c9bf77613878f1363aa6f9c947f26ad2412d840839cbd0abdc7ea37fab53f529` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.87@sha256:fba0cb95855b6e4f0f621bef439944939089f645e10d2f6ab0afaef06938114f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.87@sha256:eeb401b86490016f4e12afa3b881eb3ab948de5ce1d1f19297cfe9f64e443397` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.87.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.86

<!-- source-commit: b8407f98023563e59263bf389771912faaa98bc8 version: 1.0.6-develop.86 -->
Published 2026-12-30. Archive SHA-256 `ba7b64db2a0229edaf9d390debacd6e02f1b97ead4a0410489820133e767b48e`.

- Change: Livestock: tell the approver when the farmer is unknown, and fill an empty FAN (#409)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b8407f980235](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b8407f98023563e59263bf389771912faaa98bc8)
- Changes since 1.0.6-develop.85: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/ce6f5c8d5c779adf5ce79f4f570b2d1bed5b5ff2...b8407f98023563e59263bf389771912faaa98bc8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.86@sha256:e227a869353f89f5afacfdff476df52456590d377a64de6ab4e9a09a877383b4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.86@sha256:ae92aa67aa3122ddab387826edf1f2b0e0cc5da346c9b9ba23dc93b02bb15842` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.86@sha256:d0bc55f50b10b1534b52846a4963baec39be35f25f672a7a09f017adfdd357a3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.86@sha256:d0bc55f50b10b1534b52846a4963baec39be35f25f672a7a09f017adfdd357a3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.86@sha256:03a6cd56e6f32bcdcbde9ac1d64b8af2df08fbf20dc887474fde224f231e865f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.86@sha256:cd3662e6c140e93a466cba95ad710abe477395e96ce7f626a98d1ee72d5cc418` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.86@sha256:5c39a68b4776c2a04de57c8e5343b1e7531a3e8105af0e265e22a9bcf4a97f64` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.86@sha256:e9f65a3628fe7e046374fffa144b8b9e655e28fc286211115c83c27ddc1292a2` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.86.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.85

<!-- source-commit: ce6f5c8d5c779adf5ce79f4f570b2d1bed5b5ff2 version: 1.0.6-develop.85 -->
Published 2026-12-30. Archive SHA-256 `de341ccb89f9dc6255bfdbb5674841fcee6fd4fa1834f685a936c4699ea36159`.

- Change: Stop the endless redraw on a date outside its range (#408)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@ce6f5c8d5c77](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/ce6f5c8d5c779adf5ce79f4f570b2d1bed5b5ff2)
- Changes since 1.0.6-develop.84: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/3de9ca85566139669192c6900224457e0a088c46...ce6f5c8d5c779adf5ce79f4f570b2d1bed5b5ff2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.85@sha256:88255bfbdbb7bcde3c1b7ea6d4cad61a686e217fce93d75bf3bcff97330697dc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.85@sha256:f5ceec1bee998c8fe1f48a45fd35d692104f54a05e93084b07e1bf696e1d5eda` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.85@sha256:1143d5093013b25d6bddf0e6695ddc8486a04d4983e3b2a422529b43ee107229` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.85@sha256:1143d5093013b25d6bddf0e6695ddc8486a04d4983e3b2a422529b43ee107229` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.85@sha256:ab132436b85d578d8d31fcc3874251bd804e3ac40594c75fd56c96b0658cfa15` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.85@sha256:bcc60c1b2e7828b0cc9a91ce7f373e17b1c2aca860bc899d7c27138360f90751` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.85@sha256:25c3db595cef2d54a54d0355d3d15db72a0e2980d3a96d7dd0da8a556bc65dd0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.85@sha256:cd745302aa149a12143c701461e37159f7157f219c75d80d2a15673a18528f59` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.85.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.84

<!-- source-commit: 3de9ca85566139669192c6900224457e0a088c46 version: 1.0.6-develop.84 -->
Published 2026-12-30. Archive SHA-256 `055d113b356bf0139e48c52e7a625b03ab4b62c63523714193404be3a61b3c69`.

- Change: Find the sample farmers by FAN instead of FIN (#405)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@3de9ca855661](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/3de9ca85566139669192c6900224457e0a088c46)
- Changes since 1.0.6-develop.83: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fa8dc3ce5be6c65f194e29b9f92ad1b51928fb28...3de9ca85566139669192c6900224457e0a088c46

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.84@sha256:897cbfd22b8261ba1ee6b17a21b35062e094e4948e547becce41bf50bfd7520c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.84@sha256:f28a8b32884160b3b5edf07702389f8f4acc429cb85fe2a229f49b487a9b001e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.84@sha256:20a75ebca1eecf9dd88d070c93f2d4a3ae7babb6b928eea5fcb45450c1ed0a9b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.84@sha256:20a75ebca1eecf9dd88d070c93f2d4a3ae7babb6b928eea5fcb45450c1ed0a9b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.84@sha256:5bdf03280d943d3180383ec2a985019fcff313d53a951adef1f54388e7e8ac93` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.84@sha256:9c82ff992bd6afd13e4378457f8522d83ea803039189a5d1ee8f6fc804ac89eb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.84@sha256:a40f395b47b91983928b9a84a8e28142921223e3af7fbac457d15e2c797d5cae` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.84@sha256:380acf6722a25579a9544168c1433d1d27715df5fc22719acd9e6bdd0dea3721` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.84.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.83

<!-- source-commit: fa8dc3ce5be6c65f194e29b9f92ad1b51928fb28 version: 1.0.6-develop.83 -->
Published 2026-12-29. Archive SHA-256 `f38433f2320929d76690e491da4f484a6b55f6f10b398b54fafe1c70ce74933b`.

- Change: Answer the farmer messages with the reply template already seeded (#403)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fa8dc3ce5be6](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fa8dc3ce5be6c65f194e29b9f92ad1b51928fb28)
- Changes since 1.0.6-develop.82: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/30e93a494119bcc967c271d7566d1d3f48ef7f7b...fa8dc3ce5be6c65f194e29b9f92ad1b51928fb28

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.83@sha256:6a3d8832d184fce208176d2b359434522fc0a2fcc0afe09a8bab89a27c3be02e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.83@sha256:98d3182d447a7d222799e111065173e049dc972c0878cbe64e14d65fdc82976b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.83@sha256:196aa65414df2afeff56c4781aba08f0c0cca13b619cf82a4d063f8d54cf75f9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.83@sha256:196aa65414df2afeff56c4781aba08f0c0cca13b619cf82a4d063f8d54cf75f9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.83@sha256:e85371a7e27af479d150e6c0f252e7c3c739a810fd22b1ba1c132cc33df1e9de` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.83@sha256:d26b61c11ec74fd2394850a7dfe914a92f1880c3aa2a798b48d0346f8a2b0149` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.83@sha256:fb05f45be54286fd609f989850bb92a3b3be6d9c9741b264915f2aa1e0fde153` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.83@sha256:cf79fd17c4d8f71b6b723d7cc1c574f0b7b0b42a8e13a3674dacfebb7a9c5dcb` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.83.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.82

<!-- source-commit: 30e93a494119bcc967c271d7566d1d3f48ef7f7b version: 1.0.6-develop.82 -->
Published 2026-12-29. Archive SHA-256 `9c46178b4099d84d5439f993ca58e2e901380c679d72f6cedb92b928a7fd41d3`.

- Change: Remove reminder emails and outbreak alerts (#362)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@30e93a494119](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/30e93a494119bcc967c271d7566d1d3f48ef7f7b)
- Changes since 1.0.6-develop.81: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/585715bc6eccbc4934c26bc8953fa5925854dc2a...30e93a494119bcc967c271d7566d1d3f48ef7f7b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.82@sha256:7ff5d331d901ee77e73ef9ed4653e311983c2ec93b7c559389848874a7a4a70a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.82@sha256:9cc86bee93146cacf1a46c211224069661d637d51ba292816a57cd334f8b184a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.82@sha256:105e56418f7b7dbce6585181e72af4745df6767d9ed01326c469d6ef62cd8c3f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.82@sha256:105e56418f7b7dbce6585181e72af4745df6767d9ed01326c469d6ef62cd8c3f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.82@sha256:aa58fa2a789a7cd2d85f5d601fb49969fd01d9803d8992cfde293e9d8fedc678` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.82@sha256:aaa56f3336750de184937a370ae581f502d187e698c6463bb5068b1b0816c20e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.82@sha256:d5b8fb0e36b310db1417ebec40312b62ce9a4f3cb4f6a3684e9a687d0308f57d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.82@sha256:3b8b0e662279466fe1c790aab2c9a80753bc562cdb86fba9556f11f8d4b5f277` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.82.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.81

<!-- source-commit: 585715bc6eccbc4934c26bc8953fa5925854dc2a version: 1.0.6-develop.81 -->
Published 2026-12-29. Archive SHA-256 `46d377290cebde760045d2b44a1a8c28fb59c1e0b67517aa18b6ab5c718b3fee`.

- Change: Remove the unused approver resolver secret from the chart (#397)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@585715bc6ecc](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/585715bc6eccbc4934c26bc8953fa5925854dc2a)
- Changes since 1.0.6-develop.80: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/29daa0476c5afa953f991f1a6433913c39aa669a...585715bc6eccbc4934c26bc8953fa5925854dc2a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.81@sha256:b097713cba93aa9db6b98edbb2370468eb850baa94a4383e26aa5395cdaa49fb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.81@sha256:f8e92691e7557849738852f8f8123a9edd6124e7edf6cb82e318ae7873aa4a2e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.81@sha256:8055d2af7b68777beb3f63b350954b4971d5a69127a4774a48f19e93864c52c8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.81@sha256:8055d2af7b68777beb3f63b350954b4971d5a69127a4774a48f19e93864c52c8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.81@sha256:302cd49c042b8ef7f25789ccd467acfde8b93909330121d74ed5a91ae9fb8e0c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.81@sha256:9fbcca20af4ea0c907583b434b6df00ccb379bc792c7f50d18b069487e440e3a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.81@sha256:3d8bcc01b647288f0a7acc51aae3af2181997617fc701dc17253ad600f2e9df1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.81@sha256:9b96ca1cf9b2b37d2e3ec640515fbcebe300d9398129c85ead9c91a1e65672d1` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.81.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.80

<!-- source-commit: 29daa0476c5afa953f991f1a6433913c39aa669a version: 1.0.6-develop.80 -->
Published 2026-12-29. Archive SHA-256 `a46ddc96ea648803b859e5c0e3dfd88c07de87f0948201053bf6e2931c11b6b9`.

- Change: Set staff UI keep alive timeout (#395)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@29daa0476c5a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/29daa0476c5afa953f991f1a6433913c39aa669a)
- Changes since 1.0.6-develop.79: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/1531ef9a09d9e5a5b1ee969b83754f1a4eb874da...29daa0476c5afa953f991f1a6433913c39aa669a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.80@sha256:e58f12a5e71140fd15cbf8ed6220c6ca825ccf1eb0133c07141f391091525db6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.80@sha256:9a4c223121b030bf10c2d34d1dca70ed01b1b358329d02b4a8f079e4c3c1b751` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.80@sha256:06cd42ad3359a13f97d954b44e6d238c3eb82a94649a20b5bbde944bed879976` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.80@sha256:06cd42ad3359a13f97d954b44e6d238c3eb82a94649a20b5bbde944bed879976` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.80@sha256:278d1fd500af196d905e42787308ef27f7c0547a1a463beaee5b5b512d1f99ff` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.80@sha256:89225965923526001aa4058b9470e4b880ea139916d42c0d0dc834523588f916` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.80@sha256:2f2f4d237992bda591301354d6bda5cd21e9900115391087c09c5b612dc54991` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.80@sha256:af96f9fed2bbcc9d3c99fde283020f77881b46e41e9291f8c76fb37ee5d73820` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.80.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.79

<!-- source-commit: 1531ef9a09d9e5a5b1ee969b83754f1a4eb874da version: 1.0.6-develop.79 -->
Published 2026-12-29. Archive SHA-256 `b673ef4287d67c57a00abc892c336f547407b0df0ee53f768e170c1aee985619`.

- Change: No event dated before the animal's date of birth (#371)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@1531ef9a09d9](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/1531ef9a09d9e5a5b1ee969b83754f1a4eb874da)
- Changes since 1.0.6-develop.78: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/501dbaf9d9a2eb9aade5c5480a0fba7318aaf3ce...1531ef9a09d9e5a5b1ee969b83754f1a4eb874da

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.79@sha256:748157b41df884b318e8925c1ff695367205b41203a4b2fcd6704905d726316e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.79@sha256:ec39561bf5f5e9484acc5c409e16d0bdb4102766d8e8253cc343df8a91f74dd3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.79@sha256:e16efc8050bfcb054734720cf0a653a8df7a9881985948cf2108404b81b36e15` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.79@sha256:e16efc8050bfcb054734720cf0a653a8df7a9881985948cf2108404b81b36e15` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.79@sha256:3f9bd9c857a53924728da694bfc05eaf4d6b05f86a336267e7f684c727b45dcf` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.79@sha256:af187dc098011c6bf41098037ba439fd1f1baf26c8ebb6696ad7538197c78046` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.79@sha256:431a5c8a12ae1f52375ce0486b249672b0eae42d823cd1c60805c3016be5d569` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.79@sha256:c98af30641a71ccb532004b2e68d19ad18faf9fce884e10e5122dd54523ff247` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.79.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.78

<!-- source-commit: 501dbaf9d9a2eb9aade5c5480a0fba7318aaf3ce version: 1.0.6-develop.78 -->
Published 2026-12-29. Archive SHA-256 `21b1b65cedb727a61c850b6c6fe4feafd969a849f8568e0adbd4aa0d9330c420`.

- Change: Pin openg2p-data 228300d (#120): ARTI header logo 32 px (#370)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@501dbaf9d9a2](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/501dbaf9d9a2eb9aade5c5480a0fba7318aaf3ce)
- Changes since 1.0.6-develop.77: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/e0088b133632c08667d2885b0a1d35135c762fad...501dbaf9d9a2eb9aade5c5480a0fba7318aaf3ce

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.78@sha256:7c65bedf15c96dbeabdbc73a301f1e69aca9017ac37fd970f22fb94ce3145941` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.78@sha256:5c3ff6c31bccc43e7113f54770cb225e4c8b550bcd533e10dd389ca33b209e7d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.78@sha256:b71800b95776e4ad270c0a11cc5779eeb11b7111f7acc308fae05328d7ca400a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.78@sha256:b71800b95776e4ad270c0a11cc5779eeb11b7111f7acc308fae05328d7ca400a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.78@sha256:8707a6b7b9f835506f99b7c3e6a48170df7fa2917a6559b7c30de2a684d467da` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.78@sha256:a377a4c4fd8a8dc672f4e547d8f7985190da61f6cd0bbf44ca41c51c71fb7c49` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.78@sha256:2d41b676fe51cf98addca1820cd48a59c5897b085d6ef97cb9774378965461da` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.78@sha256:36b9d022ac2731e46b979f746cb05f3ce198273be6d5d8f12098c6472b592275` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.78.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.77

<!-- source-commit: e0088b133632c08667d2885b0a1d35135c762fad version: 1.0.6-develop.77 -->
Published 2026-12-29. Archive SHA-256 `d19f1fab9a9331896ec5ff4a1a844c2b7fdaad587bfeb2653b060257dcf185e2`.

- Change: Health events: missing words and Yes/No in tables (#393)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@e0088b133632](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/e0088b133632c08667d2885b0a1d35135c762fad)
- Changes since 1.0.6-develop.76: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2d484d7ca6ba4279d58e6de372ccb4203f227d06...e0088b133632c08667d2885b0a1d35135c762fad

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.77@sha256:69706ff0c66bb5de6bb152c7b8848cf4678f9b7af3c09363b448b5d25647a895` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.77@sha256:fb02ccba2047f63aced1a5c1b3bdd6a09575b488426a5436ccd202a6d8b89202` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.77@sha256:368e7a7410b67b439eabea545ca152331b2a287f3b3f6aeb42ff472f6e16ce73` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.77@sha256:368e7a7410b67b439eabea545ca152331b2a287f3b3f6aeb42ff472f6e16ce73` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.77@sha256:8a6659236e3305257a008c1a4a9f534b0e02ec8a13a0e4456a5fdbbcf73ae5a7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.77@sha256:a4ddeb149a0a7fe882656e7ef7dc7fc1ac83b360933a448aa739db0a63325e53` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.77@sha256:d687ed9a094b152e170337107f83a94cd76624a8e6c447d3e5c252b0dc55a414` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.77@sha256:6d9e538e61317eb3a012de44f02fc0de538f2810fcf448c4c91263182641b574` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.77.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.76

<!-- source-commit: 2d484d7ca6ba4279d58e6de372ccb4203f227d06 version: 1.0.6-develop.76 -->
Published 2026-12-29. Archive SHA-256 `aba2fe26cb0f04144c45651c2ca38e33fbe04c935b5128f39a5aa9561f0f541a`.

- Change: Add a manual promotion workflow for develop, staging and main (#391)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2d484d7ca6ba](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2d484d7ca6ba4279d58e6de372ccb4203f227d06)
- Changes since 1.0.6-develop.75: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/44cc2d951a7026205b4f404c1bca606cb05e5a1a...2d484d7ca6ba4279d58e6de372ccb4203f227d06

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.76@sha256:8916c870e7b246ba1aabecae431f9b94e0628929903426a3e313d1bffd38b145` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.76@sha256:2b08219f6c7c0e2b0679049cceca1c09c8cd2015fc46aac35b9f88b3effb509e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.76@sha256:18f2fe03214365d1d95510782584a8376000bca9ccb6109e11142af0312984f6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.76@sha256:18f2fe03214365d1d95510782584a8376000bca9ccb6109e11142af0312984f6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.76@sha256:717456df8d430e9e35192b195b23834705a0a05f3e156dc5048e60c7e877ec7c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.76@sha256:51fd7e07064864ea22402c6a87dc122f1cdee8058a7f83ebbd3415c340baa713` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.76@sha256:6fe5ed8720e03b85a8ca908b44bd74ef8c7b57d8aaf1b7db894c3bbee83781d8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.76@sha256:d62f9864d743d6e337a30a2b40b6ffbfb1092199d9046fa9937d3c1e15ab5094` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.76.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.75

<!-- source-commit: 44cc2d951a7026205b4f404c1bca606cb05e5a1a version: 1.0.6-develop.75 -->
Published 2026-12-29. Archive SHA-256 `e926ca555323d3363eda471240e6099d462bdf168eed004e80011a102eda8d7b`.

- Change: Merge main into develop (#389)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@44cc2d951a70](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/44cc2d951a7026205b4f404c1bca606cb05e5a1a)
- Changes since 1.0.6-develop.74: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fcc90fc61736e9902140ba63f15fcd6b02c672d4...44cc2d951a7026205b4f404c1bca606cb05e5a1a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.75@sha256:8f095876b5303e041f0ecd125c6e83b3f78461b4ff2beb29f4179a6d149f2ae4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.75@sha256:e1e8e807d2fc17fe84868b830311b41dd9ad906f39cb81615770200f59b738b8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.75@sha256:f33930da5279767432cb12830b5265d61043d89a3601d707ac6d9bc64ce53c67` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.75@sha256:f33930da5279767432cb12830b5265d61043d89a3601d707ac6d9bc64ce53c67` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.75@sha256:2da2b99d61622aad036f20a9d9af2db4cf8ea17338151d4e83b7a62b679d80c2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.75@sha256:a2ef02c55ad62ac5789b3447835642991a0a1a44ab9d85762799998f84d83f77` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.75@sha256:b7e7226bb20c7ae80f7b458cfbff189e91146b5d47a10e276bce677617c8266c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.75@sha256:9245360e9a12448ef9e687c7d2641d820d13996a30606bdd33b134703a7bf553` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.75.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.74

<!-- source-commit: fcc90fc61736e9902140ba63f15fcd6b02c672d4 version: 1.0.6-develop.74 -->
Published 2026-12-29. Archive SHA-256 `e93cdce34fe2e0d5f8ae6337780b1d7048395935d48d10550f408b6fb1f3d4df`.

- Change: Merge pull request #387 from Centre-for-Open-Societal-Systems/ci/rc-charts-main-channel
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fcc90fc61736](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fcc90fc61736e9902140ba63f15fcd6b02c672d4)
- Changes since 1.0.6-develop.73: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c36384cb7ae235e6fd57a89d1217681e649514d6...fcc90fc61736e9902140ba63f15fcd6b02c672d4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.74@sha256:120106b085114566448ffb9c40d0aecaa328f50054c508dd0eb63c18170bda91` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.74@sha256:820f76cfec02e00bd4db115ce4d47f26caf3620d3686e59f3f7f812de637a931` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.74@sha256:2f2fc2bc6b0a18d2f77451263cc0191139f3d380ca375d068597664542feb800` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.74@sha256:2f2fc2bc6b0a18d2f77451263cc0191139f3d380ca375d068597664542feb800` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.74@sha256:7a57255d251ed3c57d466a17d6639b307de8400eed5da67e400eb149d3778e6a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.74@sha256:7dd17a5747cde7bf9bc35c476108b40d129522d297920e091199405ba3f25e36` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.74@sha256:bf744f3d78be13e65aee77f5581444618761e3251e6b296f4c9c156a182aee38` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.74@sha256:8505f8c42700a07838a5110fb6a1e2bf906c3bacfa04853546d6ad694a85e0db` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.74.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.73

<!-- source-commit: c36384cb7ae235e6fd57a89d1217681e649514d6 version: 1.0.6-develop.73 -->
Published 2026-12-29. Archive SHA-256 `022f34be58e77a2866fba03f673d5b09b537c2cf6f28dd9acb06ebb85a492766`.

- Change: Merge pull request #383 from Centre-for-Open-Societal-Systems/ci/operator-groovy-quote
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c36384cb7ae2](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c36384cb7ae235e6fd57a89d1217681e649514d6)
- Changes since 1.0.6-develop.72: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a25c463cb6d13947e6567e302985522365e03e56...c36384cb7ae235e6fd57a89d1217681e649514d6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.73@sha256:ed4de9c915d5c1c2e14f6dd95be04f0f9ef2a53e820c60270d6b83d18641e001` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.73@sha256:dd577472a3ae4303e7de82dba4c0a0ae97083659591a47ab2cf923d62fc46380` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.73@sha256:927eb28f2aba9e7e018fe68d7b28f74e76fbf377054178dca2061aa70f51a3da` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.73@sha256:927eb28f2aba9e7e018fe68d7b28f74e76fbf377054178dca2061aa70f51a3da` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.73@sha256:270f3abed2ba5d2dd55f3854591787745c3ab952b9a6e9558af02e401a43650e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.73@sha256:376cc9f8b7c57c8e16dda4e8824867625f7e2de90a1fdbfb4d09f78928f4a44f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.73@sha256:d9ec7f6ad478d60d6a7edb2d94a52889835d41be013f9ca442883779ec3d5628` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.73@sha256:52251d1ed96abbfcbbecb19eac9f3685d02f6a6147f9f81e4fff050074bb7175` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.73.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-develop.72

<!-- source-commit: a25c463cb6d13947e6567e302985522365e03e56 version: 1.0.6-develop.72 -->
Published 2026-12-29. Archive SHA-256 `be5f44402bc83181dabbabcc5ccd8a4482df77678140a4aab1dd114ddbb1db62`.

- Change: chore: bump release version to 1.0.6
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a25c463cb6d1](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a25c463cb6d13947e6567e302985522365e03e56)
- Changes since 1.0.5-develop.71: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/e766539b15dd44be4c7811154f5b617dc9a68d53...a25c463cb6d13947e6567e302985522365e03e56

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-develop.72@sha256:d6b4027b388f50694623fe23585c0659dd0944927daf8c5c02329e50ec52c05d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-develop.72@sha256:fa012ab4b67c0c1a1cd8a80243963f24c8d73d11ac89bb088c7731953e092430` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.72@sha256:03b3fe84e052e62bcc30b1b9a896fe161da0443d0ab489af49a0a04120f34706` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-develop.72@sha256:03b3fe84e052e62bcc30b1b9a896fe161da0443d0ab489af49a0a04120f34706` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-develop.72@sha256:88a7080dae9611c5c303d50ee03bd58a5e4c140308f09418de39284fc209c2bb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.72@sha256:c72fc76661f95e09d3055d39bb67b2dd2bcbbb6986499e77a162fab897975e9b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.72@sha256:15ab65822abcda146bb11ac02bf6a7187afef6343b6fcaf7a6c1fa7e506f89e6` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-develop.72@sha256:eecdb7e2e93e5d996b3ffd1735538b7c8440e3cd3df665a96a0f5a74faa90b23` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.6-develop.72.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.5-develop.71

<!-- source-commit: e766539b15dd44be4c7811154f5b617dc9a68d53 version: 1.0.5-develop.71 -->
Published 2026-12-29. Archive SHA-256 `98d6edd1045a61d0dbc9022a2f67827af06161c128d117fa5baa71bc458265fe`.

- Change: Merge pull request #380 from Centre-for-Open-Societal-Systems/ci/prod-pin-1.0.5-rc.1
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@e766539b15dd](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/e766539b15dd44be4c7811154f5b617dc9a68d53)
- Changes since 1.0.5-develop.70: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1...e766539b15dd44be4c7811154f5b617dc9a68d53

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.5-develop.71@sha256:e1acbef558ef1a27699b74d9d5cb84e65248449e5e5639fc50627345688974d4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.5-develop.71@sha256:6d78b5ec0ed3f88c5a22ed43d5a65cb64bd9f986eff3b333a0d71aafcd88bc85` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-develop.71@sha256:77a572e123687c6e15d63526aedcdb15bab8e95d63e5ae600a1ee90efaffd93d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-develop.71@sha256:77a572e123687c6e15d63526aedcdb15bab8e95d63e5ae600a1ee90efaffd93d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.5-develop.71@sha256:b4ddc61437abc1db6617a73269936fd88f84ebebd604c54093dac94988f8c5b9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.71@sha256:904025a15ebccb06807857423bf76143f82b5ff895c9104244742afba791330f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.71@sha256:a3a9d576d0e80835b1003374fca95e7de8066fb8590224fe368d2df10a3d7a32` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.5-develop.71@sha256:361dc6085d6aeff4dfa96b16b04e69a9f41bd5117db3ee1dba14a0a6ca40937f` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.5-develop.71.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.5-develop.70

<!-- source-commit: f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1 version: 1.0.5-develop.70 -->
Published 2026-12-28. Archive SHA-256 `262c58283fb6b97cc5c763f6f0c3a3f57435491d903e51dfccfb00f7ed082548`.

- Change: Merge pull request #376 from Centre-for-Open-Societal-Systems/fix/green-checks-latest-run
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@f2c79c18d3d5](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1)
- Changes since 1.0.5-develop.68: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/533381e7bd1076af0a1290c62212df57c4354444...f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.5-develop.70@sha256:2b11452d24ff2df411ae841cfa16eff7dddb9bca808b19ae6c0ae1744e66acc9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.5-develop.70@sha256:7daff1798a3cb74ec24e152efea3c5a6250c4dfca3791209ebe3a3b0e6ab2bba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-develop.70@sha256:41ab7955642a485812dffadfdcf1c64ac2bf791233f688061939dd163485d8b6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-develop.70@sha256:41ab7955642a485812dffadfdcf1c64ac2bf791233f688061939dd163485d8b6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.5-develop.70@sha256:cc8c0fbd55bfd377489463cf89d5b3a33269d76efcae5bc04f2ce8dc6387f190` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.70@sha256:4514354534220f6313c73ef0ee5bfbbc9bf85a7e9aaa0c22b4948ad60ba99744` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.70@sha256:4af0b81a3fddc7b862fe4d357e7844207e1641d1883ccdcd5a24d9fb66d786c1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.5-develop.70@sha256:52b4e704523c951dac5b850473f1a065d052f8792a9bcadb1cf8db3b71a45089` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.5-develop.70.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.5-develop.68

<!-- source-commit: 533381e7bd1076af0a1290c62212df57c4354444 version: 1.0.5-develop.68 -->
Published 2026-12-28. Archive SHA-256 `6fc5f4f75bdbf7fe628fd7292b2fc0c8a1b37e25f7666e1681a07a5ea4d37b97`.

- Change: chore: bump release version to 1.0.5
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@533381e7bd10](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/533381e7bd1076af0a1290c62212df57c4354444)
- Changes since 1.0.4-develop.67: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/89e9efbaa4042e8b2c1f3737bef688d7ec25e969...533381e7bd1076af0a1290c62212df57c4354444

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.5-develop.68@sha256:fe3e4b3b13a01ea6168611223905ea54f3124b2298a636bdcb1d50639cb625a3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.5-develop.68@sha256:41b9f2a900fc3d84523f0494d6f20a96a2a3b764cd92483ce2b0d9ce43289c90` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-develop.68@sha256:2c3625643c9ed0f5bf2ef5baf4724ba0a7e8fed607eb9ce3a30b49c0002e04c7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-develop.68@sha256:2c3625643c9ed0f5bf2ef5baf4724ba0a7e8fed607eb9ce3a30b49c0002e04c7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.5-develop.68@sha256:b8cd53d441a143b1ff5fc9215c7e8cafa417fcb2d62bd3bea59a0f353768ae56` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.68@sha256:350b5d61355b81c36c688306f121341a1c153da880be889685dab425e64ef11f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.68@sha256:fa9b84a523dff196e30185f3f52e7f7c36d8a15ed30968b9c0be631d89af5401` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.5-develop.68@sha256:ae444a3b84e0113efa838fbbc714727205e11bf069d8f86777656efedc3ae32e` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.5-develop.68.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.4-develop.67

<!-- source-commit: 89e9efbaa4042e8b2c1f3737bef688d7ec25e969 version: 1.0.4-develop.67 -->
Published 2026-12-27. Archive SHA-256 `75a1ecbdafd507a06fb1deaf2d5df9099e69dde73d5c24d01eaba3509de85a91`.

- Change: fix(dci): read the parent farmer in the livestock search response (#369)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@89e9efbaa404](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/89e9efbaa4042e8b2c1f3737bef688d7ec25e969)
- Changes since 1.0.4-develop.66: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/58c740b3ec093e1ce514e25e44e0644d0c580f71...89e9efbaa4042e8b2c1f3737bef688d7ec25e969

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.4-develop.67@sha256:c10b517cc975b7106d4790498862498a5b101eb2aa1481f0558e5122a0ddb1ae` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.4-develop.67@sha256:44e31c03b338845871fb43b9ca2a58e416610d8bf670d6997c60ffd6c574f40b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.67@sha256:3f347ec54b15666fdba1abfeefc2866f811657fe1dfc99a4b6e9036de8da0e17` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.67@sha256:3f347ec54b15666fdba1abfeefc2866f811657fe1dfc99a4b6e9036de8da0e17` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.4-develop.67@sha256:30dd2d34db90164b4ddb8945dede704e4b26e707603ff5003688d078931f8f3e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.67@sha256:3f83641131ef9f4eb78d14d342d8a9f79caf9184c194ad1baa2bf47b42267cb2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.67@sha256:2acbae3ebcba297d17f6a2aa457f6bd447e2679a8aec84f24c06cd9d7d11eb4c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.4-develop.67@sha256:d1d64f9c57ab8bdaa2ad0b9cea2e6779feba02add4c24a0d661028353f1f2d4e` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.4-develop.67.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.4-develop.66

<!-- source-commit: 58c740b3ec093e1ce514e25e44e0644d0c580f71 version: 1.0.4-develop.66 -->
Published 2026-12-27. Archive SHA-256 `d2048e474373e4890642a0cf44b953fbd22ee1ef92bfb5cd12d454d156da8734`.

- Change: Pin openg2p-data 7c216d4 (#119): ARTI logo and tab icon (#367)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@58c740b3ec09](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/58c740b3ec093e1ce514e25e44e0644d0c580f71)
- Changes since 1.0.4-develop.65: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/f2472c807a5a08c9fe7094059ec0cefabf3bbe3c...58c740b3ec093e1ce514e25e44e0644d0c580f71

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.4-develop.66@sha256:12498183609a07a7dc2e9e9a1e8d46c03b20219a1f0cbe5628f692953a9fa25b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.4-develop.66@sha256:6968c51ca1a7ad8dfb4834386caddec070b2eb1ecfcfebc7eb125571cb9d3985` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.66@sha256:91a07b533c6552cc6906ebc76043b60c1e48ef65a8ac9c2000e6b286fb6ce9b8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.66@sha256:91a07b533c6552cc6906ebc76043b60c1e48ef65a8ac9c2000e6b286fb6ce9b8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.4-develop.66@sha256:3a95efb1caf991bf724362421c5eb90e987b4e0e224e4385ada0c7ddc7820ed6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.66@sha256:a140c6797caf02a2a3e962ce34b9175a7a248be8a986c196ca0d8763ee5b6a5d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.66@sha256:e885481945b53faf584f9c3075cd8752df925dcc6829d838373ed5bff4080842` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.4-develop.66@sha256:38998d1fbddbf56a60b277b00abf35c7e032b3323c25214be2800ee4f334730c` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.4-develop.66.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.4-develop.65

<!-- source-commit: f2472c807a5a08c9fe7094059ec0cefabf3bbe3c version: 1.0.4-develop.65 -->
Published 2026-12-24. Archive SHA-256 `98a5645ffb70b293751265251459ed44b9a7f9f25c3a2352cc0137c2efaa035d`.

- Change: Open a livestock record from its number on the farmer's page (#366)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@f2472c807a5a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/f2472c807a5a08c9fe7094059ec0cefabf3bbe3c)
- Changes since 1.0.4-develop.64: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2a4b4c3f5355186afe06865b704382bf8102229d...f2472c807a5a08c9fe7094059ec0cefabf3bbe3c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.4-develop.65@sha256:c432ab15db379187949bb296f3a019b995930d2c8f3f56919842e4fa8ead4535` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.4-develop.65@sha256:55b26f2b94f5ab0639927e912d97fab04254a4cc70e62a0d72a74bc58ce35249` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.65@sha256:a379f814e8bb19222003490c516aef212ff4951136b03d9060d81ea28c4fd83a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.65@sha256:a379f814e8bb19222003490c516aef212ff4951136b03d9060d81ea28c4fd83a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.4-develop.65@sha256:0f0c4af9d8a6d7dbc5e2720ad7b7297bb17cf3a8de940765bfb3dc151a0cbda0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.65@sha256:928d0129a54efe75df37f5ac757c24e20cce6411228a2efa0889dc02cd97e9f4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.65@sha256:633f7a3ebe69ac7ca6ed33f224236096d28c07b7eeb2daaaac02e3da727eb5b4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.4-develop.65@sha256:46f1a4102093b98978bf1edfd12fb59b8cdf14c38d46b1b10095371ce4c60e25` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.4-develop.65.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.4-develop.64

<!-- source-commit: 2a4b4c3f5355186afe06865b704382bf8102229d version: 1.0.4-develop.64 -->
Published 2026-12-24. Archive SHA-256 `961b12637077aa1ec5a88875ab09119d098614eb2911dc3abd538a66a3aa35f0`.

- Change: Take over a farmer's new name and pass partner values on as sent (#364)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2a4b4c3f5355](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2a4b4c3f5355186afe06865b704382bf8102229d)
- Changes since 1.0.4-develop.63: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/42e0516c58119c89bee4662e1488a26245b70032...2a4b4c3f5355186afe06865b704382bf8102229d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.4-develop.64@sha256:0de13eec7e7d0b4f9e99c3e5d4d9e1ac92805bb926d3d7bcd8731265be42c2a6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.4-develop.64@sha256:2fafbc1f9b9f08dd92350c644bfadbc96551da6c01fd6647fd4a8dd15941acfa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.64@sha256:c6499b2004456b831e981ff2761b94bea06f8f25c9eb48ed9a279d024059febb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.64@sha256:c6499b2004456b831e981ff2761b94bea06f8f25c9eb48ed9a279d024059febb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.4-develop.64@sha256:bd002492234a4251079ba248370fbd503c06803a7500f4939609baf59eaaf284` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.64@sha256:96e06fb7793e65a3193bc88082594c36fe839d763f0a557219b0fff48e942e6b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.64@sha256:2def5db02be04adab8700f08c33171d269c1c85e37fc28769ce2e4a1c8fa57bf` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.4-develop.64@sha256:947126b0f87b857f6aef862b0e482e0819fb3f9b0bce4fa348523fbb7ab6d352` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.4-develop.64.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.4-develop.63

<!-- source-commit: 42e0516c58119c89bee4662e1488a26245b70032 version: 1.0.4-develop.63 -->
Published 2026-12-24. Archive SHA-256 `98ff95c6497ca000aa231b1136a69b1d692069af335d5f86802004f10fa0ab67`.

- Change: Merge pull request #363 from asmitonweb/sync-staging
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@42e0516c5811](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/42e0516c58119c89bee4662e1488a26245b70032)
- Changes since 1.0.4-develop.61: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/bdb4481e2e4a90242cb9b6e5edc9a6fc2278ae25...42e0516c58119c89bee4662e1488a26245b70032

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.4-develop.63@sha256:a09d32a2b48bede87c1071698fd2802f4bb83afa23ade4c568b86790814629af` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.4-develop.63@sha256:48c06cfe95e4c21ec35a8ea1079daae8c3cb5cdcb18b0585abb69d48ee01632c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.63@sha256:3e24d2839d8d37dd093a225408b4529764b861defaecbafa4f8fa1de00587fd6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.63@sha256:3e24d2839d8d37dd093a225408b4529764b861defaecbafa4f8fa1de00587fd6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.4-develop.63@sha256:b3f1a5f977ce6b91c9a2485d8977f7921fff80d13396ba7696971f1f8430b16e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.63@sha256:6d32c1b801d2b80ff7248d741807c358f499d13555658b128354297ac7a57328` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.63@sha256:535e8ef852ed620fc136181133e4ebe1692653b7cdec17816710e8c744c628cc` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.4-develop.63@sha256:9b3826314d2dbbed45edb61dac94cbe1d700124ce8e5ecff3c6210338fd16a80` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.4-develop.63.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.4-develop.61

<!-- source-commit: bdb4481e2e4a90242cb9b6e5edc9a6fc2278ae25 version: 1.0.4-develop.61 -->
Published 2026-12-23. Archive SHA-256 `0528ed66143a1740ea704c91a7d6d8cb0de5fb2072de200179817a7ae6b63176`.

- Change: Follow the Farmer Registry's Active and Inactive status, and refuse new records for inactive farmers (#356)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@bdb4481e2e4a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/bdb4481e2e4a90242cb9b6e5edc9a6fc2278ae25)
- Changes since 1.0.3-develop.59: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/3ef70d16b323bf03930a9f28716790d12a430def...bdb4481e2e4a90242cb9b6e5edc9a6fc2278ae25

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.4-develop.61@sha256:df41144cccde11a4e32329a32701fb13a345a236b34a42a467b1fd8f221c1614` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.4-develop.61@sha256:02b137784c1ed7dc2791c430662abe5f14bcc6fd8391d3fa287aa5dc4844c9cc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.61@sha256:38b0307d76594a7858779b03a52516699d3f76f6e67c2f11447c5fb859cadec4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.4-develop.61@sha256:38b0307d76594a7858779b03a52516699d3f76f6e67c2f11447c5fb859cadec4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.4-develop.61@sha256:aba5a6df82b24979e63fc210cf8ff5312d92fb9b0aa19971241574bcdaf20bdb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.61@sha256:30b059ba39fb8d58dfe230eccd7a6a08d57cc4a972c4f61cd2d16ba34eceb404` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.61@sha256:8c721ef76be64243789b5e8f638bce08a0e501b885ba05f7435a9040037926d4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.4-develop.61@sha256:79d0cdb4460f25c8529e05db2a7bbcaa7a47f39409d84102071635d8e362c115` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.4-develop.61.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.3-develop.59

<!-- source-commit: 3ef70d16b323bf03930a9f28716790d12a430def version: 1.0.3-develop.59 -->
Published 2026-12-23. Archive SHA-256 `b4990e07f93b3bc0bf458ad1127e70a292888447182a202db8ed09dccc53bef5`.

- Change: List a farmer's livestock records on the farmer's page (#357)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@3ef70d16b323](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/3ef70d16b323bf03930a9f28716790d12a430def)
- Changes since 1.0.3-develop.58: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/022fe6e9ea8abe1cd07f521ccf196535c9012478...3ef70d16b323bf03930a9f28716790d12a430def

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.3-develop.59@sha256:e4b5e3cfca1515fa9f4e4f68691614c64947aed964bba9498d9d8ef4cb07f537` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.3-develop.59@sha256:bc71e6c677955cb49b9066e703c268aebe1532a7b5e935fc2bacc96bd69fa105` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.3-develop.59@sha256:ec9143bcfe4f13ea43029b40291a24f02e5b0543b391211ebe0a076a193e4b39` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.3-develop.59@sha256:ec9143bcfe4f13ea43029b40291a24f02e5b0543b391211ebe0a076a193e4b39` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.3-develop.59@sha256:7225852ee38a5f42be7b8519f49623e4b3560cb19629fa75cb6871855b958e02` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.59@sha256:e24b7a11ccf93b23fd36c6352eed9efdb4614d73543836510a38fa244f83a462` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.59@sha256:808ec5042c066b72e6b2350538039465b53c0908a23445507c127b40e7ebf639` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.3-develop.59@sha256:af8708cb8e2a70dbd9a06ac19d2043795a798e41ee5eb0c5c9f67316a0609e70` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.3-develop.59.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.3-develop.58

<!-- source-commit: 022fe6e9ea8abe1cd07f521ccf196535c9012478 version: 1.0.3-develop.58 -->
Published 2026-12-22. Archive SHA-256 `0320979a7437c76b77c826c4b83a91469deda6568f0259ba47e13fdbbffaf6b3`.

- Change: Fetch a Farmer in the ingestion enrichment step and remove farmer_reference (#353)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@022fe6e9ea8a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/022fe6e9ea8abe1cd07f521ccf196535c9012478)
- Changes since 1.0.3-develop.57: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/7537ccd1dde834dc0e858f35b2523ee9689d3bd0...022fe6e9ea8abe1cd07f521ccf196535c9012478

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.3-develop.58@sha256:b89d82e9967d08671d6b6c18f299353763fa2918ce9071421875ec3ef53eedcc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.3-develop.58@sha256:d93a5f471e12e29171268d416f50c16a81c15a7bf8c57128c3eda6bc9215e901` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.3-develop.58@sha256:53f1f135b1e5452c91817cf5ff0a4dbba5b51716aa9860965a0a8fe4c3747dab` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.3-develop.58@sha256:53f1f135b1e5452c91817cf5ff0a4dbba5b51716aa9860965a0a8fe4c3747dab` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.3-develop.58@sha256:677383b3e58a374e8ad08f15ce28dc8cc0fd0b3cc38bddbf6841d41375a28a7a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.58@sha256:88c665297e0be011848410b57cf4789486598227c9f3c6886293e2997f201362` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.58@sha256:e67162ef3b12835ce2aa7b2ab641a72272c2a038f96e3c6f20702883ebdf6459` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.3-develop.58@sha256:0f2d6120a15174dbbd5a2b20f8ae2872989d3e7b11b39164df861bd9bffa89ac` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.3-develop.58.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.3-develop.57

<!-- source-commit: 7537ccd1dde834dc0e858f35b2523ee9689d3bd0 version: 1.0.3-develop.57 -->
Published 2026-12-22. Archive SHA-256 `ce6d54b58910e59db1d89d492aed9a8685f5c0c882c0f1f7c3c1c1e0d55d3525`.

- Change: Drop the saved approver resolver literal when the dev deploy reuses live values (#344)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@7537ccd1dde8](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/7537ccd1dde834dc0e858f35b2523ee9689d3bd0)
- Changes since 1.0.2-develop.52: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/1e2b07b176728f0b86c4493b855b2fa510e1c721...7537ccd1dde834dc0e858f35b2523ee9689d3bd0

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.3-develop.57@sha256:449d9b9fc3a9c91da87d9a202e9769dbf4af920c2ab7f25ee6880fa747567623` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.3-develop.57@sha256:bacd41295db11bc716060a3c1c1dbbfbe7e0de50d69ed61348b49a0ad3ea4522` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.3-develop.57@sha256:ff4e9ca3137cc291391c8c408f93c3dd7d2415c082666152679ba98661eceff2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.3-develop.57@sha256:ff4e9ca3137cc291391c8c408f93c3dd7d2415c082666152679ba98661eceff2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.3-develop.57@sha256:bdc0a8bc54d4e16ddf762b720afb16d6e5158b76942d4cc181c2384b247a0c25` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.57@sha256:b5fe292b56385d2800631f1bea9e9dfe9721111171200badec4125d27e4a3280` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.57@sha256:c27a88306d8c5ffba1eb19e4fc001df74dad173ca967973146a787d3856ee156` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.3-develop.57@sha256:25f2ce635be0e05085c30c02c1543914cd6689ff07c2ddd3dc3e2e0eedd80a55` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.3-develop.57.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.52

<!-- source-commit: 1e2b07b176728f0b86c4493b855b2fa510e1c721 version: 1.0.2-develop.52 -->
Published 2026-12-21. Archive SHA-256 `89f3d326a945197a6c6560f1637967616e5b728097d8c54fbcb3b295cab53338`.

- Change: Remove fayda_fin from staff search results and search text (#350)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@1e2b07b17672](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/1e2b07b176728f0b86c4493b855b2fa510e1c721)
- Changes since 1.0.2-develop.51: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/45731e090edbc8fb841362599084df4102a50057...1e2b07b176728f0b86c4493b855b2fa510e1c721

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.52@sha256:abfeb7a0076c68ca08430672254e2508fa71fdd73942fbdce67c899a9d6155c1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.52@sha256:2e45b536fea0c9f288f35a6f015909830af247cb33596984b7be55fe96f37ffe` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.52@sha256:b9511499e6543a6911282e702abf966e96f8964ea05f4f9ceb3a87adfc280da7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.52@sha256:b9511499e6543a6911282e702abf966e96f8964ea05f4f9ceb3a87adfc280da7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.52@sha256:fba93866b1ad6407d662d591ca979854b1fe9dde9c303a1f488e1a8073567128` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.52@sha256:748ae2f293c5e43ad0568b27249597fb0b69b72f078cff5c797f3c5b01d9f96d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.52@sha256:f2884738408177de79b0bff1ba7fa1e7a383dc11888ce6f8abf8b71fbf46c8fb` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.52@sha256:246233b5178bb4012fe61b0394272b4edfb6b709af7606a87ff10e30246c1c15` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.52.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.51

<!-- source-commit: 45731e090edbc8fb841362599084df4102a50057 version: 1.0.2-develop.51 -->
Published 2026-12-21. Archive SHA-256 `ebb0ecbdb0976f8bf1e4d149a9104dafa435723f390b63cf747569cb807508ce`.

- Change: Require TLS 1.2 for seeding and connector setup (#347)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@45731e090edb](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/45731e090edbc8fb841362599084df4102a50057)
- Changes since 1.0.2-develop.50: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/7358a0b7d150a0912245ecd839093f1c57e49616...45731e090edbc8fb841362599084df4102a50057

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.51@sha256:d5d4be31dcec168ef4694f9ffa9dba08cf66ab4a7ad692fbc6d118956abaad5f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.51@sha256:22caee910e19088ec2bedde6f32ef85f53c04c4f8205f87bd6fac2516087839f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.51@sha256:595c93eedac6404cbc256f6507d120000ba5d3055befaaaa957fa7f699c8f3ef` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.51@sha256:595c93eedac6404cbc256f6507d120000ba5d3055befaaaa957fa7f699c8f3ef` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.51@sha256:a12b553d8059322d89d2589f89aa889a1eebc5334cd8c3e35626d8221acfcc33` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.51@sha256:d97803f6f5ec574d4c207468979fa4e598fdafa56f1a4af9485be3d9452229a4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.51@sha256:82884ea2407988b56d316b9bcff0a4521f5893f825b0582c0cab33bb1f7e3ab0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.51@sha256:82b90dc19345e6a063df93a37902c72f3892ec18b4147bb80607fa1ebe772e15` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.51.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.50

<!-- source-commit: 7358a0b7d150a0912245ecd839093f1c57e49616 version: 1.0.2-develop.50 -->
Published 2026-12-21. Archive SHA-256 `b033656cbb974e6c6e0cf3fd57cf9f868624bdf2d9ea0a92f5f49282abd04e61`.

- Change: Include Fayda FIN and FAN in search results and Livestock search_text (#349)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@7358a0b7d150](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/7358a0b7d150a0912245ecd839093f1c57e49616)
- Changes since 1.0.2-develop.49: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/21af8bdaf0c2902f30a6f6914fb543a10846eebd...7358a0b7d150a0912245ecd839093f1c57e49616

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.50@sha256:16a1303f981b24aa103bf70f0d11d194c6914f7380cce540cd37db7e4bcc51ce` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.50@sha256:2b1d2136aa463f592587492d65b6aa2bad448dc4cfbfdbd6e5b5d9a37350c65f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.50@sha256:62ba874481ebe4d7d1b37b737a20e36d3ee69617432132afe6353b8277241457` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.50@sha256:62ba874481ebe4d7d1b37b737a20e36d3ee69617432132afe6353b8277241457` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.50@sha256:1205e1cdb935e5eef3178b92806acd561e434ac7bc2df10dbb570b90fa11f7a6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.50@sha256:705519e13a778f88b3a79b86b120f5511db308e168f4017208de28a2667b9bce` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.50@sha256:551cd107e3f12d0c8b7bbadece8b1678998e10beca6559f83b5662689668e037` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.50@sha256:ca4d26d49a7e3c099e1e95561ba64aa3a824989cd57a408bacbebdaf65ed8e9f` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.50.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.49

<!-- source-commit: 21af8bdaf0c2902f30a6f6914fb543a10846eebd version: 1.0.2-develop.49 -->
Published 2026-12-21. Archive SHA-256 `73d7a2fef0c7679bc0e1d9c653d5111528e0e221a09fd0f0f8304cae04333f17`.

- Change: Sync staging into develop
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@21af8bdaf0c2](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/21af8bdaf0c2902f30a6f6914fb543a10846eebd)
- Changes since 1.0.2-develop.48: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/6523a965c6f7c9dd724b4cc3b7ebb5e0f8b541d8...21af8bdaf0c2902f30a6f6914fb543a10846eebd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.49@sha256:49b4cadcd87be29b07556f727950a484b590c4835f455f1e7ef1358276e755f4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.49@sha256:25e77d375bc07bee168ec2b372314c9b2516026c056782988972656779dd4be7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.49@sha256:a09701206925559df6740a017d33986a568bc56f7db168156f2a87394cbefe1b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.49@sha256:a09701206925559df6740a017d33986a568bc56f7db168156f2a87394cbefe1b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.49@sha256:032486946917c45ddf812490550691ace317698030182b13bf992df0e7f1b29e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.49@sha256:f208f58af5ac350b44e8a7ad8b7af2d1aa8aca1ac369ba50a984eeffcbb70700` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.49@sha256:61421e0d60ef33aa7731bf696d40eab59e9c6d22ad13b2f7daa2329dd7021632` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.49@sha256:7839f1f87ffc10f4055b279fcd5bf5cece85b41e9cfd2f33e5d9e84d43002185` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.49.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.48

<!-- source-commit: 6523a965c6f7c9dd724b4cc3b7ebb5e0f8b541d8 version: 1.0.2-develop.48 -->
Published 2026-12-21. Archive SHA-256 `41b946681acfc4e5397321bc4c4c740a82445d2ca30b99ce7d740143e9a9b353`.

- Change: Fix the stale GitLab comment in the dev pipeline
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@6523a965c6f7](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/6523a965c6f7c9dd724b4cc3b7ebb5e0f8b541d8)
- Changes since 1.0.2-develop.47: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/8c9ecb36ec7b6bb796388f2379551161ac0dab5f...6523a965c6f7c9dd724b4cc3b7ebb5e0f8b541d8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.48@sha256:c82ad023be1950b003b3ae3473ec14c56bfccd62dcfd83f70433a1d66ce0e36f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.48@sha256:031033ccac510ec323de681d6ef7f2a217fa99a8b81e154bf834ff61f9f61f2c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.48@sha256:ba2015e61256da3ebdbe6279e363df8053733fd5053701d8b13d4a59940916c2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.48@sha256:ba2015e61256da3ebdbe6279e363df8053733fd5053701d8b13d4a59940916c2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.48@sha256:ed040f610512daa5bebbe9cf867575e65f6d145e2261e3732a81046eee20fec5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.48@sha256:9a84e6f0ab3eec8afae1cf9f763f48ffb86f7f62c8fc754f9add63e340d0c378` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.48@sha256:e6c112e146b830176b732da1fb326d82979f419df07d4fcf86ee13b5c304b64c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.48@sha256:6bc61ff7079e8626222e0b6833fcbf9a95e1aad801305379b6b81f13bff05217` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.48.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.47

<!-- source-commit: 8c9ecb36ec7b6bb796388f2379551161ac0dab5f version: 1.0.2-develop.47 -->
Published 2026-12-21. Archive SHA-256 `b871198b0125e24fd99c629c70441489e6a33a707ebc8f0fd8ac64085507ea74`.

- Change: Remove scripts and probes that nothing runs
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@8c9ecb36ec7b](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/8c9ecb36ec7b6bb796388f2379551161ac0dab5f)
- Changes since 1.0.2-develop.46: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5cccb6aff2dc94b81f1a21e6893378b0b67c2c26...8c9ecb36ec7b6bb796388f2379551161ac0dab5f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.47@sha256:07c0ecf4721b5e86b47d038a2de99e926e2de5287c081941adc8fcf044ae135e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.47@sha256:d1565c3d19518723ce65c4d78ea61f9c8a4bfbef06d60462232307fe03de1249` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.47@sha256:fd0233a7620150d79999c885074434fa1a2796ce528e76bb6307f36e82e2ffee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.47@sha256:fd0233a7620150d79999c885074434fa1a2796ce528e76bb6307f36e82e2ffee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.47@sha256:825c1e41fe664480eba87898a4e1fa88bbeb984eaec1a90024e929804b4c9f92` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.47@sha256:90b237a41f643df4516c6a21ab1ec31a55581c0007618ef9abf46ba5d9058d2b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.47@sha256:3683befede3aa4172c5628a94716ec69c3fc3a5263af52f23920b892732bdef4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.47@sha256:ef79aeb7c6980a98306b6e3b0f04b7e0c8f25c40ad1649b8af20157a17d4f2c2` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.47.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.46

<!-- source-commit: 5cccb6aff2dc94b81f1a21e6893378b0b67c2c26 version: 1.0.2-develop.46 -->
Published 2026-12-18. Archive SHA-256 `a06e3b67cfeb2f91e126237a713b26f4a8dbac27a2bdb157e0633daaa935ef4d`.

- Change: Publish the 10-digit Farmer ID rule as Livestock ODK form v14 (#346)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5cccb6aff2dc](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5cccb6aff2dc94b81f1a21e6893378b0b67c2c26)
- Changes since 1.0.2-develop.45: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/903a94d993939f2dd746516f652e749c9e641a5c...5cccb6aff2dc94b81f1a21e6893378b0b67c2c26

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.46@sha256:daa0d937e73f02fcfb13d8f5f6a402b8351a8a93161a91ab81096eea8e6df953` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.46@sha256:736ccca1bd6583ca0f954726efa61733ea7d4be166aaaf2156b7adeefe2fb42b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.46@sha256:77f1681ea01ebbdb6883d41551c377e5a7f9c791e13d0dc6f04ae521da0498f9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.46@sha256:77f1681ea01ebbdb6883d41551c377e5a7f9c791e13d0dc6f04ae521da0498f9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.46@sha256:705ede1dbce5fea9e3f4aac69d4561a4b522bdf3163c3d028fde8f59373eda61` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.46@sha256:488374974d8db1c79a45432273372f23a0221fea8779ae972aea544f7052fd44` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.46@sha256:61fcc8d24e9321a8ecdcb2c84a2db5ae7c2fa86106f30de103bce673c23096c4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.46@sha256:211c093dd9e4ff641bf369a863466c508ba2554ab269714f3a7ba0e082e178c6` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.46.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.45

<!-- source-commit: 903a94d993939f2dd746516f652e749c9e641a5c version: 1.0.2-develop.45 -->
Published 2026-12-16. Archive SHA-256 `27410696feb5197d00a812c381f8439ae8d0ea1175e198c028e6953e1b1e4564`.

- Change: Read the Livestock approver resolver credential from a Secret (#335)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@903a94d99393](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/903a94d993939f2dd746516f652e749c9e641a5c)
- Changes since 1.0.2-develop.44: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/33a224f2987d3ec42356c6fae6e89094bcadbd7a...903a94d993939f2dd746516f652e749c9e641a5c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.45@sha256:446497d42e1d28c98a5df62e2fb8efd2f004acbf58b68bf5e589d377262cc29f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.45@sha256:1842b97013df7e95f63e08aa1e096c56bcd423c7b4f185a2c3a45c06a5b8190b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.45@sha256:b51110beaa976f342d8f442acb56f29b2f52cbdcd2da232857dda2b8d675417f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.45@sha256:b51110beaa976f342d8f442acb56f29b2f52cbdcd2da232857dda2b8d675417f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.45@sha256:abd6931703caf184ff38bdc36d7c01842c90e7edb936f73ccb0e6783d218db98` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.45@sha256:f990c712f9db844de6576e1e64a0b002a3aee0cddbee1ae39c7b1c2f11a7bed8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.45@sha256:6484a9b3d35c5aac17ecc7b5fad1c3dd370be680923abd873248e04e7e17d46a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.45@sha256:4b65cd8c16cfa8f46f09491e666b3576ad28fc130f071ec3f88f810b3d78de9d` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.45.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.44

<!-- source-commit: 33a224f2987d3ec42356c6fae6e89094bcadbd7a version: 1.0.2-develop.44 -->
Published 2026-12-16. Archive SHA-256 `223a44f4d599fd725a898ae7ec18a36e22ad661b74d0b8806c879f967f018d49`.

- Change: Guard extension Python growth in pull requests (#341)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@33a224f2987d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/33a224f2987d3ec42356c6fae6e89094bcadbd7a)
- Changes since 1.0.2-develop.43: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/44903af1166a0f09b474878cd44caf6c0e00aa81...33a224f2987d3ec42356c6fae6e89094bcadbd7a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.44@sha256:809920c3c85a69a7f65a323774018c4135fe5dc5a6abdfe372ddfa5acbddfa7d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.44@sha256:d0b274d015138d71f110b7b2d64a727706a970593d7709a1de2286ba3105682b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.44@sha256:a95aa3a1cdf036fb7e775b6ac1ce850f87e3d65152eaf2c21c7e2abb2282694e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.44@sha256:a95aa3a1cdf036fb7e775b6ac1ce850f87e3d65152eaf2c21c7e2abb2282694e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.44@sha256:366092bc82246a0476bc1adb4cf2f2c22666f6c574249236e4732a2bf16644fa` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.44@sha256:d8b51d7db9e30205140f894a35776922ac04dbbe0221c2ba0eff81442d96c9c5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.44@sha256:e3ad32616c2ff2f53e70ca2001096e129909dc09ae12870d6af50b4cc817a441` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.44@sha256:8c211190e5cafcddcaf6013338b5b542e0818ff19314c12ef41b8642a2e45334` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.44.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.43

<!-- source-commit: 44903af1166a0f09b474878cd44caf6c0e00aa81 version: 1.0.2-develop.43 -->
Published 2026-12-16. Archive SHA-256 `bcdafb46e062e94034dbe37a812ac123b2952de261a3a93d62f896aa0550945b`.

- Change: Merge pull request #340 from pavanns/ci/dashboard-prod-from-main
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@44903af1166a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/44903af1166a0f09b474878cd44caf6c0e00aa81)
- Changes since 1.0.2-develop.42: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/22907a2c6babe9a0ff75ac36ba3eab80fd458aac...44903af1166a0f09b474878cd44caf6c0e00aa81

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.43@sha256:8461081ad56728f9536666f56c1e187cecd88f8e50f26831482c4e8a2785ade7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.43@sha256:3669507c13f8b0e0dceab3623e539d1fbebfae0293c18e0ad572afd69362cf99` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.43@sha256:da4ceca8fd4aa05b5be51342223a843cdfd60e77d205c8bc5997dc7240e26893` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.43@sha256:da4ceca8fd4aa05b5be51342223a843cdfd60e77d205c8bc5997dc7240e26893` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.43@sha256:7810e980c49d6fe74533b877f09009aae33e0a5f9f840c6cfa66517845c2bd14` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.43@sha256:3caed60407985df138e5faf3041f65db8ae9da26a5b4154e812090bf3a25246d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.43@sha256:64467d0940a89a1f807976e8e206a54b2c9dcfb8227a66ae99051ce98dd7ed3e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.43@sha256:4c4a53a50c5fdf2c7ebe5112237ea504f96e7aea85c9770652f47e665c7c54cb` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.43.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.42

<!-- source-commit: 22907a2c6babe9a0ff75ac36ba3eab80fd458aac version: 1.0.2-develop.42 -->
Published 2026-12-15. Archive SHA-256 `cd58e2107e39a0a994b3a9dd0f244d8d6d305d9b2f10dc68680a6c1cbcfd0e24`.

- Change: Localize change request section labels (#339)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@22907a2c6bab](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/22907a2c6babe9a0ff75ac36ba3eab80fd458aac)
- Changes since 1.0.2-develop.41: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/825d8304b4bdad679cb4eab110e4ae42bca42f7a...22907a2c6babe9a0ff75ac36ba3eab80fd458aac

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.42@sha256:3ff2bf12799ee279694c42db52b9a99f440f4cd6055a191bead3cf81930b3aab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.42@sha256:63c8497bfd3f8b2ac5e6ff88a33607e945f85eeff52999c1b9865fa66f2d6a04` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.42@sha256:7ef8dd6732c7f49918bc42b5baf48320b449c25450cf764f9729101044d9a4dd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.42@sha256:7ef8dd6732c7f49918bc42b5baf48320b449c25450cf764f9729101044d9a4dd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.42@sha256:5a2854216ddb164db3ecc54ad795c401c4161ac777b7e617a1c2847782a0d07e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.42@sha256:af2c710150855d4cf5e60b251404c526267e3bec4e726bb858fd339369738574` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.42@sha256:bf9dea8423956cba02bb74633f9a1652bedb7d698e6529da297374597301fe56` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.42@sha256:8c70301d8b3404a95309c869ac1cc8b1f40e6c6cba6504f8b270f4157c0d9178` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.42.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.41

<!-- source-commit: 825d8304b4bdad679cb4eab110e4ae42bca42f7a version: 1.0.2-develop.41 -->
Published 2026-12-15. Archive SHA-256 `49d87806bf1743d5ecd3278b1af7220d9235909865918b6a52249141c30a761a`.

- Change: File import: readable Farmer ID error (#334)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@825d8304b4bd](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/825d8304b4bdad679cb4eab110e4ae42bca42f7a)
- Changes since 1.0.2-develop.40: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/3bcc2ac2807882d47c64b44cb04e308a4792e4a4...825d8304b4bdad679cb4eab110e4ae42bca42f7a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.41@sha256:8a6e04fe768c286226c944ef0873bbededf998b3981f943d4e5fd7467458bf59` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.41@sha256:ec1fdc36560317fc22888904240ca73a2a774625e9c8c579315a28cc0a90a246` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.41@sha256:aa49ca340efd216e7a601198a90fced62c9d0969b2adcc3c8e2f7b14d6cf2823` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.41@sha256:aa49ca340efd216e7a601198a90fced62c9d0969b2adcc3c8e2f7b14d6cf2823` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.41@sha256:dda30136b3a99bbfb3077059620a78203f8be6399cdffd73a3691aa2b33f053e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.41@sha256:152973c9ce494cec57fb0a1df54514f113a4de6ffe2e7f06ac0159d6ceffaea8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.41@sha256:ad53b3a460b3a24d33b2f1021772a1c34855784c4399a0eda9910f2b84e68340` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.41@sha256:fc632a2b7269f080f0203cee3b8f6572fa578e9779c240c9180824e38ce176f1` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.41.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.40

<!-- source-commit: 3bcc2ac2807882d47c64b44cb04e308a4792e4a4 version: 1.0.2-develop.40 -->
Published 2026-12-15. Archive SHA-256 `20c17b279cbaaaaa1a219c3e96bbf701187daaf536c16e3d4d3ca79cda785582`.

- Change: Bind a register-level approval policy for Livestock intake forms (#333)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@3bcc2ac28078](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/3bcc2ac2807882d47c64b44cb04e308a4792e4a4)
- Changes since 1.0.2-develop.39: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/6e2f088c2b77a70248b857d2a4537002a7ab9db0...3bcc2ac2807882d47c64b44cb04e308a4792e4a4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.40@sha256:70cea5cce0e26ae336e5bc62d0d2dc74ca38539a00b1d4688b5dee19eec04b1c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.40@sha256:f3e253cf8b94882bc91bdbc9baad9401a9d6c2742acc3b60bd4f91587bb26445` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.40@sha256:26cd92998c7c17b5f2edad1fdb44cb2f2d28572a41e8613cc4088a08b1c3acb3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.40@sha256:26cd92998c7c17b5f2edad1fdb44cb2f2d28572a41e8613cc4088a08b1c3acb3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.40@sha256:1be1ea6528283058ecdc526d0a17ec6792b3d28c6b0a0eae28cb8a095283f6be` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.40@sha256:15f9a201fcc1a98e6be4c63f2a603c33d4bd760b4590c2e8b7c5b35bfb98f1de` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.40@sha256:ea84e26704aa2ce53100ddd23bd1e81f92e96f4efb3f18e53fa7e97e61fd7986` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.40@sha256:d797bd36601308afe6b67013ae8023140a1bdd18a85a76871ef496b77410c985` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.40.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.39

<!-- source-commit: 6e2f088c2b77a70248b857d2a4537002a7ab9db0 version: 1.0.2-develop.39 -->
Published 2026-12-15. Archive SHA-256 `2ca1e54255692dccc4e56c56c5c1c671fb9e78be51d98b7c0797e0b008508425`.

- Change: Apply each Farmer delivery once (#331)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@6e2f088c2b77](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/6e2f088c2b77a70248b857d2a4537002a7ab9db0)
- Changes since 1.0.2-develop.38: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a4fb9533892d63bc1a27aff71054e7553332cc8c...6e2f088c2b77a70248b857d2a4537002a7ab9db0

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.39@sha256:130bc0021445ca121b9e40e2b6cb647d9ddc3414ebb3b7f138faf9eae78eafc9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.39@sha256:92019067241c0d086914bd42d817a72f0ae5d160991422dfe2e4c769e08c2123` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.39@sha256:d8fad8ba7e0e36262eb563987649e65410f6035de1c81b7bc09d39d9370b4657` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.39@sha256:d8fad8ba7e0e36262eb563987649e65410f6035de1c81b7bc09d39d9370b4657` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.39@sha256:bb51a031e71a6c420f0f40b1dffce2b415a8790ad38a2cb99b773df24506aec2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.39@sha256:380e9547973633a00068363855c74112b8a45fcd441347124fb7b18fded5fca4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.39@sha256:5199e31c4304155231d4adf3839501174701fd80b287c3eae4f72798baf3eef2` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.39@sha256:42e596b17c274c3b174f0ec1656ce2e37ba31207c26bcb3ee8d6748b07b3c469` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.39.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.38

<!-- source-commit: a4fb9533892d63bc1a27aff71054e7553332cc8c version: 1.0.2-develop.38 -->
Published 2026-12-15. Archive SHA-256 `26cb7054cc43f41d90340dda53ae37eca74aa7e5ce8ac2a5bf0b57c8af3bad0a`.

- Change: Reject unresolvable livestock kebele codes (#332)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a4fb9533892d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a4fb9533892d63bc1a27aff71054e7553332cc8c)
- Changes since 1.0.2-develop.37: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d36936c27eff1afa989a951b9f88a618ab8cce72...a4fb9533892d63bc1a27aff71054e7553332cc8c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.38@sha256:a92b84292557f8abfbdce8ec5643e26f04a787c9a00bc634f647a58fbb816b1d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.38@sha256:68d1ce84f003384dfae5ab0473e2473a2431a67207a99bc458ffdfc48af8f97e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.38@sha256:f89dac65eea817103daf1e6c8adbe3de7dbd7e0728497c2fe52c71435b2a7387` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.38@sha256:f89dac65eea817103daf1e6c8adbe3de7dbd7e0728497c2fe52c71435b2a7387` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.38@sha256:29fa9e4d10cfb97d68e913f2cc8c1eec61a8ff8bcac650ffe774afb5c0863287` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.38@sha256:024e857a371aa6062cedff4a81e6c9bc2ad98c712f6f06b3652eb65ea213da9e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.38@sha256:b5153f50d85c7c3ab98cc87c524e351391743e42fc03c2d498150f163d655295` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.38@sha256:c23384ae5af96dd762ee46c6e882faa5949d7f00da8f96ecd4b7e30bcdb5cdf6` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.38.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.37

<!-- source-commit: d36936c27eff1afa989a951b9f88a618ab8cce72 version: 1.0.2-develop.37 -->
Published 2026-12-15. Archive SHA-256 `d36f6d10c420e751c6e6146feae6535d962e074ce7f4a36c587111bcb62a280d`.

- Change: Configure connector issuer at runtime (#330)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d36936c27eff](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d36936c27eff1afa989a951b9f88a618ab8cce72)
- Changes since 1.0.2-develop.36: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/7f99cac2342e8eb459188c524bcb05a67302eb65...d36936c27eff1afa989a951b9f88a618ab8cce72

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.37@sha256:b237b8baa9f05cbeae8a3c269656e2bb55fd43eb55c7ba91d168220575d2aed4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.37@sha256:d792e9cbdf306e97d8e1602ad0a7954edb1ef573034a1f213991fcc5b4f3b52f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.37@sha256:f346697d3088ed3267fa851c32b31c0f8ab6b120c6d27e34be331d111d8db4a8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.37@sha256:f346697d3088ed3267fa851c32b31c0f8ab6b120c6d27e34be331d111d8db4a8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.37@sha256:c9291075f3e4ab730565201a6ba8aef32d49ba6abd7824b550fc51ec86ed3a2c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.37@sha256:0f632031afa003d000cc1ded2a977d23d463f53444e7c16aa9c38b77b9eb8d04` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.37@sha256:e7afe72fed49300206f909935593503ef91770bf37e6c61c6474eed2b54df332` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.37@sha256:8ea26dd084bd92f94f05cf8bcd2d7754d8ac97c48bcaad2ced3594afdf2f6919` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.37.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.36

<!-- source-commit: 7f99cac2342e8eb459188c524bcb05a67302eb65 version: 1.0.2-develop.36 -->
Published 2026-12-15. Archive SHA-256 `d630dc69a44cf950797bc3b3fdd9a8c8db902e6c655a23078f09f52782ad33de`.

- Change: Accept only 10-digit Farmer IDs (#326)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@7f99cac2342e](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/7f99cac2342e8eb459188c524bcb05a67302eb65)
- Changes since 1.0.2-develop.35: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a08cc482e90df09f31405b128643319994ce36e5...7f99cac2342e8eb459188c524bcb05a67302eb65

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.36@sha256:bde1a73fc9de1142502cd45f8ecefd89759bcd9c48c60c5a76487ec5e046c242` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.36@sha256:38f6ade64897c27008d826100af86afa2bdc9b68574235f67e97632491f617e3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.36@sha256:f6182ae6cd6fcf4117c58b9dbe2335d74cd550c6f90f0611fbcee60655103540` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.36@sha256:f6182ae6cd6fcf4117c58b9dbe2335d74cd550c6f90f0611fbcee60655103540` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.36@sha256:51a5e7fefaccee679e1c98e95a8a3f3c2a29ff24044b81bac1341d06aa97bba5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.36@sha256:13475eefe84582549c6aed19d5f100852ff9d31db696024726716659372d0b32` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.36@sha256:7a59e443df260c3aab99df7ac5b238d8f4bab5bdc64347668432ef210a49fe51` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.36@sha256:336a28c3fce0d33e2e17d79568045f48ea1f5ffc9a4682d725c5bb0321d6a9c0` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.36.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.35

<!-- source-commit: a08cc482e90df09f31405b128643319994ce36e5 version: 1.0.2-develop.35 -->
Published 2026-12-15. Archive SHA-256 `ee708d5a784a11435d80552b6904dfc7b4b35b7a3c6ce986e164201757381614`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a08cc482e90d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a08cc482e90df09f31405b128643319994ce36e5)
- Changes since 1.0.2-develop.34: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a08cc482e90df09f31405b128643319994ce36e5...a08cc482e90df09f31405b128643319994ce36e5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.35@sha256:e8b3ef25dbaab7a31d2143f53889cb2aa7ebbe5d63f3e7f3f65f8eb04d2a1673` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.35@sha256:342856bedb8956946e1e0a19fe1aea3c406a80f7b0a8eb597b817f1bc3ddd5cd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.35@sha256:7e922823db7620dd2a13ba20dd6467cf7e5ad2efc3954dabe0e955506bfccf98` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.35@sha256:7e922823db7620dd2a13ba20dd6467cf7e5ad2efc3954dabe0e955506bfccf98` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.35@sha256:c32fec3d1c1d094c083f6cbecf64c0aee895643b347f8c24140d63e98a724e5f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.35@sha256:ae5fec435a4818c8d245d3174fe92322cbc5472d20b392da6305b598c271ba7f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.35@sha256:cba32687daa5c050306167bd2843577dbf498a1cb4a71fac5611d5d73339851c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.35@sha256:16d06032262aa39ddd185234f305c82652e04ca9afe59daa0b03bc51cbcce695` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.35.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-develop.34

<!-- source-commit: a08cc482e90df09f31405b128643319994ce36e5 version: 1.0.2-develop.34 -->
Published 2026-12-15. Archive SHA-256 `72af019ce6d22a112a77d42d71ba5ebdc1c3d0a5130f2d1e895fbb773cff15ce`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a08cc482e90d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a08cc482e90df09f31405b128643319994ce36e5)
- Changes since 1.0.1-develop.33: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/4a06cc2021a57aa95ebc46b825fbd818e9761a71...a08cc482e90df09f31405b128643319994ce36e5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-develop.34@sha256:245d38b2bcc387782a8e935999513eaf235c58fa0a82f951a0e1cf096ed89b70` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-develop.34@sha256:436f12c05c36d214a9a5936c1bca476f764a951cd1e1624e1d653b135d2bc05b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.34@sha256:1019ed4de21b9d5868e82945d083668fe80922fe912b51cf5e102586bd3617a0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-develop.34@sha256:1019ed4de21b9d5868e82945d083668fe80922fe912b51cf5e102586bd3617a0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-develop.34@sha256:544d1bc8fe2ea774feffeb8d29a015d57b00f84a15e0c2a00fc01549249c5ed1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.34@sha256:34fa18c956a88896d64e1f27a2c127dbdac53a1317308f427e58ee8024fa54fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.34@sha256:e685e8c57f60f741f9d23f05d6661f638f95f860021e815487c0553013e6e009` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-develop.34@sha256:bfef4f56a219f1d7e3e0dab9caa9642aca8a260c0d196ccda5199046ac09bc7b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.2-develop.34.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.1-develop.33

<!-- source-commit: 4a06cc2021a57aa95ebc46b825fbd818e9761a71 version: 1.0.1-develop.33 -->
Published 2026-12-15. Archive SHA-256 `1e89fe39ec43266e2c264a0dc0df080fcfcd68faf43bb17b9a78fcedbd479f2b`.

- Change: Fix the pipeline approval install and remove unused code (#324)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@4a06cc2021a5](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/4a06cc2021a57aa95ebc46b825fbd818e9761a71)
- Changes since 1.0.1-develop.32: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/9780c006aed5567bf275583c21b688118b439531...4a06cc2021a57aa95ebc46b825fbd818e9761a71

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.1-develop.33@sha256:dcf322bbf3b8a7ad5174b0e326ded138b91e0e8b7635fada7c1a6ff65bcb8a6c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.1-develop.33@sha256:4d0f3edb9940ca73454789c27f01ca729543ad2630958795d12d76fd08e0d1a3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-develop.33@sha256:90a3f1d5c8bf1eb7ca159599a7b51608821831db0157e46d9cb49c7d511df1bc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-develop.33@sha256:90a3f1d5c8bf1eb7ca159599a7b51608821831db0157e46d9cb49c7d511df1bc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.1-develop.33@sha256:08e4df3cc8b25f68e21150cd2a465c7bcd763cf437ae044b9f570c56ce1c9d08` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.33@sha256:5a9d8c1eebd58c42ddb38f28ec7ad307c4195422ec8c22c704f4a7280f4fae80` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.33@sha256:225af70c68904e6f2e117334ab1b721569ac6bcc005cc224a106df209a15fccd` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.1-develop.33@sha256:6fbd3c526cf627437daebbc306e6bf4fa89cd9f5b0d66b575951a01374e431bb` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.1-develop.33.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.1-develop.32

<!-- source-commit: 9780c006aed5567bf275583c21b688118b439531 version: 1.0.1-develop.32 -->
Published 2026-12-15. Archive SHA-256 `233dd4cdad24463dfd9dff5e6befd6fb0b9ba8432c78d3327e828351ec52152f`.

- Change: Merge pull request #323 from asmitonweb/staging-fresh-install
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@9780c006aed5](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/9780c006aed5567bf275583c21b688118b439531)
- Changes since 1.0.1-develop.30: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fc9993705c5ef4dead20c87cb66636c02a83902b...9780c006aed5567bf275583c21b688118b439531

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.1-develop.32@sha256:2aef26a3fc7ed3e918ea1b62897ba4e1ecdd7fd1531383927fdb1fe52e84d75a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.1-develop.32@sha256:8ac5e329af1c3c1ff45a8f82f62379c4c6798cd18c6fc4cacebe700217f85c68` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-develop.32@sha256:b35715af7897c129a5f3809ea28ab650b30a89403cba86b3a8bd01262c444d09` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-develop.32@sha256:b35715af7897c129a5f3809ea28ab650b30a89403cba86b3a8bd01262c444d09` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.1-develop.32@sha256:9038526aa90b92d12d079289760c6c341e8317d080d16a020e17f1275d1590d7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.32@sha256:fc76f5936d14d20cb3e576aba51ceab14aab4192065cbacb09adb4af03732fc3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.32@sha256:9fa2a6c4d1a266a808282dae079acfefdfba65d678d6b9247846d3a5b3f5398c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.1-develop.32@sha256:e492161ffb0ca8580f118162d4d2b946e48ad8cc14aa4a8dbf746d06ae9baced` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.1-develop.32.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.1-develop.30

<!-- source-commit: fc9993705c5ef4dead20c87cb66636c02a83902b version: 1.0.1-develop.30 -->
Published 2026-12-15. Archive SHA-256 `e1d8870104e92d878e631865ae36ac9464c11bc1615082cb62c5abfcbb4910bc`.

- Change: chore: bump release version to 1.0.1
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fc9993705c5e](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fc9993705c5ef4dead20c87cb66636c02a83902b)
- Changes since 1.0.0-develop.29: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/90a0036b351d49efcf1e6e5a2c8fd47234937a7e...fc9993705c5ef4dead20c87cb66636c02a83902b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.1-develop.30@sha256:cc4d15adc19468be57d8f7ea878d7ed01d8290ed3a9929bce002df88ce129274` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.1-develop.30@sha256:03e150cdefdb14c28f43bcc80be96e356e9b1e39027f8ea9b271b6896f6b5d22` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-develop.30@sha256:e0e587fb366371fda7469cef24f82065237a2d618cf4697a31050bebf236ea3c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-develop.30@sha256:e0e587fb366371fda7469cef24f82065237a2d618cf4697a31050bebf236ea3c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.1-develop.30@sha256:1d7d2b28fc9dff1096852109a81a33f3f1c27807ced03f60cea3ffcb3ed1857b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.30@sha256:d0b16005de64571cc7b7df259e7c799f0b735af60065d63263c2ccce33378006` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.30@sha256:538ae85d95f22d9476faa3f3fbe2f4cf842213ecc37e17546d0bf85a399044f9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.1-develop.30@sha256:24b0085b52c2759da6de7ef3c75e726e08aa29f7c19235da9de17669b3e31bc7` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.1-develop.30.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.29

<!-- source-commit: 90a0036b351d49efcf1e6e5a2c8fd47234937a7e version: 1.0.0-develop.29 -->
Published 2026-12-14. Archive SHA-256 `b91fca50e23b74236661c1463d1044ef7e6ae6cf24e6fe0be0640093a08c3faf`.

- Change: Keep one pass-through enricher and record where our rules go (#320)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@90a0036b351d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/90a0036b351d49efcf1e6e5a2c8fd47234937a7e)
- Changes since 1.0.0-develop.28: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/6fdee32820c1f4407091a3654371b7fa90fdd05d...90a0036b351d49efcf1e6e5a2c8fd47234937a7e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.29@sha256:9883386b684583ded363e3d7675250058f3ed99826a041e062fcc2fd9fc3e373` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.29@sha256:83bbddbb30ea6cbdcb608cdafc6f953eb674a8b8d5a7bf277d67c40006cdb7b1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.29@sha256:367efe74ce598e215a56164d749ac32f4b982c61fdcfe1d0594bc296e0215a83` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.29@sha256:367efe74ce598e215a56164d749ac32f4b982c61fdcfe1d0594bc296e0215a83` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.29@sha256:cb8d5c09d7ffa2561c33a36bdca05c27076fcea23ffb2fa6a9d05593d209ddb9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.29@sha256:40f67e1514c1128e3af1c85d6ed1f855e3bbb9f4968a6dcf65f7d1d17016e562` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.29@sha256:c564585a45a814d79418f9b74022850d298fa2b31e76e59813f05fa07c6595a6` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.29@sha256:17ea2a0fc58cc9d9317929b10fcba3251adc3239d10c4ddd5da63cecd65743fc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.29.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.28

<!-- source-commit: 6fdee32820c1f4407091a3654371b7fa90fdd05d version: 1.0.0-develop.28 -->
Published 2026-12-14. Archive SHA-256 `12a2920cccf57691e17d277b92de02d86741d5b98ce7b86f117404ff8cd8f627`.

- Change: Release Livestock to production from main: prod pin, prod-dry-run and prod-deploy, rollback runbook (#318)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@6fdee32820c1](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/6fdee32820c1f4407091a3654371b7fa90fdd05d)
- Changes since 1.0.0-develop.27: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/1b5e4a47cc0208a58b524be448d159e91c77090c...6fdee32820c1f4407091a3654371b7fa90fdd05d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.28@sha256:5b98501f2375bdedf76ebf22e25eea20b5a7ae35970ff4118b2a8f26c6675896` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.28@sha256:7832819a82d4b2e25c47c4f1f2de306547351cfd5569764863be9f3fa14a3bba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.28@sha256:572d975250335731c1be8a9d0cc6d35c0412f3740ec2540906bcf2297f928901` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.28@sha256:572d975250335731c1be8a9d0cc6d35c0412f3740ec2540906bcf2297f928901` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.28@sha256:500fb842c32011ff9d773bfae3f6488e11a199782834e6bcf74949292758b04b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.28@sha256:f8331a7b78141c5f7b211b9e4c924c85eed3b8ca31f1149d7bf215a692bc7561` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.28@sha256:63275041ccc19e75baa6692c50b5f7b6525f38a1a21d9cc19a27256e4ba0baa4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.28@sha256:19ccee1fb1444dd0aad888ffaf87e17faed772635a00fd13d903a40ef8f71bbe` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.28.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.27

<!-- source-commit: 1b5e4a47cc0208a58b524be448d159e91c77090c version: 1.0.0-develop.27 -->
Published 2026-12-14. Archive SHA-256 `b16502746b2f90bd0c2cca2beaa67443e2e50ca05aafd7ec76a486fcb7b74f25`.

- Change: Audit read only, weight decimals, tab names, record name, validation text, format hints, dialog calendar (G2R-808, 843, 841, 837) (#319)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@1b5e4a47cc02](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/1b5e4a47cc0208a58b524be448d159e91c77090c)
- Changes since 1.0.0-develop.26: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a43714b59e0474e11bac6e3ea4d56c50b2ba5f61...1b5e4a47cc0208a58b524be448d159e91c77090c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.27@sha256:c842c50ef6337f399667e907bb14c5c61e6ea663d1f65aa983a70f3bc8f3f968` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.27@sha256:1d8c231a8f272bfee8e98d0ce74a193350f815503f4acf51f74520cf4772cd70` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.27@sha256:eda202e6ef40f34611a0c77c0f14be9df3fdab806f4c53e2d2a268a75e15b095` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.27@sha256:eda202e6ef40f34611a0c77c0f14be9df3fdab806f4c53e2d2a268a75e15b095` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.27@sha256:5908f1f545def273ec08652af2dbbaa5e4e62a61827bcc719a1518df34eda636` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.27@sha256:053994d9542bea6ed4b1b426dd9c93fdfd72a5358dd97e7de82970925e31261e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.27@sha256:facb72772c8559759f98f14a92111bfeded095595e21b4b830ca5a87568c912f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.27@sha256:b9c7ea03d2770e3060b7416fd869be22d13d701375cec5f752437e6d82e68aee` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.27.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.26

<!-- source-commit: a43714b59e0474e11bac6e3ea4d56c50b2ba5f61 version: 1.0.0-develop.26 -->
Published 2026-12-14. Archive SHA-256 `c03745ac7b20ac50ca0774a1f1f7d8313f0d765d3efbe11b426b681918543ddc`.

- Change: Use OpenG2P's seed layout instead of patch files (#317)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a43714b59e04](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a43714b59e0474e11bac6e3ea4d56c50b2ba5f61)
- Changes since 1.0.0-develop.25: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/8045b8f1c2bcfadd7ab69c5f8a57c2a6f15e8784...a43714b59e0474e11bac6e3ea4d56c50b2ba5f61

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.26@sha256:297cfb30a551be8e09e0daa47371979f0df8a5760db3e4511cb5a3033f00f825` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.26@sha256:a8d2bf611ef06731799512ea5bc8adebacc1d4683a0f4cebfd609b96dbf13a3e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.26@sha256:90c6a86f59000af5a7dc73dc4db5ae81fe9a591c05a1d497009c3a6cad80b5e8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.26@sha256:90c6a86f59000af5a7dc73dc4db5ae81fe9a591c05a1d497009c3a6cad80b5e8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.26@sha256:a92960a80b876c0b588c3ca681dc5e931baaef4ca4f09b1041e2bd7a700900cb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.26@sha256:729ebc5f4f3e9a5dd382e77f742637b97ab3eb11727e5b52c6632822c8378c78` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.26@sha256:83133a07f6c07a3f94ef33a1c66a2e11f6349fa356a4906a172f60a6018d808b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.26@sha256:31188c619216d74b9fb80199f67e10680122cb3bba0c6c568b3f97c2d5a8cfdb` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.26.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.25

<!-- source-commit: 8045b8f1c2bcfadd7ab69c5f8a57c2a6f15e8784 version: 1.0.0-develop.25 -->
Published 2026-12-14. Archive SHA-256 `eef0e6945c73de5b3bce76b8cbac771ab6a15a72dc50b216da5e3bc8c7d08ee4`.

- Change: Remove repeated functions and unused files (#315)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@8045b8f1c2bc](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/8045b8f1c2bcfadd7ab69c5f8a57c2a6f15e8784)
- Changes since 1.0.0-develop.24: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/31c13819c429f6e79014592e0fd356bcff4b64af...8045b8f1c2bcfadd7ab69c5f8a57c2a6f15e8784

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.25@sha256:e864984187f6cb948c7d8344c9816c17ce4fddee9b3e45c5aa52dd5d25647bfd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.25@sha256:2f8d0d31389b662e060947102224fe460cce9f0d63126947b00528a5f907c849` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.25@sha256:fe2df66b269608a5026776a14fc7cea9560198423a9d6dba2db6f08ccf2f4261` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.25@sha256:fe2df66b269608a5026776a14fc7cea9560198423a9d6dba2db6f08ccf2f4261` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.25@sha256:d748d187dbabee4373a0582862643bb9ac95754e8c02fcb235f26a7617c01ff3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.25@sha256:222b3bad0dd52e5f8ae46343962bae92184c43735069e93b28bdd909a88b2b4f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.25@sha256:aaeeb7eec1206dba4c6ef0e260df0e953d7d91c998109c0ee5ca35e5da2673b8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.25@sha256:b3fb12bba71737c7f23bae0275846b80c15f8ce6c9646558e67ad527bcebc7ce` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.25.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.24

<!-- source-commit: 31c13819c429f6e79014592e0fd356bcff4b64af version: 1.0.0-develop.24 -->
Published 2026-12-14. Archive SHA-256 `0b012339d28b4b3e0d8e942575f61dfea13c59b8df735515093f781357c89dd5`.

- Change: Approvals as in OpenG2P's reference setup: named users plus admin, two stages (#316)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@31c13819c429](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/31c13819c429f6e79014592e0fd356bcff4b64af)
- Changes since 1.0.0-develop.23: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/e7f9f3b2655a28a5b33bcab48f21b89e0f2fbc0b...31c13819c429f6e79014592e0fd356bcff4b64af

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.24@sha256:baa55edbeecfe1b3dee7c6b8c64d0659092f545274899d529d148b3cfe722c3b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.24@sha256:d45f11740ce34b1fcaf884f25f2c631ba3f34f85c593916bb850ee5e1248365f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.24@sha256:4b1c295abf4e20227cd91dc65c5e84ddf1e51d2700b93409d73ed797a3a719a8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.24@sha256:4b1c295abf4e20227cd91dc65c5e84ddf1e51d2700b93409d73ed797a3a719a8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.24@sha256:f1894cd5e22f1e95eda5af434c6a758235732a127e2d869c44e772c26d014df8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.24@sha256:211f9d01dcb48bd900afe0f7d4f97b3c5699dc076a18edb6f19794079d870223` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.24@sha256:17230c09cf36dbf49a36f83e79574aad183d9a84ba4f447aaada992ffbe080f3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.24@sha256:93170f4ebca32c3abc89b9fdd8b1a7e675fe10075824618c380e7aa4334262a1` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.24.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.23

<!-- source-commit: e7f9f3b2655a28a5b33bcab48f21b89e0f2fbc0b version: 1.0.0-develop.23 -->
Published 2026-12-14. Archive SHA-256 `c316116cad73ec3323841258e52f6d42ea87ce72d49d8e3ac77efbd855cf82db`.

- Change: Build the images on pull requests and start the staging version bump again (#314)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@e7f9f3b2655a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/e7f9f3b2655a28a5b33bcab48f21b89e0f2fbc0b)
- Changes since 1.0.0-develop.22: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fba280df816e125151a2f6a621789051a37a37d6...e7f9f3b2655a28a5b33bcab48f21b89e0f2fbc0b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.23@sha256:8788797b8e6b6a2bedcbfd28cca24638ab0bb50c382f7b7493381cce28c8f799` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.23@sha256:684044ca58783cac2b6b92171247565571cc0686d681816c04d92ae4e1ec3a47` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.23@sha256:17e6d3490f51d1b4586ee9b7907c8c925daa89bfc7d32b1b039ac768603479aa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.23@sha256:17e6d3490f51d1b4586ee9b7907c8c925daa89bfc7d32b1b039ac768603479aa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.23@sha256:7631df58c691a78d88b11a815a057a00e07504f0492175d0de02628d94a37858` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.23@sha256:26b3377a8dbe1142c049c9c075a0d3208a0432b390e2baf068cb5139a4464373` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.23@sha256:183b972448823d103f50ff875b3bb7a4e4093a900397a7df2e64f9f6fc63a591` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.23@sha256:aef752745f72064f662a00dc35583409fee81d949b7c7402946b40757e887d57` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.23.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.22

<!-- source-commit: fba280df816e125151a2f6a621789051a37a37d6 version: 1.0.0-develop.22 -->
Published 2026-12-13. Archive SHA-256 `6c8c0b52d3c8c720a59f0ab631b5eb71525f980e817c761d9046025e52e0cb12`.

- Change: Let staff portal roles approve through the workflow engine (#282)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fba280df816e](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fba280df816e125151a2f6a621789051a37a37d6)
- Changes since 1.0.0-develop.21: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/efb7a6c869c8eafda84e95bcd129ec13b28a04d9...fba280df816e125151a2f6a621789051a37a37d6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.22@sha256:85bb0421bdc5acfd3beb4b0c3f529a5c2e4707db4dc4ba5d7e0a4ce49d41c391` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.22@sha256:572df3a23a800a867fccd0868953904a98ff70faab6edbe69b89e33da5b3970e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.22@sha256:938b946acdb673e83a14762a42cf19e5bbdbfeb472a0a8d4d9dc926010f775f3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.22@sha256:938b946acdb673e83a14762a42cf19e5bbdbfeb472a0a8d4d9dc926010f775f3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.22@sha256:218d810c67c05ea4d12f239b33d2a8f5b51946d2057cbc6ee7147e6ab364411c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.22@sha256:8bfd4dcf274d433f2faa517f292cc50b458e414cbaf4a19258587b52224f0c1b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.22@sha256:98e33822208cd3b3e5f13116530eb114380087a71747be4ceddfaf2e1d0c3903` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.22@sha256:266266c269eb7a94ce8d792f67f5873f49add686261f62ca71d1b8c1d90d12ab` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.22.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.21

<!-- source-commit: efb7a6c869c8eafda84e95bcd129ec13b28a04d9 version: 1.0.0-develop.21 -->
Published 2026-12-13. Archive SHA-256 `eef4a1a0c0cf983e5e3731f6d31707ab98e5f2df58005ae9ecfe67d4160181ba`.

- Change: Test this repository's registry chart templates here (#311)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@efb7a6c869c8](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/efb7a6c869c8eafda84e95bcd129ec13b28a04d9)
- Changes since 1.0.0-develop.20: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d147474407be9499f32a567f7cf385bb435354c7...efb7a6c869c8eafda84e95bcd129ec13b28a04d9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.21@sha256:79dcf3cdae985a2bbaeb0254b6b354966e7159ad72ad00abbefb684ffa3bdff9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.21@sha256:46b576ac1acb4e302f72e61f156915008a07e7935eddd14136f8e3f55adfb1f3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.21@sha256:981af113c3aaf4028f9b4f2e1c788243161f47182160d907931aef5b6b11d73c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.21@sha256:981af113c3aaf4028f9b4f2e1c788243161f47182160d907931aef5b6b11d73c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.21@sha256:27664ba42a07d37e01261ecf29cb8dc7033ea59f14cefd40cddcaccd236e378f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.21@sha256:a08becca37a0858305fc6a7d3e1313f717f43120588b651fdcff9572ce175a58` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.21@sha256:9b02464694a70fdb4f37bef2acaad622f4faa9d77418be8d0c2f1a4356229254` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.21@sha256:1bbde3463fd8e3557983338ae65ee97c38d1f86f0f5ff5c28e79281de7521815` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.21.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.20

<!-- source-commit: d147474407be9499f32a567f7cf385bb435354c7 version: 1.0.0-develop.20 -->
Published 2026-12-13. Archive SHA-256 `4b37bbca7da44a11529ae66258f817da6c4fb48b8752a6c8999c38f9088329a7`.

- Change: Submit an intake before its Farmer arrives; hold approval until then (#313)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d147474407be](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d147474407be9499f32a567f7cf385bb435354c7)
- Changes since 1.0.0-develop.19: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/21cd5387710d8c90028813718a3d6763cc46d299...d147474407be9499f32a567f7cf385bb435354c7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.20@sha256:45623429a638ba2194e3c48df355e564f8cc6256d53e8229799716a358bd7031` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.20@sha256:e5433a7f3f31da2a0f2cf0d4523fb2b61b046c1a519decbfc58f6c74bee193c7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.20@sha256:e6869e2de00af1d17022cd3b61d128b9a111dd3b5b193ba2d71b49be313a5fcf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.20@sha256:e6869e2de00af1d17022cd3b61d128b9a111dd3b5b193ba2d71b49be313a5fcf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.20@sha256:8f4206289d2bb1c9b77ddf0f05badd2786d7f3fb5ac6e693a7eb4de3d8a4294e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.20@sha256:6f140d4f3ef76e02c944cbe5cf68f1f669b3054ea2c8cf381d7646689b8399d0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.20@sha256:e8a7852af25b053abca384772f5c956072125feea095c07e16be883d1b8dce69` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.20@sha256:3699e3bdbe44d70f9a2841e4617437d0c37421bb26955d7a528c34b26787d17b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.20.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.19

<!-- source-commit: 21cd5387710d8c90028813718a3d6763cc46d299 version: 1.0.0-develop.19 -->
Published 2026-12-12. Archive SHA-256 `77a846a1e76325a5c65970e40523a13f7edc7b984706be560c3966fed51c40c1`.

- Change: Give New Dev's search-answer receiver a fresh hub subscriber identity (#310)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@21cd5387710d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/21cd5387710d8c90028813718a3d6763cc46d299)
- Changes since 1.0.0-develop.18: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2986c0cfb6c2e1c6faf5797d971b14c3edf87382...21cd5387710d8c90028813718a3d6763cc46d299

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.19@sha256:ea8dce5851c2b419679d240b96867aa80054c75dc7427d24545dc7a73b1d1640` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.19@sha256:be05b3120548bf90923c00bd9b5fce21a05c60e50720f833dd4a5c8013985749` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.19@sha256:d3847cd38b75172aad57095176ac85d0a1a8a1c756f4c2ee27b27bd54e3da58d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.19@sha256:d3847cd38b75172aad57095176ac85d0a1a8a1c756f4c2ee27b27bd54e3da58d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.19@sha256:91b6dcd490f298416db355606937cb5b73315cfc8aae0b3ce99fa21758575a58` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.19@sha256:9c0bbb674fd4c8111069160e96ac55a61ed8964294fd0a903a0433a056235bdf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.19@sha256:86c1c6e2acd7c4f4b7ca48b100448ae3a08a88731458e4591138125883cc5fc8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.19@sha256:6d058306a6744dcc3cf1c47cf94d4141dab704ded39bd4d8ccb67b5aef2e8b36` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.19.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.18

<!-- source-commit: 2986c0cfb6c2e1c6faf5797d971b14c3edf87382 version: 1.0.0-develop.18 -->
Published 2026-12-11. Archive SHA-256 `238c7a0bd92f7a7bd140512095442ab5e3cecaa7953205ef3dde9de1c7ff0a6c`.

- Change: Give New Dev's search-answer receiver a fresh hub subscriber identity (#310)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2986c0cfb6c2](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2986c0cfb6c2e1c6faf5797d971b14c3edf87382)
- Changes since 1.0.0-develop.17: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d8607578f9968b4b7299bc5d65731dbf55b64ef3...2986c0cfb6c2e1c6faf5797d971b14c3edf87382

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.18@sha256:bb8e56bad69458ba03cfa15d87b4c69b0faa45e9ec35188cad372a9b129741f2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.18@sha256:bc0c876e1a7bb99cb181aa29c7dc912ba8f2b69197192f2c6f0382547fecf941` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.18@sha256:ade26b8eb91b5bd85a66a771ca79034e517df102db73c843638481d8aa786470` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.18@sha256:ade26b8eb91b5bd85a66a771ca79034e517df102db73c843638481d8aa786470` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.18@sha256:b01238c36c0a2f0605cb73ca99c38a94d4987997892acbe556a543beba21a0f5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.18@sha256:2765ba44178f9b8b2177d1133c731c1a92ff1e54149cf2bb69a38ffd4d40a05a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.18@sha256:142ba458584d114296e75f76e7383fd48a02b376dd19465bb638bd323eb3deba` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.18@sha256:63d750823f2f8937dc7eb2c1bcdd98eb8b0837ff7df9170ffdce3e9c06d3c91a` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.18.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.17

<!-- source-commit: d8607578f9968b4b7299bc5d65731dbf55b64ef3 version: 1.0.0-develop.17 -->
Published 2026-12-11. Archive SHA-256 `c33484490bcb0641e8218df3ecf7cba75418964e1754bcb644a41324d51c947f`.

- Change: Add the Farmer from the Farmer Registry's answer to an asynchronous search (#308)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d8607578f996](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d8607578f9968b4b7299bc5d65731dbf55b64ef3)
- Changes since 1.0.0-develop.16: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2ac4e2552e82cee52e2586643646b0be732cb951...d8607578f9968b4b7299bc5d65731dbf55b64ef3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.0-develop.17@sha256:ea8bf2532ff8d850e8b1bf2dbedda1689ad6d3813ef479c77983353234adfdfd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.0-develop.17@sha256:45b57f407b84495c12551e02135cca994aab15ffd2a5c0bad771d867ab4bb0e3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.17@sha256:4d7391614740a362e1cca9d91490d0900e77dc04c236c40e6ce9dc94a88ea082` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.0-develop.17@sha256:4d7391614740a362e1cca9d91490d0900e77dc04c236c40e6ce9dc94a88ea082` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.0-develop.17@sha256:45cd18cfc9818be25b58360ed876f8402071cb098b9e1c682abd5f1719a2845e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.17@sha256:c0a5a6b6120190d29c2e13dec1397d079b07ce5108d9d60fbab6b439c0ba1e06` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.17@sha256:91ab69eb803c6f25e4631e52e5c78449d7261fe5b1c8401e4c3b63e242f0efea` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.17@sha256:bb397a52797d18b649ca69221f627e74fcaa55d0ffe782abf7536da577c58113` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.17.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.16

<!-- source-commit: 2ac4e2552e82cee52e2586643646b0be732cb951 version: 1.0.0-develop.16 -->
Published 2026-12-10. Archive SHA-256 `127bff3e7e4df7edcf33464caca2b1e844b102e8d29e3c071649cb11dda6323f`.

- Change: Give the Celery worker the API's intake service and a service token, so ODK intakes are checked and submitted (#306)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2ac4e2552e82](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2ac4e2552e82cee52e2586643646b0be732cb951)
- Changes since 1.0.0-develop.15: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b4dbf73f1b13c0effbf5037f60bbe2311f6ae845...2ac4e2552e82cee52e2586643646b0be732cb951

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.16@sha256:214b99bf618862f729f752af15b725321a8c7ed290117cdba54f2dc6ded04681` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.16@sha256:72f2637110b131f699cfcef5678bd5d025f70cc3269d4e97362aff471ad47d08` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.16@sha256:92a9bd5ad1d0108c656355e13f19ebdeeef4af55d9d54014f23a9e48010b240a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.16@sha256:92a9bd5ad1d0108c656355e13f19ebdeeef4af55d9d54014f23a9e48010b240a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.16@sha256:955681ad3dc867eebbda2da71631844f1c9f01bb450ef6045ce0e98073e5d802` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.16@sha256:6795870050d6a6baeaf3ff732ce3e991fb5a1764c0590da274817bf15d1db772` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.16@sha256:d92ddfd6a9d481816700564105cc143b623a9cdd1e38382f42872bb92f6f4f62` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.16@sha256:8aac235602127756d4c736fbad37f2baf0cb2a76e25bc891c003ca5f8a370791` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.16.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.15

<!-- source-commit: b4dbf73f1b13c0effbf5037f60bbe2311f6ae845 version: 1.0.0-develop.15 -->
Published 2026-12-10. Archive SHA-256 `8ab8cdafb9d10ebf91a8d95372eee4c9212d2ddc0d1487fc42afa8e35c3e0322`.

- Change: Read the Farmer record from the farmer_reference block of the Farmer Registry's answer (#304)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b4dbf73f1b13](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b4dbf73f1b13c0effbf5037f60bbe2311f6ae845)
- Changes since 1.0.0-develop.14: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3...b4dbf73f1b13c0effbf5037f60bbe2311f6ae845

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.15@sha256:5d7db4fd14ee37ed95e4f5c384e97a243afdd6cde32cdcbe3e045cbfd15d58ac` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.15@sha256:b50bf6e26210805fbb881d2cd93cd944975c50a43f0910c0c4c957fdcdf5b98c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.15@sha256:2ad892053131257476a30898255e61f7b1648476bf1132bf1c9e4b7398976491` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.15@sha256:2ad892053131257476a30898255e61f7b1648476bf1132bf1c9e4b7398976491` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.15@sha256:283b0edce5a34ce48495fb7c2c058c6d6c59f917939a2d5754251ce13e9aafc6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.15@sha256:80ffd488845085765ea768129f7e9b22b462e0a2ebd51c397bf682c32e115127` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.15@sha256:e2c881c3fb433cb1a93c6dd9c798264bdbc1ddae37112ec0b7d72b547e61fe51` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.15@sha256:a944eab15c77edd3affb3694831c8a7a47de2eea04331c45a5b4589d3ad25418` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.15.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.14

<!-- source-commit: 5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3 version: 1.0.0-develop.14 -->
Published 2026-12-09. Archive SHA-256 `bca82bb7af2efffe31a7ea354cfb6ec4a5e42a5a855aced7c6cfc3a983784673`.

- Change: Name the header fields of the Farmer Registry's answer that differ (#302)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5f3c608df7b0](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3)
- Changes since 1.0.0-develop.13: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/754d0a7f17c48243b08f0ac192a4a1fd71f7f82c...5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.14@sha256:b4447d087561d0095ff2193a27180749d7c4ade271031e05e44242d075c2152e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.14@sha256:e8e502f8a4fb1bbfcea81192133c0ea09c989543cc112f9960d4a60a20462df5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.14@sha256:663573ec95cc53ec0cc12d08f5cbbb497e26d5c5f10a7fd3d5cd32549854ea06` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.14@sha256:663573ec95cc53ec0cc12d08f5cbbb497e26d5c5f10a7fd3d5cd32549854ea06` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.14@sha256:50a986df8d1bb3e30e1a7f04c56d836e0a5068218aee17ebcc3c522689249c49` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.14@sha256:47aa9c5c79ae181a2b9a16a5eb5eec4c6eba543023ebbb0db9f16f22c38526ee` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.14@sha256:fb73fde8c417699cbae8b1f19dc119e3e1a36e88a83981ec02d1b98784efbb88` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.14@sha256:50fe18ae775fb12afeb181a1bf402c0517152633edb1cef652541dc92ec129f0` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.14.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.13

<!-- source-commit: 754d0a7f17c48243b08f0ac192a4a1fd71f7f82c version: 1.0.0-develop.13 -->
Published 2026-12-09. Archive SHA-256 `bac3968636b46fbe21888caf9ee0963734b594e14e71066a4fd509ff2ddb70ab`.

- Change: Name the check of the Farmer Registry's answer that failed (#300)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@754d0a7f17c4](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/754d0a7f17c48243b08f0ac192a4a1fd71f7f82c)
- Changes since 1.0.0-develop.12: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/4f5d0672f969791725c95c66d1a255bb671f7015...754d0a7f17c48243b08f0ac192a4a1fd71f7f82c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.13@sha256:350aa12e8fa724564bc5d602cf8be9961a7ebf84be0295cff7b90ebcdc297610` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.13@sha256:c2dcd0e4ac0abeca6d363dc636a2a08fb8fe968ea87589a830ab57ea6722c641` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.13@sha256:1a4ebb3e3e929f61936136eaf1d039b102c5d9499c40e290bbd120562d4058ea` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.13@sha256:1a4ebb3e3e929f61936136eaf1d039b102c5d9499c40e290bbd120562d4058ea` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.13@sha256:60bd44392656170725f932d94cdd319e8b8e2becd7c413ae5b1a43ecc7decdef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.13@sha256:8a7a7bf2191b983ccc6012512f6b6f113c4850df45979ea3585a58c6c954195d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.13@sha256:36ed644ea8b64beae1f081429ea067eb421d1b3a239f5b22294ee436414c82f7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.13@sha256:71bb1878d110c21ea8594cd1a311b2ac912fafbdf5cb6398fae1f220e495b680` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.13.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.12

<!-- source-commit: 4f5d0672f969791725c95c66d1a255bb671f7015 version: 1.0.0-develop.12 -->
Published 2026-12-09. Archive SHA-256 `110f36930494a910c19963c3cfce968a6354ce3c400f85fd346b957ee0288cc0`.

- Change: Keep the Farmer Registry field mapping in the code, not in a contract file (#298)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@4f5d0672f969](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/4f5d0672f969791725c95c66d1a255bb671f7015)
- Changes since 1.0.0-develop.11: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5000c3d06e7e387ee6713cf6092bd464186f4d14...4f5d0672f969791725c95c66d1a255bb671f7015

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.12@sha256:96c2f08beb2d4091a3979bcd2dddd5bbd86c4baec7a2a90e30768aac6c311d28` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.12@sha256:cb890b3f86e11875b163110b80deb9a008484200cac8578720aaf20f2a49d72c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.12@sha256:9b6febbb13b40b5e41df5e16adad63d000f3face5aee57383db2a6d64bb73e43` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.12@sha256:9b6febbb13b40b5e41df5e16adad63d000f3face5aee57383db2a6d64bb73e43` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.12@sha256:64fd1fb129ed65872492cbebb6ff24858a2cf2ad609638faca938629a8570488` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.12@sha256:7f5c899aa28808241b192ba11bfc718563a629295b3b38c5bfff9d036a09b13c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.12@sha256:328c1a8ca299e25b3a605ada5621ee29a6280e0aa5a542f53ebf9e5bd77b52a1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.12@sha256:375a84ba2291b7988d6cf2a443958028c778acf3fbc39ce80e6652deacba012d` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.12.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.11

<!-- source-commit: 5000c3d06e7e387ee6713cf6092bd464186f4d14 version: 1.0.0-develop.11 -->
Published 2026-12-09. Archive SHA-256 `94a3f1ca8df9d15743e1e15d5cfbe517237b1f86a6dfe7b6144c5c63bf8a19fc`.

- Change: Pin oan-helm at the commit with the Farmer lookup values and the Livestock contract fix (#297)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5000c3d06e7e](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5000c3d06e7e387ee6713cf6092bd464186f4d14)
- Changes since 1.0.0-develop.10: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d3d36e27b14d28ea4ad8a0094f10e3e1aa354295...5000c3d06e7e387ee6713cf6092bd464186f4d14

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.11@sha256:76c965dd33f909d19461c46a5282ea2813135ca19df5096f1f3e88588773b61f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.11@sha256:fe98a11c741397c847f6770e5fb02ffa13a1777863b8b419fcefd67e5f342baa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.11@sha256:8527697cd0a519a007ada5b9677b2e43f3a603abc27ca81bc3f9eacaf6b9ec15` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.11@sha256:8527697cd0a519a007ada5b9677b2e43f3a603abc27ca81bc3f9eacaf6b9ec15` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.11@sha256:4c3097c363cc3dc489969668a73097f8ed62e3116a3bd3cbec32d17ef7645571` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.11@sha256:a25efdac92e31404c73a47d32d1268e96e8c663fa531dca0ad97ff8a3d70d0f8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.11@sha256:a320b9e27be230b05a2a3118716d10f45992df80f2a891080951e198c89fd89f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.11@sha256:b910d4ab440e496c19df17e67232a0f5ab8c32286eadac73a634c25f966c8289` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.11.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.10

<!-- source-commit: d3d36e27b14d28ea4ad8a0094f10e3e1aa354295 version: 1.0.0-develop.10 -->
Published 2026-12-09. Archive SHA-256 `c2276c7880b76446684c2e539002ad2aaf0fd3a7ada45652b4903a6bfc9d4b73`.

- Change: Livestock chart: the record contract holds the Farmer Registry's own field names (#296)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d3d36e27b14d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d3d36e27b14d28ea4ad8a0094f10e3e1aa354295)
- Changes since 1.0.0-develop.9: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fc0197655ada2444aa9882e1ec27d8a77cc8242e...d3d36e27b14d28ea4ad8a0094f10e3e1aa354295

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.10@sha256:ed7000d9593326f62b6f7bb784475704156241dedd61e338138ecb7ceab37ef1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.10@sha256:5fd604578036fdfc88f1be093d896629718e1230fa634a14f017f5c512fbad84` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.10@sha256:b7cc80fb7c14e5c0c1f1395ed16211c72cb4268bc77cbcc00d5cfa9ca4a2e996` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.10@sha256:b7cc80fb7c14e5c0c1f1395ed16211c72cb4268bc77cbcc00d5cfa9ca4a2e996` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.10@sha256:14243c6e121708937c5894e1b1d1cd003aa7925a5203e14e9753c6ede791578d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.10@sha256:5d315d8b56d24b4ac5ed82d03d4386345092d3069cdfecaa892df1cf5a58a3d5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.10@sha256:0a2de70488279e3b28be085871f065111a0dc4246efc78af832b032a6e0f8a0b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.10@sha256:5e82ff7f46c52794d30c88f2a9f69514bc2494d10e808ad883ede80d7ffe4cf3` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.10.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.9

<!-- source-commit: fc0197655ada2444aa9882e1ec27d8a77cc8242e version: 1.0.0-develop.9 -->
Published 2026-12-09. Archive SHA-256 `c0cd20af7f3ce849b641d6512defc778449ff655734482e3788b2daee6ab16ab`.

- Change: fix(geography): Livestock on the Gen1 geography of openg2p-data #97 (#289)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fc0197655ada](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fc0197655ada2444aa9882e1ec27d8a77cc8242e)
- Changes since 1.0.0-develop.8: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c3dd2c9b66435562c00a5d7fadedc4989112fca6...fc0197655ada2444aa9882e1ec27d8a77cc8242e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.9@sha256:337db550ade5979fb2254b7b946894b185e0d28959c3d7681e31e305de1f0bce` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.9@sha256:de36898166bc12905cc9177c7f34496a23b1f95b454469eeea7b39edaecba545` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.9@sha256:c5231b213cf74d52aff46f6994f425fd9335d61dd57a2223e21ba0dcb67a4bf1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.9@sha256:c5231b213cf74d52aff46f6994f425fd9335d61dd57a2223e21ba0dcb67a4bf1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.9@sha256:6aa98df6dcbf982f21e71ab9daf77626e8debf555b1bc6207a1fb96283294bc0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.9@sha256:e42cc3a1770d8d20e884721888a23b663b35cec27d86f0b7aa5499e0fe7dd0c3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.9@sha256:b03d7a189da5181311e3c094acbc4de2826b655d821674b2d848fff9936569b8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.9@sha256:f0857d34e0043c07a98b40adf1a07577f8926ef0d1f9b428bd97036d89784cfc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.9.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.8

<!-- source-commit: c3dd2c9b66435562c00a5d7fadedc4989112fca6 version: 1.0.0-develop.8 -->
Published 2026-12-09. Archive SHA-256 `116a74f6164d584f75bfbea2ad32bdf3c098f5218920558d0c47df83edd22afd`.

- Change: Say which part of the record contract the Farmer lookup rejects (#295)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c3dd2c9b6643](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c3dd2c9b66435562c00a5d7fadedc4989112fca6)
- Changes since 1.0.0-develop.7: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/14f66cf59b009301261716835d9c257ff1ed7152...c3dd2c9b66435562c00a5d7fadedc4989112fca6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.8@sha256:7191a275c2b870b1c52b752de1ea51bf2a7ae2bec24ab9b72b91ebfe66bceecb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.8@sha256:af340dc7bc29c2e06d239f87289243fc50873218134033aefcdd364de6b6d8c0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.8@sha256:bc22803add9c0c4a6e1e7c268354c2e0f7071d74040f4318290241243697b667` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.8@sha256:bc22803add9c0c4a6e1e7c268354c2e0f7071d74040f4318290241243697b667` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.8@sha256:33590b3f34240469dab947ae272270f5cff1688daf830c4e331049b61b4cb337` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.8@sha256:233f5d993040c7333e57abc0cd9528566ec23e2286ca950421e8aec2ec77fb80` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.8@sha256:f700db14c798aba94318868ccb3070d03af6f57d8ed08aa4bbbc1313b034cd51` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.8@sha256:01a30631134d5fda78b53af6e087e19925ddd2284cfcf6ac4a49e559f1ed9ba5` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.8.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.7

<!-- source-commit: 14f66cf59b009301261716835d9c257ff1ed7152 version: 1.0.0-develop.7 -->
Published 2026-12-09. Archive SHA-256 `16e41fdf0dc430f08b8ead8d29af2f9fac6a43a0688ce60561ddbf4169218945`.

- Change: Name the reason when the Farmer lookup cannot be completed (#294)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@14f66cf59b00](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/14f66cf59b009301261716835d9c257ff1ed7152)
- Changes since 1.0.0-develop.6: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c972c8171385c750657f01f15924f4330eca0c15...14f66cf59b009301261716835d9c257ff1ed7152

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.7@sha256:7fdf7286d5f891646d5bb89089f5eb1f68e534cc0e1899462bc878d1c15d8950` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.7@sha256:fd17f2a06f6374c990381d143a430797a2e6f56c1fa4302b068256bca1f0784a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.7@sha256:ef61865f04ee7bb2b0dea6acbfd4322dd6ed79a9bdc761b70117194edb7271bd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.7@sha256:ef61865f04ee7bb2b0dea6acbfd4322dd6ed79a9bdc761b70117194edb7271bd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.7@sha256:8b468eb67693c049f8666c5e59e0c3b97e020562ce131e030cd35e8725e697ed` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.7@sha256:21c6bb7f35c8b4fef51204780d1b7019e83471200483bb63a0e22b4ef7598c19` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.7@sha256:c8a13c02661b83325a80300c52474b6f773dac0e25c1ac4ff17963b38ee9e567` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.7@sha256:a15f56fcd5782e62c1dc1d6e2159f3a0ab68402ec869f47fc7e07696ebebf4fc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.7.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.6

<!-- source-commit: c972c8171385c750657f01f15924f4330eca0c15 version: 1.0.0-develop.6 -->
Published 2026-12-09. Archive SHA-256 `43cf12a388c286edda573281e28d8d82906fb69f0fc8d1532d6c1aba87d72b8b`.

- Change: Install the seed image libraries past the base image's PEP 668 marker (#292)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c972c8171385](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c972c8171385c750657f01f15924f4330eca0c15)
- Changes since 1.0.0-develop.5: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c972c8171385c750657f01f15924f4330eca0c15...c972c8171385c750657f01f15924f4330eca0c15

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.6@sha256:dafc80b1698e973a9b731ecb63f0da3a9009241e857ec1a20152f174b37ec5e3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.6@sha256:d477eabf6186b00d4ee0957d240f3259101fcb1ed45d20720d9eae94e0afcca1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.6@sha256:5cefe67cec924cdd3f25bcd65485fc6f1a11e4f6a98fd1b01223e82813e3bd57` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.6@sha256:5cefe67cec924cdd3f25bcd65485fc6f1a11e4f6a98fd1b01223e82813e3bd57` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.6@sha256:2efa2c4c4cc5d728b80d4c51b8d9651fda8672430d456e1d195e77920b6984e3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.6@sha256:3e876d05aaaf4e6c194c610bb5309f8f077590ad833919a936834a53b9d9bd6b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.6@sha256:0343cd0cee50a8528f80e4d167b28565b7a2ee8791e665a31835b016f14587fc` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.6@sha256:908a6a399544a6799ccd7ecce458cc2a957d50ddea0be7d44912b803d75b8b24` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.6.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.5

<!-- source-commit: c972c8171385c750657f01f15924f4330eca0c15 version: 1.0.0-develop.5 -->
Published 2026-12-08. Archive SHA-256 `e74d722a01cefea9f804146ed43a3a5a259655859b2fd50f4b9e0d0838b33700`.

- Change: Install the seed image libraries past the base image's PEP 668 marker (#292)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c972c8171385](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c972c8171385c750657f01f15924f4330eca0c15)
- Changes since 1.0.0-develop.1: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/10ef5401926793613c9a0bbca580ea17dc570a6a...c972c8171385c750657f01f15924f4330eca0c15

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.5@sha256:645ab87d1bb88019c67ff259a8e262a2943ce8d56876e92f75fe936c7847f5ef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.5@sha256:069ba9f8d2dbffa57f09edec06950726084a617fae26d93cbac5a6b6ef241b13` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.5@sha256:fd70be57bd5860fec11b4a9e5d8ac522015d6cf9fdfdd6860e9e9af6221dea80` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.5@sha256:fd70be57bd5860fec11b4a9e5d8ac522015d6cf9fdfdd6860e9e9af6221dea80` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.5@sha256:b79ac468334ee8eb3c852753a6b40b63ac7737620fd0f8c9dbd51731828e655f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.5@sha256:4f1887bef2a4eb2ff1bc6fdf579c9eb06719a771f6dddee6e4f81f0d19a27ccf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.5@sha256:3ac70fadd80f3b1e0e67f55c70cb46ee6f250ba55e70904586984e362142df79` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.5@sha256:a7e98b9fa50ecf1a8ace6799d44afaf9cb4b7fe0f944da03589edd9794310297` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.5.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.1

<!-- source-commit: 10ef5401926793613c9a0bbca580ea17dc570a6a version: 1.0.0-develop.1 -->
Published 2026-12-08. Archive SHA-256 `f87a43ccaf068a4597476f36fa866012e8602fe8b3b2424c3be16277a9034fbb`.

- Change: Remove the deferred geographic approval code, seeds and tests (#286)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@10ef54019267](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/10ef5401926793613c9a0bbca580ea17dc570a6a)
- Changes since 1.0.0-develop.247: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/0430fb03e4939a8280000eec3d32c7d2ade62b25...10ef5401926793613c9a0bbca580ea17dc570a6a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.1@sha256:e9aca86eb21319cc2d1e926f7e727d0ec4e7c8535937c7e118b71c8f8693e8cb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.1@sha256:4e14360700704d3befdbf8884e59e141baec5057a23e9a92b8ee3126ca1915b2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.1@sha256:ce68daef319f11dc73ea9773795a4a93ab6e101c8020e74b953875dbc5c65ce5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.1@sha256:ce68daef319f11dc73ea9773795a4a93ab6e101c8020e74b953875dbc5c65ce5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.1@sha256:7d74e6a90723cd18c4a1848ae5bd61cde6ceb3ebdeb804a4b73fd5c302152058` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.1@sha256:5c77d81257b3721c529289cd01c97992115b195da712c55fc1011a55e53c0348` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.1@sha256:038c81fbc834b89f7f1b56dccddfebd890e5d5c9ea865a57d0b21e79b2fe7a05` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.1@sha256:a20011ee17d461df2aea81a9eb797db715d5c7b3d2f919cdbee672f0c6cc989f` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.1.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.247

<!-- source-commit: 0430fb03e4939a8280000eec3d32c7d2ade62b25 version: 1.0.0-develop.247 -->
Published 2026-12-08. Archive SHA-256 `3a6677d6cfe69d1b648246a2f5590614266991ab2b27aadad8fb2f009e4ae283`.

- Change: Let a health or vital event hold several disease types (#288)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@0430fb03e493](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/0430fb03e4939a8280000eec3d32c7d2ade62b25)
- Changes since 1.0.0-develop.246: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/cb9c05b281053ed05685517cafe0df644eb4813a...0430fb03e4939a8280000eec3d32c7d2ade62b25

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.247@sha256:ae0fae7924678009614861f5b80cba6c556af9e094fee289ce80a50ec5384f81` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.247@sha256:1c5f39e98be08b3c70ab68471725e2ab5c372646cf638f7c9de746e5ab273442` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.247@sha256:cdacfd72737705daa1db991b46eaf9ebba9e5af5e83528f62e5b935456069113` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.247@sha256:cdacfd72737705daa1db991b46eaf9ebba9e5af5e83528f62e5b935456069113` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.247@sha256:d1ff713b8eb96bf8d1fe3a2e2bafbeab5f8d86b3fddd6daeb596ac53fb1b3260` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.247@sha256:ab7fe4bc9b093d7f8cd8cf8ecef5a8c7393635bbc1234b4da78013a1a74adfc0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.247@sha256:ac678205673f462a5ef242cb613e790b0fa594bdc43637791321f55f3b140e77` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.247@sha256:c84fdb45ace41452d320fcbadd9155d5840770917137c06adb3261124c1c1401` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.247.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.246

<!-- source-commit: cb9c05b281053ed05685517cafe0df644eb4813a version: 1.0.0-develop.246 -->
Published 2026-12-08. Archive SHA-256 `4344a7aa35aaeda6080f6f2770105cb122f0ddaf95998a88674c2cbd7c9806f3`.

- Change: Correct the English Farmer ID message on databases seeded before 10-digit IDs (#284)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@cb9c05b28105](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/cb9c05b281053ed05685517cafe0df644eb4813a)
- Changes since 1.0.0-develop.245: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/7a5c5b4325d8445f98c52e266e16e74896fc8939...cb9c05b281053ed05685517cafe0df644eb4813a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.246@sha256:f2f25e7de15789520c0e1955ca94cfd5922fb8c64c15499a75923d00a48f9329` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.246@sha256:d32598b447b3de3c85daf27be413123838cecec35aed1f08d7b6bf610bde31df` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.246@sha256:7af40ad58332f2c02023bf18a5c75612deeb573bd0197c7d6149506117dc89f8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.246@sha256:7af40ad58332f2c02023bf18a5c75612deeb573bd0197c7d6149506117dc89f8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.246@sha256:a39cfc05a2325be468227fe90a1b990f63766a558173e18da6ef109842233bc3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.246@sha256:fcf7c9253aa2884f628b3dc6d4d0c176e32c8b709d36f3f3c468ecb946da0d79` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.246@sha256:24359fe85a9414d23050d1e42cfb5d12c1687d14553931a6f21f51528b8542b0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.246@sha256:5ea7c4adc854b091142a23402e66d4586bf003218d873023470091a111a781cf` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.246.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.245

<!-- source-commit: 7a5c5b4325d8445f98c52e266e16e74896fc8939 version: 1.0.0-develop.245 -->
Published 2026-12-07. Archive SHA-256 `0cfa480bc991291e0463e97ab023f0629be2655095fc37be17743d477cf05a65`.

- Change: Use the Gen1 Master Data codes for six farmer lists and livestock disease (openg2p-data #94) (#277)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@7a5c5b4325d8](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/7a5c5b4325d8445f98c52e266e16e74896fc8939)
- Changes since 1.0.0-develop.244: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5e349e49198db4775daefbc601cf0067fb6764f8...7a5c5b4325d8445f98c52e266e16e74896fc8939

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.245@sha256:47d26500884c9d6dc0ae385c8ba932e950b14926e948041814fca073850a97ff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.245@sha256:ebeb752690b8e42425e74de6f23946c67e363c6068158700935cb2c58e84d50f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.245@sha256:c11549ca789c42a321460fb243fea578f894aa23deec74fd57824243d0ec2e85` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.245@sha256:c11549ca789c42a321460fb243fea578f894aa23deec74fd57824243d0ec2e85` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.245@sha256:2487cf642b7c6f1f7066b6b6349862f07c6d45aa87b88dbf8010a8a866282b75` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.245@sha256:b85c445233dd34a18c3b9d54814ea7edbbded18347e01a353d8c379594d7f8d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.245@sha256:412e9d74160141a578dd976401e620145da383da56293deb7cf2c1eaa61bfd84` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.245@sha256:20ad00f70fd28bed541ecd8d91be0da06d115fcda7770da10e19305e92988850` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.245.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.244

<!-- source-commit: 5e349e49198db4775daefbc601cf0067fb6764f8 version: 1.0.0-develop.244 -->
Published 2026-12-06. Archive SHA-256 `13b50fc457149c729a0f545ab97a383e4603763968722682e81c98ea243a5f85`.

- Change: Merge pull request #281 from asmitonweb/fix/dashboard-master-data-values
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5e349e49198d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5e349e49198db4775daefbc601cf0067fb6764f8)
- Changes since 1.0.0-develop.243: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/57535ce9a5119f632a23f5aef2522e706982727f...5e349e49198db4775daefbc601cf0067fb6764f8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.244@sha256:9be72666f83a5a50630ae8d1396f1a6aab9b6e07892cce0081444c5786a4eaa2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.244@sha256:bb090b3356e7a3bd13d6ab7990ae8c6ba2de418e07acf96e90d2798fa8a84f75` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.244@sha256:ccb63d80319b8345f8062226013f55cac5d1924596e44799f0667ec8f6fb10d6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.244@sha256:ccb63d80319b8345f8062226013f55cac5d1924596e44799f0667ec8f6fb10d6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.244@sha256:0cb174476a732290aefa19b591aaca62a09ae4db9bbcfb98995716f39411773d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.244@sha256:f55c6c555c173929437a0febc1f09d42c0ee1c2f4d521ff2cb33be737e9c63dc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.244@sha256:ff063e7f753d58e8377c18922f71215b15a793829f3cad83118a45f37ccd867e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.244@sha256:f1ef79220fe965b85a1ed47f01fd472e8ad235c0ad3069d56920c4bfa283c8c6` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.244.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.243

<!-- source-commit: 57535ce9a5119f632a23f5aef2522e706982727f version: 1.0.0-develop.243 -->
Published 2026-12-06. Archive SHA-256 `fe89780a6166120662a4de59693403a89d14c17d5bd85817bf0a628e5b1c0140`.

- Change: Merge pull request #280 from asmitonweb/fix/schema-compat-single-statements
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@57535ce9a511](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/57535ce9a5119f632a23f5aef2522e706982727f)
- Changes since 1.0.0-develop.242: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d5d554dd2fd9fd66db5e16237c87efc1966f785b...57535ce9a5119f632a23f5aef2522e706982727f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.243@sha256:ca0926b9f8bd6bd12e0ba2e2cf43d62a1ac186e226e55d6e450906a0b4c97f4d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.243@sha256:eac3a09d5461097fe9ff93c96e8c29383bfc0344e8b130c5f85bf7ee83257d06` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.243@sha256:a7a4062e0c10b666c6eb3b314370daaa4e6d25d12fd8413e1e087592c24978da` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.243@sha256:a7a4062e0c10b666c6eb3b314370daaa4e6d25d12fd8413e1e087592c24978da` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.243@sha256:80209d9f7add0c7983c9c6089afcf201d05f1c3bab019a82c245527c21e0bd22` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.243@sha256:cd0947855de8b78d5e62183999f1d6a2d2c43df34632e9e2f3c4b7294c4c7596` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.243@sha256:daf73e0fbc110399b8005881baa45f83f13c53d43d00dd9c475789c204898d5d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.243@sha256:bfe03c5f74d817ac9e2a7f46c80be47850ccbeb715da7370b32f92dfa37b5f11` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.243.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.242

<!-- source-commit: d5d554dd2fd9fd66db5e16237c87efc1966f785b version: 1.0.0-develop.242 -->
Published 2026-12-06. Archive SHA-256 `63e108a55940d6f5522103fd20733241d8f62da7226e4a40608f19fa4b1a0909`.

- Change: Merge pull request #279 from asmitonweb/docs/delivery-standard
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d5d554dd2fd9](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d5d554dd2fd9fd66db5e16237c87efc1966f785b)
- Changes since 1.0.0-develop.240: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/8ed682939ea621d9e70cdb909636e215477ed837...d5d554dd2fd9fd66db5e16237c87efc1966f785b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.242@sha256:c69aa3a60fe0a7170449b46d023f717eb7a20500c74a98019851d31d5ce65a9c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.242@sha256:84f0b68afb9c6bfb4135c7b47cff04a750382e5a1ee024e67e3a741139ac6261` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.242@sha256:bc17f7906189b9b7498aef89da1215c817b75f15b9bf73eb72d5cf1a9391428e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.242@sha256:bc17f7906189b9b7498aef89da1215c817b75f15b9bf73eb72d5cf1a9391428e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.242@sha256:00db009c8dcec3f918278342e204b25b848334a07a1f72770b26c4434caae08a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.242@sha256:6db273dba538c20684fd1818287bf1ecbb2604c76909118b7a67cec5b65e8682` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.242@sha256:b38b5315c54d76a00ef9953e8aacdffc261579ed1a93d6720c3a9ccc76c09e01` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.242@sha256:682bc049b1d7fa7526c330c7bd6fd4e07f9ba9d95a31f2d5b43e873e3cf7908c` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.242.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.240

<!-- source-commit: 8ed682939ea621d9e70cdb909636e215477ed837 version: 1.0.0-develop.240 -->
Published 2026-12-04. Archive SHA-256 `4d5a9951a4158823c21551a096e8fbd5fc78589ad6024aa4221bd0fea7306902`.

- Change: Merge pull request #276 from Megha-799/develop
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@8ed682939ea6](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/8ed682939ea621d9e70cdb909636e215477ed837)
- Changes since 1.0.0-develop.239: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a45cf6d1d19212a8ed6fb0c24a2d5c09bf44dd56...8ed682939ea621d9e70cdb909636e215477ed837

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.240@sha256:413796d96abc6cfe2c3a2d71a48e5cf10f38ebb1cd3355606caf392479add378` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.240@sha256:c509febdabc004c4c2d7a98f7580ddb54dd414907b312f22ab1d0fe17f9b5274` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.240@sha256:76004b9ba841a1aaf6bddbae4783a0de18ed2e68ba99c0bcef6eed26f2c8dada` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.240@sha256:76004b9ba841a1aaf6bddbae4783a0de18ed2e68ba99c0bcef6eed26f2c8dada` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.240@sha256:f2ef3a35ffbff3277b79c0954693dd4a35c259130bfcde3acb27c43aa7908928` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.240@sha256:33588cde7eeba0b119a0509f9a16bbf1d3019c270ad775c4fc4af61b6e777925` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.240@sha256:648638ddfe8688d0ed0726bea919e12827c17214aa197c711a117a2ad5169969` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.240@sha256:010e457fb3ff99f9d865ef22bf0dbb8da90f24dfba276757b41eb06ef2d64393` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.240.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.239

<!-- source-commit: a45cf6d1d19212a8ed6fb0c24a2d5c09bf44dd56 version: 1.0.0-develop.239 -->
Published 2026-12-03. Archive SHA-256 `924e8a7a7b8af3a7d1002c7a0ac2de1a978a16c2d90c843253f897c744c67c99`.

- Change: Share Livestock identifier validation rules (#275)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a45cf6d1d192](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a45cf6d1d19212a8ed6fb0c24a2d5c09bf44dd56)
- Changes since 1.0.0-develop.238: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/dc2d4d2df19d1ecd7ba1a2cd5436d22829310495...a45cf6d1d19212a8ed6fb0c24a2d5c09bf44dd56

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.239@sha256:c3e873331dd6f600676bd4875b304b350765f41ccd1b2632ad89f0d0f2bf6baf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.239@sha256:4d666a63bec2e44c4ab5cf199a588dc04ab202bcf935ae60f126ee91816a12e6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.239@sha256:d4dbfe1ef3ea2a09961a9979fba763bbfd5f00be48c2721e2e24540842920922` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.239@sha256:d4dbfe1ef3ea2a09961a9979fba763bbfd5f00be48c2721e2e24540842920922` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.239@sha256:cc6c2669716c008e1c84a47dc1ed0916f22ab2e923849ca7d2a23a1cd98d51fd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.239@sha256:c2051d931c910547fd98948d50d438b92a70fcfb5b1047ddcde618aaca57fb9c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.239@sha256:381159c47ff302248b1a71556f8165a959e6d6f594d5b3b5c97ae27619795814` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.239@sha256:287c1d4f8e64d94b568336b14dfec5af58104660683c9bfbe9b245ee17094c7a` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.239.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.238

<!-- source-commit: dc2d4d2df19d1ecd7ba1a2cd5436d22829310495 version: 1.0.0-develop.238 -->
Published 2026-12-02. Archive SHA-256 `e9b6c592bcebcfc3f7767175ecd220e5813cf63c2c020ed87c517e3eb82f87d6`.

- Change: Add G2R-658 Farmer link characterization and divergence tests (#274)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@dc2d4d2df19d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/dc2d4d2df19d1ecd7ba1a2cd5436d22829310495)
- Changes since 1.0.0-develop.237: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/30c51d8d955bd1f2b948d95fed0586e9804ee69e...dc2d4d2df19d1ecd7ba1a2cd5436d22829310495

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.238@sha256:a9ff7cfe24eb4490c6dee818e5a3f16079ce71c219571180ce11b67c354c4106` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.238@sha256:de97bd2b0a901f8d1b6383b17d7815555b1377e1e0a9bc20e0042ca8e60fdd88` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.238@sha256:bec8a809b5e48c6b79d4b5785d856713adfc2ba9c805aeb596d9654fbf930384` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.238@sha256:bec8a809b5e48c6b79d4b5785d856713adfc2ba9c805aeb596d9654fbf930384` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.238@sha256:bae285b4025d893b7620bbc6ad23a16408e39a7b8a310a152f0a3b021ba4fd86` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.238@sha256:cc838ed1661607aed72ff7b97d97bafb586da329270a2ff8e72bb8db34f7f416` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.238@sha256:1998ae5037b08b57f4ded117fd7552dc456c14adb25e0c92e87ff21e971bb4c1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.238@sha256:b1b327abe7813e7ec073c3f31961fa721228fae81dcf4f802d734d174d9385a7` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.238.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.237

<!-- source-commit: 30c51d8d955bd1f2b948d95fed0586e9804ee69e version: 1.0.0-develop.237 -->
Published 2026-12-02. Archive SHA-256 `6092e8e2ded03899862554b8a1d2d8914cf57f86a159f21b9675c51f04a81b45`.

- Change: G2R-661: Accept 10-digit Farmer IDs in Livestock (#273)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@30c51d8d955b](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/30c51d8d955bd1f2b948d95fed0586e9804ee69e)
- Changes since 1.0.0-develop.236: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/095532063448d88f7751943e9a1fa606fe877dab...30c51d8d955bd1f2b948d95fed0586e9804ee69e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.237@sha256:c0bbc277f69eb7d69a1a6ade8e26217c98dfaa8105f34d62d7191e13f6395e83` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.237@sha256:2cb5c5e1f7c77201a8979adf5aa7b46b200f1170efe57e75648e360954c49ef5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.237@sha256:b2c0ec8be66c453d8407fda673de1a22084f90cf6b10b11d541053bd938520fe` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.237@sha256:b2c0ec8be66c453d8407fda673de1a22084f90cf6b10b11d541053bd938520fe` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.237@sha256:6bac9d85c8657fb5d2674ec210f4c566635a8457a7e6ea4b3eeb4e1144bea177` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.237@sha256:d3f67507e61c014d8aca5e3ac8a901524ba22fcf51f5b6dfda00ebeb0154f1a8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.237@sha256:7177c983e57517564ba450f717cdd220ac56c9ae8813fc186fc8fea03ac250b3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.237@sha256:8ac691f99f0a77fa3e51d8e5ad5af2a33fe1a2331a72caf48261540f187aa11f` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.237.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.236

<!-- source-commit: 095532063448d88f7751943e9a1fa606fe877dab version: 1.0.0-develop.236 -->
Published 2026-12-01. Archive SHA-256 `73f7fb88af6221edf432c847d093700de19af01a3512b40a84296d2292385c5b`.

- Change: Merge pull request #272 from Centre-for-Open-Societal-Systems/fix/livestock-farmer-tab-split
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@095532063448](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/095532063448d88f7751943e9a1fa606fe877dab)
- Changes since 1.0.0-develop.235: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/0563f3c9dacdadc6bd8cdb7ca44b879159ab1465...095532063448d88f7751943e9a1fa606fe877dab

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.236@sha256:addc0e0990839168ac604bb05d6b12e4aa88aa099f87f122c835d00b5ed257a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.236@sha256:e13f3d289cd86aca8b4626eacd67b142f8082510ee67cda3314660f7fd123033` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.236@sha256:1df4a275870316452feb53589eec51af58efa26d209edd9e7e32d6390c39ce31` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.236@sha256:1df4a275870316452feb53589eec51af58efa26d209edd9e7e32d6390c39ce31` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.236@sha256:ed541b10495de7f4f59ec3ad4a4abdaa979fba450d006f1036b56cd45a7786ea` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.236@sha256:42dbed797c543db0b5b6f324d1a892c003a8a2af7389badacc7186d687967a7a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.236@sha256:dceb84ee8a7b56f276542d05f923ac0e2f525d64e3ffd025eb0cca0018cf4320` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.236@sha256:44cd7a18b537b8d2a281f5063c7389106f8b2cae7d3b246c518201af49564d28` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.236.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.235

<!-- source-commit: 0563f3c9dacdadc6bd8cdb7ca44b879159ab1465 version: 1.0.0-develop.235 -->
Published 2026-12-01. Archive SHA-256 `f17c936b231c20b4cb3848c8d48ab9ec3a5fe81666285c9250d4df364a4184d4`.

- Change: Merge pull request #270 from Centre-for-Open-Societal-Systems/fix/livestock-farmer-profile-tab-label
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@0563f3c9dacd](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/0563f3c9dacdadc6bd8cdb7ca44b879159ab1465)
- Changes since 1.0.0-develop.234: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/7be7a46f8745d58213349f140f6247f3d013628b...0563f3c9dacdadc6bd8cdb7ca44b879159ab1465

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.235@sha256:656f7753229ff9ac52c8c5600bf7d1b5ff2e4326fe2b563474f06b88d6713880` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.235@sha256:1ffcaae1a4ee6949311287fa1ebc2faf629d38373e1ba2c6153986ad1f12ebfa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.235@sha256:04ae51ce2d4427139e4f8333a37e4765283b9d2e65c3c867d423db529c755e07` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.235@sha256:04ae51ce2d4427139e4f8333a37e4765283b9d2e65c3c867d423db529c755e07` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.235@sha256:3c28d9ffc301aed50e10b762c747c1040e78c9442ece8e42ba03be09540904c9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.235@sha256:27decf5bd9a72763f541fd66dc39fa2b90926afa7fe4f88211bedbd6b809ce1f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.235@sha256:4257b3366ca115642eef277422cb9098edad931d9d11b0609babf4ab6c4f3468` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.235@sha256:3640c81094a9db55e9dfb2d18f640b487271ba9bca199da0ff355f109d456641` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.235.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.234

<!-- source-commit: 7be7a46f8745d58213349f140f6247f3d013628b version: 1.0.0-develop.234 -->
Published 2026-11-25. Archive SHA-256 `cd9c2d07ef5c1dee6241a0f938c936a244ca171a1096a5842ea3b078e9d219cf`.

- Change: Merge pull request #267 from simretyibeltal-commits/docs/deployment-release-changelog
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@7be7a46f8745](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/7be7a46f8745d58213349f140f6247f3d013628b)
- Changes since 1.0.0-develop.233: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/36c9cffa6aae40dc50896581ea150fd56b146e7b...7be7a46f8745d58213349f140f6247f3d013628b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.234@sha256:42e063fd53ecb3fe7b6608e7c39192d2e6d619668872fb8cebf9a6775938581c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.234@sha256:3031587e7faf770d74c6260f4ce5cb471e9f7e62fbd3ffede2f80609942a6369` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.234@sha256:8dfa812731a9762f19d8336ba74b5c2c030384da794f9fc31a853296f44f7728` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.234@sha256:8dfa812731a9762f19d8336ba74b5c2c030384da794f9fc31a853296f44f7728` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.234@sha256:86c2f6486c2a787a7a785f3f6aa42d59198b5616d1e3d103fda591502c15711b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.234@sha256:b9a9259d96f75fee581232eab3ccaf109eb230abf8c800aed22764e7d785e063` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.234@sha256:88a1668837a6834e950cb43ee68d8ba96ffe2484ba1c0260cd4f89470d51106b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.234@sha256:249c5e636b48bc8005c4a0164a489d3e72f4d43a62b177bdad1033231004d874` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.234.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.233

<!-- source-commit: 36c9cffa6aae40dc50896581ea150fd56b146e7b version: 1.0.0-develop.233 -->
Published 2026-11-25. Archive SHA-256 `e8eae2faa31b57461c55c1dd679ccc34dd536b5c7d75d8b0146d74964f527475`.

- Change: Merge pull request #266 from simretyibeltal-commits/ci/coverage-and-lint
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@36c9cffa6aae](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/36c9cffa6aae40dc50896581ea150fd56b146e7b)
- Changes since 1.0.0-develop.232: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/abbea8883c93e403589bea68fcd00648c91cb6d0...36c9cffa6aae40dc50896581ea150fd56b146e7b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.233@sha256:dfa45a85c87c2d67d7caa4e74d22558de3f00f9b835a00240c99d631688b3c1e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.233@sha256:67938b2179d399d2f04d7e2cc6ebc045d5280a98415f2b0a5f1525f006644ddf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.233@sha256:1711fd6ee8e30da50697b69b2b2ba00c764906fd2b2f01d315f7dbed74679bcc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.233@sha256:1711fd6ee8e30da50697b69b2b2ba00c764906fd2b2f01d315f7dbed74679bcc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.233@sha256:6112edafd8c280d374accf69f4dd4d3c1b9f86d51ca841f7a04e9cfa8667d44d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.233@sha256:a76f63c01e3b43358d76f7018ebedb72ec2903cda6da594b402e53641d9f84c4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.233@sha256:3fd93bc5e984b03c398536d5a25b45eebf459373fe72831fadf3918b6aa80a9e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.233@sha256:46859ae27129b0b66c4f348f2fd40e76a6a200c3b44e4e4a22767c244eaf4b1f` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.233.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.232

<!-- source-commit: abbea8883c93e403589bea68fcd00648c91cb6d0 version: 1.0.0-develop.232 -->
Published 2026-11-25. Archive SHA-256 `68052eb9dd9e2ec25bfad85b8b9faec50c32f93265e086295fc416fe27ab9293`.

- Change: Merge pull request #265 from simretyibeltal-commits/test/guard-tests
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@abbea8883c93](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/abbea8883c93e403589bea68fcd00648c91cb6d0)
- Changes since 1.0.0-develop.231: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fc9d205a409945c378d09a31a15dc1acd31aa049...abbea8883c93e403589bea68fcd00648c91cb6d0

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.232@sha256:3d4c2e7c5cdaa05898d17278a64e49cdcac7d402f309fe62d3561e3a33f64dbf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.232@sha256:399eae90eb116c7498e333379ab228f634102f55ed8530d07fd199a3f3a4654c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.232@sha256:5e95a359e132952e71908d1d84d233ce800e08b7bbf0a4d0f5fd8c83f5a0db8a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.232@sha256:5e95a359e132952e71908d1d84d233ce800e08b7bbf0a4d0f5fd8c83f5a0db8a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.232@sha256:a97857daa046dbced05f4e638b8146a2e57a54f44ffd5a49492e0026a805ba95` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.232@sha256:6173e1ec773b465d16624a3d1305ba206ca01fa03acfde75d0baa8c8974a2dcc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.232@sha256:60e0f4c63ac1dbb4ad4bc516a4fc17ce09032dab917135f8a4e99967970a66c7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.232@sha256:5826e201260878592432dc4232972a8291495f48ed5991cdc9062a7d2b243b77` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.232.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.231

<!-- source-commit: fc9d205a409945c378d09a31a15dc1acd31aa049 version: 1.0.0-develop.231 -->
Published 2026-11-25. Archive SHA-256 `0c95ed999fb31ea482c3f86199e57feabd358187fdbb2fa8aa32475b99d5c15b`.

- Change: Merge pull request #264 from simretyibeltal-commits/ci/validate-runs-all-tests
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fc9d205a4099](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fc9d205a409945c378d09a31a15dc1acd31aa049)
- Changes since 1.0.0-develop.230: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/906d8588bb43c8340ca13679a5dbe1f3d843ce20...fc9d205a409945c378d09a31a15dc1acd31aa049

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.231@sha256:14c7ca093918cd399dcc8bc2461c4b7dd9d25243d54634205c00a621ac72fe74` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.231@sha256:521364e6ee63e8ea6d25f96db3d9648559118c8a313cc66a3e19c64807320a1a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.231@sha256:19af81b0fbf6db33ad27cd53d1f7015bb33d8a416cf571530aecec313a01c3f9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.231@sha256:19af81b0fbf6db33ad27cd53d1f7015bb33d8a416cf571530aecec313a01c3f9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.231@sha256:ab694d2c533cb2169cdfd9693fceafca730b173da40697ba66850fd61741f2ac` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.231@sha256:08f4a9675ccc9bfec8dfaf45d345832bd32bc1eea90618d40f845a8f0196cf45` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.231@sha256:084998f75b374647e0237f4c08562f90a24041d2e4853cf44c62a69be0ee2e1a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.231@sha256:1eaff6b8fd337b9214023fd32b30f28bb74141bdb2730d27eaa89731433db245` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.231.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.230

<!-- source-commit: 906d8588bb43c8340ca13679a5dbe1f3d843ce20 version: 1.0.0-develop.230 -->
Published 2026-11-20. Archive SHA-256 `4ae573506536e9b668da7c0be53d80f2fe889627882c4fccb59affe6714e53cd`.

- Change: fix(deploy): pin the dev values that use the Garage host (#263)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@906d8588bb43](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/906d8588bb43c8340ca13679a5dbe1f3d843ce20)
- Changes since 1.0.0-develop.229: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/6ab83b200bd7ce187f75f7f99d002e0a16b1a315...906d8588bb43c8340ca13679a5dbe1f3d843ce20

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.230@sha256:3b5b649dd61464950724bc4b96c8575be2515677b23bc9447f7d8b41e75dfd53` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.230@sha256:bf763dceb185c55f169547cb70e09b5192189532da853a49b463955a7c6a1e94` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.230@sha256:a9f2208a1916c6b33f421dbf0462ff80ab657d7adf825f06784e5df9521dda1b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.230@sha256:a9f2208a1916c6b33f421dbf0462ff80ab657d7adf825f06784e5df9521dda1b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.230@sha256:317c8ff0c98ef10fb0501f9ee23e456e0e5d681aed19ae2966dca2c01d981e44` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.230@sha256:7562aded764a785a39476f324825d95891d1df412772b7e36a12fd3963203e07` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.230@sha256:b29e05127e2528fb27f983fdf511a5f98a429fc9dd0a6761c4d30100786e62f8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.230@sha256:02a45216baa87b73e73294e2378b174d2f724c3cbbc36fbbae0abdb46abed0ae` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.230.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.229

<!-- source-commit: 6ab83b200bd7ce187f75f7f99d002e0a16b1a315 version: 1.0.0-develop.229 -->
Published 2026-11-20. Archive SHA-256 `04a977e53a18a8131b62a4b1523fed89fdb7e434c579b166a9c96a2e0e2693a9`.

- Change: New Dev Livestock dashboard: sample approvers get Dashboard Viewer (dashboard pin at oan-helm 18f5bca) (#262)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@6ab83b200bd7](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/6ab83b200bd7ce187f75f7f99d002e0a16b1a315)
- Changes since 1.0.0-develop.228: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d5c133bebbb4a4a55dbf3464713bee0ab1f20a77...6ab83b200bd7ce187f75f7f99d002e0a16b1a315

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.229@sha256:69fca19635e707894203ed629160faf01ee333bc386459e025a5c743fdb91270` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.229@sha256:789a1ede76885ada20aa1dc64bd8a4c755a1afad7772a055a1e7e0311b13d1fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.229@sha256:f3799cd46fec54057e93ed14af5e2ce7398307010f0ba5743661d6c8004d5496` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.229@sha256:f3799cd46fec54057e93ed14af5e2ce7398307010f0ba5743661d6c8004d5496` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.229@sha256:58b0c00e23a329e685c8c8b8c2df60721f6ca1d92bdf53c4b0a49a7f6ff57b35` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.229@sha256:e46209e2a7e858f403dc267744f35c3616ea97a697b26881a68266357281d3ba` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.229@sha256:324f5110f2925f14922aba005b9eed4542ff52b00ec30d79faa8acd93336e440` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.229@sha256:491de959778844adb35efba41b476ccb80745377922ac38fc63a5448fc7391e7` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.229.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.228

<!-- source-commit: d5c133bebbb4a4a55dbf3464713bee0ab1f20a77 version: 1.0.0-develop.228 -->
Published 2026-11-20. Archive SHA-256 `25bdd75e6c92a75fb4804c1fdb3459b4d007c5e463bf6f32dc532c65d4a773fa`.

- Change: Livestock ODK: AI technician name question in form v9, and a v8 answer used as the name only when it is one (#261)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d5c133bebbb4](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d5c133bebbb4a4a55dbf3464713bee0ab1f20a77)
- Changes since 1.0.0-develop.227: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/0742c0e5dde3de8dad2394eb9d98f376d652860c...d5c133bebbb4a4a55dbf3464713bee0ab1f20a77

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.228@sha256:d9c489eaf109b9207dfa5843cc83f7eef39476c06cd357afb324ec6bcde6fcd9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.228@sha256:941eaf656626a9812a3a59d545c88c422a7711e7628f5bc9f420e545ead362e1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.228@sha256:cea358bc80f011125e870e805499ea7e309d5ad68c93c8502456c65724e6321e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.228@sha256:cea358bc80f011125e870e805499ea7e309d5ad68c93c8502456c65724e6321e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.228@sha256:45a657ae2cd467e1cdd79e537f85acbc086cafe87a43c7c94b62788e638bb318` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.228@sha256:1495b0f8719b5981012ea101ddbba1de276dfca21ec490b8ba93d6fd43160f57` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.228@sha256:4a32aa3c19b15d5315a326b5ee7ed74c7d9d5515ccaa071dffa4ab53b7763402` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.228@sha256:d14ac60b1aac794ec1a41494882bcb779a13a157ba9febd0f549eea905eb8b54` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.228.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.227

<!-- source-commit: 0742c0e5dde3de8dad2394eb9d98f376d652860c version: 1.0.0-develop.227 -->
Published 2026-11-20. Archive SHA-256 `d2dfe2d5c4510a225998998d82fbd434f33f326e9fa5d5db2e2dbab28a5ab10a`.

- Change: New Dev connector and dashboard UI on the eoan names of develop build 226 (#260)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@0742c0e5dde3](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/0742c0e5dde3de8dad2394eb9d98f376d652860c)
- Changes since 1.0.0-develop.226: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/4101ce0bb566cb7db93d9f6290d7e92ef80d6a7f...0742c0e5dde3de8dad2394eb9d98f376d652860c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.227@sha256:afc9b1f72862c9c9df267250d4704cf8eed43e4f91be76731b95295ffe9f7080` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.227@sha256:6a1718cbe821a77c3338ae69810aee6dcbab2892fa0c818fa84de65ef8299c02` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.227@sha256:18bb39f8ed2c12a7bca12d2dff38c8aeaa753c8dabbe4789fe7fedb663c21286` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.227@sha256:18bb39f8ed2c12a7bca12d2dff38c8aeaa753c8dabbe4789fe7fedb663c21286` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.227@sha256:832abee41c9f95d45860c207287beb727d3307e7d5495dd31bacd57cad402f0e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.227@sha256:d2e25ebb85f1720eeefefe6065b28c79433b7dca13e4346b0a6981954c1538b0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.227@sha256:65fc79a8347bbc8570073e22cc788723d2e03ed3ace794e24bac15530af4efad` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.227@sha256:8972ceba3cf57fcdc94154f62d477f8bfcc1b3f3f5279b5715a49b3449fb80cc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.227.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-develop.226

<!-- source-commit: 4101ce0bb566cb7db93d9f6290d7e92ef80d6a7f version: 1.0.0-develop.226 -->
Published 2026-11-20. Archive SHA-256 `48e81306d89ac7c8f37ca8ac22c0174476c797d0a7aec130e12ec938139f9fa7`.

- Change: staff-ui: read @openg2p/notification from the last commit that has it (#259)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@4101ce0bb566](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/4101ce0bb566cb7db93d9f6290d7e92ef80d6a7f)
- Changes since 0.0.0-develop.469: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5e57e7a297186dea544f0fd0ce71ff5547acfd41...4101ce0bb566cb7db93d9f6290d7e92ef80d6a7f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-develop.226@sha256:3ca9c650ab9d26c206beccf31cadbf341029218211eb043df16ece5c03b771e3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-develop.226@sha256:5294ad990ed5a9c831397a8b86dbea1a24a72d0643aba033afea138dee3dee08` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.226@sha256:4ff1ce013ca93c62871944ce3fc596e0ee59984378c42e05ccb578fc166f61c8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-develop.226@sha256:4ff1ce013ca93c62871944ce3fc596e0ee59984378c42e05ccb578fc166f61c8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-develop.226@sha256:ca64869922ebf67c39b4e6d8e87c3d9c82f130ebc138820922d5cc874277764e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.226@sha256:b672866b44da7b3487d58b1a0002fd5412ad39f3b829695dbc2477c332315022` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.226@sha256:1162e75ead5e71ee29059820443db14343516461a80bb6eac0f8387c663925ab` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-develop.226@sha256:06c9be5c9b35e0ae9ada24bde2c61df25be98ffb660b5a4438805aae62f7e4cf` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-1.0.0-develop.226.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.469

<!-- source-commit: 5e57e7a297186dea544f0fd0ce71ff5547acfd41 version: 0.0.0-develop.469 -->
Published 2026-11-17. Archive SHA-256 `54eaa103a6cd07c2605fce57363e85ef6042c9ee9d2783b02d3210d5f93b9ec4`.

- Change: ODK: a vet's or AI technician's ID is never sent as their name (#254)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5e57e7a29718](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5e57e7a297186dea544f0fd0ce71ff5547acfd41)
- Changes since 0.0.0-develop.468: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/6c3a0bddbb99701ef143cf3e57fb3630e7b7146c...5e57e7a297186dea544f0fd0ce71ff5547acfd41

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:0.0.0-develop.222@sha256:eaf7ca1ca7adaa3d918290f8b3a1aaa9c5635081db3335232bcf1f12477b7288` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:0.0.0-develop.222@sha256:09e831201fdbee2dbd2172db53cf823b91aa9343b85d145661d41fc4220860b3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.222@sha256:51fd6ff3f6a5fd44daa084923ee0bd03936257db27201504bc54cbe0fbb3aba2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.222@sha256:51fd6ff3f6a5fd44daa084923ee0bd03936257db27201504bc54cbe0fbb3aba2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:0.0.0-develop.222@sha256:7afcc2596e24e67308f8435f15f83e4658b2af19eca9db7481a32194ebbce25c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:0.0.0-develop.222@sha256:14edaf32ff3357d15e10349f4fccbb514d5b577d4f6a42f9d9dbdf05157f4157` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:0.0.0-develop.222@sha256:2895e96e5f49a1112681761693751628d02244c95f2439f5b62d8400697a49c0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0.0.0-develop.222@sha256:476897aa65b269e07cc82179ea78be4d45ddc37ee7cbfa14a481563c485ae453` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.469.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.468

<!-- source-commit: 6c3a0bddbb99701ef143cf3e57fb3630e7b7146c version: 0.0.0-develop.468 -->
Published 2026-11-17. Archive SHA-256 `9bdedb01855268d1827f3aa324890a475b0bfdeee089d02715b5b8c3f79700a6`.

- Change: Postman: check generated answers against Master Data choice lists (#255)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@6c3a0bddbb99](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/6c3a0bddbb99701ef143cf3e57fb3630e7b7146c)
- Changes since 0.0.0-develop.466: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/978a84b5cca01e569b2ba51e2a0c420b8febcd67...6c3a0bddbb99701ef143cf3e57fb3630e7b7146c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:0.0.0-develop.221@sha256:c1405f19a2b7710acaa4047808e2e7cbc1d1cf645d525500e85f02301ba39a1f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:0.0.0-develop.221@sha256:d726fcfb6650a0cd59a8dc06bda124d2ee17fa978932b7393a8f52987fbf5498` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.221@sha256:454432caa470b5d2549166185e09bfc4e0fc0b525c752b71cb7d2cb06d4957e0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.221@sha256:454432caa470b5d2549166185e09bfc4e0fc0b525c752b71cb7d2cb06d4957e0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:0.0.0-develop.221@sha256:e9800199ced8a3b52e8a987683551d7cc0db32ac9fe06cd9a769ecba53a0e576` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:0.0.0-develop.221@sha256:a15d4ad75bd19a955efaf714e1a33b0900248fafe744528499d086b6581e1c17` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:0.0.0-develop.221@sha256:637e408e45bf3e0118ee3d29f3560dfd166d53604621bc78cbf11533b8a1f857` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0.0.0-develop.221@sha256:37513c9cf9e96115b7f9d2f30a98a271b10b566bfdef3f9eae478a1dc281e22b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.468.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.466

<!-- source-commit: 978a84b5cca01e569b2ba51e2a0c420b8febcd67 version: 0.0.0-develop.466 -->
Published 2026-11-16. Archive SHA-256 `51bfd51708b097c443f5b76bdcf79a8cb9b00c9b772355cd2eb74241c5cb651d`.

- Change: One Postman collection for the three registries, passing on New Dev (#253)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@978a84b5cca0](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/978a84b5cca01e569b2ba51e2a0c420b8febcd67)
- Changes since 0.0.0-develop.465: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/93d20e48ca35a78bc289a030a332646dab312ecd...978a84b5cca01e569b2ba51e2a0c420b8febcd67

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:0.0.0-develop.220@sha256:ea158f2d7987d430de45f48d2b785f7a3c4e276842751be572cbbe931b40353e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:0.0.0-develop.220@sha256:bfe81433614daeed9a41cbe98cae22a8749742fac57dd088d3ae833c4ecef00c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.220@sha256:66bb0a920bb470fb9782e27e22863ccb9eb702b49324e93d3ea2897894a297e8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.220@sha256:66bb0a920bb470fb9782e27e22863ccb9eb702b49324e93d3ea2897894a297e8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:0.0.0-develop.220@sha256:2ab0cad0d426b5eb6174b47b53d137958187f313df393bf963e9e83c01d8a360` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:0.0.0-develop.220@sha256:ab980951aaceb20079611cbc52be1ff241c3acb4cf8efcc85e4c548de4a2fb12` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:0.0.0-develop.220@sha256:26bc72a5970a89751ad1c58230ac5df30ea5d2f6016eb57901e534899d74089f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0.0.0-develop.220@sha256:130431c31c06f3965aa79232305a2077b775e035a0b6a119baf1cee315786a36` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.466.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.465

<!-- source-commit: 93d20e48ca35a78bc289a030a332646dab312ecd version: 0.0.0-develop.465 -->
Published 2026-11-16. Archive SHA-256 `197fb817caef4fa455208f5d64ebf7b2618ce97fa5934af61541495e5fc4f110`.

- Change: Pin the dev values at oan-helm 3ff2453 (farmer reference setting names) (#250)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@93d20e48ca35](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/93d20e48ca35a78bc289a030a332646dab312ecd)
- Changes since 0.0.0-develop.464: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/10298fdc8b3dc52e9921a776ce714809fafc9569...93d20e48ca35a78bc289a030a332646dab312ecd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:0.0.0-develop.219@sha256:c723c28343ab1de35ef5a5566586d86dc3990701f58f5944adb013f5a07e8594` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:0.0.0-develop.219@sha256:5fc4333efc95e73ae9edc374a78158e7e53c5f7d652f5a3d9209e0583ceda1f3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.219@sha256:5b34943b9e1595e2426360d7e3d8d5fc138e6a26c47b3bd0f6525732a0bb469d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.219@sha256:5b34943b9e1595e2426360d7e3d8d5fc138e6a26c47b3bd0f6525732a0bb469d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:0.0.0-develop.219@sha256:ed739c44ac709be6fae817ec5f12c85313be446f27c645dcff7c0f9db8bec8db` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:0.0.0-develop.219@sha256:6d278ddb70eee82351e6b9ebef94f1ac835b73d7fd38f829bad77e2e50273501` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:0.0.0-develop.219@sha256:3165a9fd596d2d882669b100a1442ff7a6f81648eb67930bb3b212c8494453b8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0.0.0-develop.219@sha256:c67869f43cb18b21b166be12c1b6695fa3cc7a26ace4126971bcf948f227668e` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.465.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.464

<!-- source-commit: 10298fdc8b3dc52e9921a776ce714809fafc9569 version: 0.0.0-develop.464 -->
Published 2026-11-16. Archive SHA-256 `27c30c82f1763dce7834eff89de5ad3b2e1580f2cacb67ee7f829df7a538f126`.

- Change: Staging Livestock connector: pull with the refreshed livestock-registry-ecr-pull-secret (#248)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@10298fdc8b3d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/10298fdc8b3dc52e9921a776ce714809fafc9569)
- Changes since 0.0.0-develop.463: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/07d9bbd40b25fb7ecf8b891afe2010d6a05365b1...10298fdc8b3dc52e9921a776ce714809fafc9569

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:0.0.0-develop.218@sha256:42399a508fe931c61938549b42aac7262e7b63df7b9b6d090c74b6a5440c3db8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:0.0.0-develop.218@sha256:3057d1a0b1d7ccd1c9ce1ef1c55ad201deb88ee0e3806e49727d098a98b0df20` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.218@sha256:96f788b14db333456a6fd3f3676f0afe59a7434adf30aa345e663815ce370124` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.218@sha256:96f788b14db333456a6fd3f3676f0afe59a7434adf30aa345e663815ce370124` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:0.0.0-develop.218@sha256:a773286fd3d27273508c9bb3bcd5207f3ba64f10c5dcdecd2969c00568360142` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:0.0.0-develop.218@sha256:43ca3c898cbbd26fcb01a804b11d06eed9a3f8cf755093159b62514367348564` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:0.0.0-develop.218@sha256:b975459d003a69fdf7c398d7c7957f50af263a32187e4dc7cc9b38aefd30e77b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0.0.0-develop.218@sha256:162cc5eb8d4d871227f8c4b25d0f589ba7312ac6d2a3b2a869ae77b162473964` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.464.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.463

<!-- source-commit: 07d9bbd40b25fb7ecf8b891afe2010d6a05365b1 version: 0.0.0-develop.463 -->
Published 2026-11-16. Archive SHA-256 `41a575cf5fda78ed86c0a3914512c4e948eb26969137b8f407185c0a5ff6b965`.

- Change: Merge pull request #247 from simretyibeltal-commits/ci/eoan-image-names
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@07d9bbd40b25](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/07d9bbd40b25fb7ecf8b891afe2010d6a05365b1)
- Changes since 0.0.0-develop.461: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/e8bef753094f2502ea353d85fcca72677cc2c5f4...07d9bbd40b25fb7ecf8b891afe2010d6a05365b1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:0.0.0-develop.217@sha256:b536bfd91c1da30d5aba7dbd4791a1279d19e3f683dd73ee7bfd1d0a16856f76` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:0.0.0-develop.217@sha256:db891ce6f375e414042742b8d7846741bde917206d7d606e36a66b872e5db4fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.217@sha256:c56e7c248fcaf27f323976db7fbbaa783b466da422571cf8228a010a8e49e44f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:0.0.0-develop.217@sha256:c56e7c248fcaf27f323976db7fbbaa783b466da422571cf8228a010a8e49e44f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:0.0.0-develop.217@sha256:5f4bf3369fb57a5fb15127197de3c4aabc3af219c8911ef87719fc0e3f1f254b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:0.0.0-develop.217@sha256:37035e975c9f6f9dc74cbffa26ea5d9abd09277bbbfca9324df1a1e30a87ac1e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:0.0.0-develop.217@sha256:68e6f4116c17cf07d71b9216fb20369960a7fd1ac83f7d8b3a27557a1b9362fd` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0.0.0-develop.217@sha256:5263ff73bde7a41fcf760e489d90749febabd94db448eb23fb2016186973f19b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.463.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.461

<!-- source-commit: e8bef753094f2502ea353d85fcca72677cc2c5f4 version: 0.0.0-develop.461 -->
Published 2026-11-12. Archive SHA-256 `6b7f349dddf49b6a587c63587e1529b27b811675f3b817b0b20c723f7c8660c2`.

- Change: ci(refactor): add password protection to disposable database probe connections (S2115) (#236)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@e8bef753094f](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/e8bef753094f2502ea353d85fcca72677cc2c5f4)
- Changes since 0.0.0-develop.458: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/61a63c3ab4866ec51154bc6b22f44f7ab6621454...e8bef753094f2502ea353d85fcca72677cc2c5f4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:e8bef753094f@sha256:de4acf7bc749ac659a9b8e0acfd5cf9a502d32ad6d654bab6b2d7e8613c27bc9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:e8bef753094f@sha256:d45cb7339ad6977487186876ccc31cff6693db502fd8e024532e6c82916481fb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:e8bef753094f@sha256:81bccb61cf6e849affee2718c013f0f181e186837f17b0d994f443dafdaa50d8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:e8bef753094f@sha256:81bccb61cf6e849affee2718c013f0f181e186837f17b0d994f443dafdaa50d8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:e8bef753094f@sha256:bf321f99012df8a64fdea2f2088950fb72a98f326b62649bc42e05d9eecdada3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:e8bef753094f@sha256:2b4bedd83b22a0a9c2347f8e68492ad3dad7f79bec7c1968092711f109c0518f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:e8bef753094f@sha256:1643a7c7214e6c7b14f33d7ee7fb68ee293a69fae9dc99b4a8c2444c5472f7f3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:e8bef753094f@sha256:807875b08011f72a3b6881f6bc99f951ef6dd969697679862e4c2ee286f3794a` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.461.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.458

<!-- source-commit: 61a63c3ab4866ec51154bc6b22f44f7ab6621454 version: 0.0.0-develop.458 -->
Published 2026-11-12. Archive SHA-256 `c9c9ce8ef013aff51bfb3ff13c55b85e5ac426040ecadd38ac206c650de21f3c`.

- Change: Chart: the release keeps its own ECR pull secret, refreshed by a CronJob (#245)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@61a63c3ab486](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/61a63c3ab4866ec51154bc6b22f44f7ab6621454)
- Changes since 0.0.0-develop.457: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/0b74fcd3436fe3949c2b65ed174eb31b9b972233...61a63c3ab4866ec51154bc6b22f44f7ab6621454

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:61a63c3ab486@sha256:c7eaf74d5bc203075b965e4483c833b267feacefbc9cc5c73bc70e409c1479bb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:61a63c3ab486@sha256:1aeb1e609f28b386a046a990a17e1cef5239f94a87d61cd54f1a9e23a6f7f7db` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:61a63c3ab486@sha256:9541bb93154edad10c057674ccce942fadf6600f47558cb10ee08c771ab72f8c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:61a63c3ab486@sha256:9541bb93154edad10c057674ccce942fadf6600f47558cb10ee08c771ab72f8c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:61a63c3ab486@sha256:ee7d6d9dba4535aae59d245476b3d99fd05285d31c575cc44c615388d0447738` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:61a63c3ab486@sha256:1efb8e77e47b8f58546531fb3b2f8413f222c3b4cc97fd430634d1245a9785d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:61a63c3ab486@sha256:abd7307c7e3babd8c5055e4084567bc5b04bb046b26068158d60dd196fa42e30` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:61a63c3ab486@sha256:be4a72eacbd3d02218dd496bc3081ce852058aa24b27906db1c6642f5999ce50` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.458.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.457

<!-- source-commit: 0b74fcd3436fe3949c2b65ed174eb31b9b972233 version: 0.0.0-develop.457 -->
Published 2026-11-12. Archive SHA-256 `7be2afa0f001dbd9d91f599c0118f4d9ea5f462332c0ce858a1a429503571747`.

- Change: Staging Livestock: connector on the staging Gateway; pipeline delivers the dashboard UI (#243)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@0b74fcd3436f](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/0b74fcd3436fe3949c2b65ed174eb31b9b972233)
- Changes since 0.0.0-develop.456: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/abc345bfc6ff010eb0fc55a329ed5bc685aae008...0b74fcd3436fe3949c2b65ed174eb31b9b972233

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:0b74fcd3436f@sha256:8f294796442415896af56248a944f6add98a67f1f4b5aa9c2607090a9be0b187` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:0b74fcd3436f@sha256:9963d6383f6d95ae4179cfea54c833e508744b0294382db40127b934828bac83` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:0b74fcd3436f@sha256:ebad9b91247aab303790a884873039582af5beb9c67d3bccf7365aafea079234` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:0b74fcd3436f@sha256:ebad9b91247aab303790a884873039582af5beb9c67d3bccf7365aafea079234` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:0b74fcd3436f@sha256:662c753c81ce2761287b730824a589842887719e3f269403a37749ab917f6153` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:0b74fcd3436f@sha256:132cb1c44abd71da1de5e5474df805ef291b3753f7ec9ff148322f0e91b3303e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:0b74fcd3436f@sha256:0776894c02167975c5e5a77939629c1bc4d2af73e013413a6272a9d85a09d44e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:0b74fcd3436f@sha256:892df8bd31ebdd41858843304055c8823fc92918fe28af85daa545b3715c9bb2` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.457.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.456

<!-- source-commit: abc345bfc6ff010eb0fc55a329ed5bc685aae008 version: 0.0.0-develop.456 -->
Published 2026-11-12. Archive SHA-256 `ee35f79bbef965a9c628f1862f03876af4ca852dbf45c2bb15b12d92f36e9d19`.

- Change: New Dev: let livestock-ci read the connector client secret for the connector upgrade check (#242)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@abc345bfc6ff](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/abc345bfc6ff010eb0fc55a329ed5bc685aae008)
- Changes since 0.0.0-develop.455: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/602aed8dd912068fb3ebf08288a948abcfaaaf8b...abc345bfc6ff010eb0fc55a329ed5bc685aae008

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:abc345bfc6ff@sha256:d344064d8dc51fdff4ef8a1a1777916553aac25efb017ffd32662da28bb3c471` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:abc345bfc6ff@sha256:be9ca380038473dc9e04627bea68f7ebad8b95aafb71b5190fe0beefdeeaa4d8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:abc345bfc6ff@sha256:8c03c392968840ba349d407ab30e970be4585214c41db8e8a1c606ee55c43b55` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:abc345bfc6ff@sha256:8c03c392968840ba349d407ab30e970be4585214c41db8e8a1c606ee55c43b55` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:abc345bfc6ff@sha256:fdea0df5de0007d534d4d1e1b5793e807e91c08b272b2b7bc8171b89e1379539` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:abc345bfc6ff@sha256:04dcd5a33aeab5f1ae239faeb1d174842a41e7df6762b3733e455294a0881e7f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:abc345bfc6ff@sha256:5b4011307e0eaa91d2b2d3938527c896271634d2ad515611152909aa61787f41` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:abc345bfc6ff@sha256:c63d58fc930e4ee1c653889edf797747bd66f3a1ec3a1c117bb533c130cd5a16` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.456.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.455

<!-- source-commit: 602aed8dd912068fb3ebf08288a948abcfaaaf8b version: 0.0.0-develop.455 -->
Published 2026-11-12. Archive SHA-256 `057e6cd148b7a7cae0f8eb68dbe2b768c1eeb2599e1baa21e757deff3ac2ec01`.

- Change: Staging connector: name the build by the promoted chart's commit (#239)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@602aed8dd912](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/602aed8dd912068fb3ebf08288a948abcfaaaf8b)
- Changes since 0.0.0-develop.454: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b275e4c48b1f7b5b1b0b5ebcb67c03bb734e391f...602aed8dd912068fb3ebf08288a948abcfaaaf8b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:602aed8dd912@sha256:8f7f1473505939b043361c650de9b17d623302ec580adae77a8da3a48b3f8ce6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:602aed8dd912@sha256:5cc06dd5fbe39ba08b3c7cc181e4eece8acd0306b7c77f890ba01bcf24a219b6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:602aed8dd912@sha256:29df3c5cdfb19e6347a50e544cf91dbf77bbb2efcb8f17ea408fad0e0cfb074c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:602aed8dd912@sha256:29df3c5cdfb19e6347a50e544cf91dbf77bbb2efcb8f17ea408fad0e0cfb074c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:602aed8dd912@sha256:fd815b41bc68d4feba34a05916f4f0ddc7ba976e9e69b916c592bfeb4f25002d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:602aed8dd912@sha256:caa79694f169db384620324f31cbb04a1370de3deb5047e09e043d266e1b1663` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:602aed8dd912@sha256:528c2fdf369bb32c5fa98b973d2180470a63314065f64e69d80674cfddd9c326` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:602aed8dd912@sha256:db71e0579ce05954f6582b575eb191acbeab8ce036337ee230dbddca4ddd40dc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.455.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.454

<!-- source-commit: b275e4c48b1f7b5b1b0b5ebcb67c03bb734e391f version: 0.0.0-develop.454 -->
Published 2026-11-12. Archive SHA-256 `a6668dd53c8b14e287c117b112b81e34e7733d728cb0c435ab2385c056c3fdad`.

- Change: Give the sample approvers their declared password after every deploy (#237)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b275e4c48b1f](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b275e4c48b1f7b5b1b0b5ebcb67c03bb734e391f)
- Changes since 0.0.0-develop.453: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b053d120c8e02c59a7db0b57ca66d52d67d3e6bc...b275e4c48b1f7b5b1b0b5ebcb67c03bb734e391f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:b275e4c48b1f@sha256:5ba4bd8a5fe679e454b589a64dc6062ce033042a20352da0f1b32bea1339b65c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:b275e4c48b1f@sha256:f0284b69101022a182ff5ebe95973e411be65f5568cadf0f0cefc223b612ab1e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:b275e4c48b1f@sha256:9ee921d0017225a9e606653eeeb3d1755e3dfbed57c04d236434145479732d90` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:b275e4c48b1f@sha256:9ee921d0017225a9e606653eeeb3d1755e3dfbed57c04d236434145479732d90` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:b275e4c48b1f@sha256:456ce23705ad6acd7cbec368a0c23c8a62eeaee69e36df1975eeef84794aad54` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:b275e4c48b1f@sha256:8ef3aa47038381bb5fbcbc546136244ee60d85f6e58bd431b4613d1724460d3f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:b275e4c48b1f@sha256:83d8a357a95e166822188711fc599705b6056f06a0fc8e3908f960e40c15683e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:b275e4c48b1f@sha256:8b9ccca84c65720e713ee2ac403c569c5fc72db31244dda5f11b5dd5a115417d` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.454.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.453

<!-- source-commit: b053d120c8e02c59a7db0b57ca66d52d67d3e6bc version: 0.0.0-develop.453 -->
Published 2026-11-12. Archive SHA-256 `523ede90ec9ed6807ce3e8e8c902ef4ea46dd071a1e6021b3dd36ac6945e3bf8`.

- Change: Staging connector moves to the qa.oanstaging.com scope (#234)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b053d120c8e0](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b053d120c8e02c59a7db0b57ca66d52d67d3e6bc)
- Changes since 0.0.0-develop.452: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/798ea765f01be019ced8737c33eb11f7254e4642...b053d120c8e02c59a7db0b57ca66d52d67d3e6bc

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:b053d120c8e0@sha256:db862c5249f77ba0a8ebbd7acb81036fc797b62520cbc9a50dd86b41ded5e9a5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:b053d120c8e0@sha256:491c55b1f9bfc35e840734f20a2a18b715d86b852a5d29d215d6a7f9f26edb4d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:b053d120c8e0@sha256:fa8eb00299d7279a554ce418e01e3dfcde47e844df0d1dcdec8d0c36d0483b43` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:b053d120c8e0@sha256:fa8eb00299d7279a554ce418e01e3dfcde47e844df0d1dcdec8d0c36d0483b43` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:b053d120c8e0@sha256:29fdf78e002ccf469aaa232bffb30821d1edb4965aa4c8b84162c35fd32b9f72` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:b053d120c8e0@sha256:234cb128c8c06f7e3b72e66121b3bf314bbe973cdd14e860168cdac319f720e3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:b053d120c8e0@sha256:90cc503964e2c8f087ef7f3f651750a274832557478874e518c6ae46ef6d1574` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:b053d120c8e0@sha256:815a6b14439e57e74c552470390dd793fe1050a565d15e8e37871bca8865f369` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.453.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.452

<!-- source-commit: 798ea765f01be019ced8737c33eb11f7254e4642 version: 0.0.0-develop.452 -->
Published 2026-11-11. Archive SHA-256 `690aefc39459e65f7b895d5a7203cc7d82aab9fe285bf5b0dbe55cfc671b1135`.

- Change: AWE callback registration follows the registry's HMAC Secret (#233)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@798ea765f01b](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/798ea765f01be019ced8737c33eb11f7254e4642)
- Changes since 0.0.0-develop.451: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2eeb5e826da13a61179c6bcdd5499bc54cf1e275...798ea765f01be019ced8737c33eb11f7254e4642

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:798ea765f01b@sha256:a707980d756d167397e3c871518d48baae2dae50353acf376ef47a7e3dfd6532` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:798ea765f01b@sha256:97ad86249c40699117187531766c2b42df7775226d0bb46d84897a8ba3c023fd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:798ea765f01b@sha256:ff8da996a62b4dc8fbf1e832ca4dba0564117a918e8000493a6c15bc09fb1f3e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:798ea765f01b@sha256:ff8da996a62b4dc8fbf1e832ca4dba0564117a918e8000493a6c15bc09fb1f3e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:798ea765f01b@sha256:27dcd1270c9770389b5079639fc9bc4789849b9ce2dcee7648c0275282e3dcdf` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:798ea765f01b@sha256:25e0d1241ff68498713faae3a96e04d305bbe7b7754fac80f73ee3329c65bf5d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:798ea765f01b@sha256:e433970fa45868454e74c17353d447e61eb346bac1f4a688675289158c132983` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:798ea765f01b@sha256:17b6b255e656bcc5b852bcecfea8e295be9c789c991b3e8d3eab5619d496ecbc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.452.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.451

<!-- source-commit: 2eeb5e826da13a61179c6bcdd5499bc54cf1e275 version: 0.0.0-develop.451 -->
Published 2026-11-10. Archive SHA-256 `243d9e5a01812efaf4efc7d84041aa90dcacd8feac9071e79e5943a7da23e220`.

- Change: CI: on-demand agents: ECR layer cache, retry on agent loss, real Postgres readiness (#229)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2eeb5e826da1](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2eeb5e826da13a61179c6bcdd5499bc54cf1e275)
- Changes since 0.0.0-develop.450: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c81f3f78b6c7102d20c4016edb4b919c1dc04cd3...2eeb5e826da13a61179c6bcdd5499bc54cf1e275

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:2eeb5e826da1@sha256:c42d5144faf5690ae7ee3b580a1a71e0bb496fad18ff3972bc4d064a84f3a820` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:2eeb5e826da1@sha256:d6755f06a57699a773f2043d77c1b79eec2350c9d4acf5ccf93d4f1f0c74717e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:2eeb5e826da1@sha256:f81455935ac1c5ec6c9d538ef9d5dc58aee21794f0d7fd66d7fca49938fc3cf8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:2eeb5e826da1@sha256:f81455935ac1c5ec6c9d538ef9d5dc58aee21794f0d7fd66d7fca49938fc3cf8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:2eeb5e826da1@sha256:ba79b19ce8e4121e7444a68e39ebd679312c77162a3b563472b35572ff0708b4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:2eeb5e826da1@sha256:e748260b9eb06a14fccfdc603adae4da0e68f443c0b3fece1b0d52c884818fe0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:2eeb5e826da1@sha256:320daba33532080bb86ee7d103729bad9b4d289d4b8ff86d5f56e90e72b02358` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:2eeb5e826da1@sha256:50ea6bed9690fbc11ab8886b293e692d8123568e5638c34d678cd74b2b18620c` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.451.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.450

<!-- source-commit: c81f3f78b6c7102d20c4016edb4b919c1dc04cd3 version: 0.0.0-develop.450 -->
Published 2026-11-10. Archive SHA-256 `ca32fc106b231010f5b9c3680466f1e9e4229c1b7e05b8fe0892f22bbb2b3308`.

- Change: Give the disposable test database room and wait for real queries before each test module (#231)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c81f3f78b6c7](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c81f3f78b6c7102d20c4016edb4b919c1dc04cd3)
- Changes since 0.0.0-develop.449: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/4fd3dd7ce387d3a2d29eec06390f34f028791f7e...c81f3f78b6c7102d20c4016edb4b919c1dc04cd3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:c81f3f78b6c7@sha256:830aea1140257d00802e9c43c32882987cb73c38fdce94554c8196c7e2767901` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:c81f3f78b6c7@sha256:3844fa5ae0013ce1e06eb297e7c1851f4e13da3e48cb8a9854e3b35cbbc2adb3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:c81f3f78b6c7@sha256:11ce5c7e23d5750b0045d0f25d4f530138368b4bc5ef8bc7bf2eeb1eaedab352` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:c81f3f78b6c7@sha256:11ce5c7e23d5750b0045d0f25d4f530138368b4bc5ef8bc7bf2eeb1eaedab352` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:c81f3f78b6c7@sha256:248291df719defe3cc4a643ffc6e5b659050d5818583ff08c9954bb3ff311ab2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:c81f3f78b6c7@sha256:065aa5c4a7b2b2a02fd62e66f4cad16ee36e5cbff1c6533a30bd07c3be0c70a9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:c81f3f78b6c7@sha256:cf59b788075f2a92dc89c70a86233298045a1b435a07f7a68dce3b788144ac95` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:c81f3f78b6c7@sha256:22326a3512d20154eb47a02d97ca9c25d1902e3f1255e259d47d3793e1330ffe` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.450.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.449

<!-- source-commit: 4fd3dd7ce387d3a2d29eec06390f34f028791f7e version: 0.0.0-develop.449 -->
Published 2026-11-10. Archive SHA-256 `c08c34e9af931d524a714297b5d2b5c601056be8b520c73a2f246520f329f840`.

- Change: Subscribe the staging livestock connector to Farmer profile changes (#230)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@4fd3dd7ce387](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/4fd3dd7ce387d3a2d29eec06390f34f028791f7e)
- Changes since 0.0.0-develop.448: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/7e2729a7bf4ea6bcdb88ec1b2eba21b89a643874...4fd3dd7ce387d3a2d29eec06390f34f028791f7e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:4fd3dd7ce387@sha256:83a9494879e02afff85cf550d7579296802c15686527cbd0a04f73e28441c827` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:4fd3dd7ce387@sha256:a912a478268e540a9e098632a43f7579f7e29841954250701fb816f5662aa698` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:4fd3dd7ce387@sha256:862083b546a05dc4478c24452d6245fcccf3154648b508eba52540fa2a2eaf70` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:4fd3dd7ce387@sha256:862083b546a05dc4478c24452d6245fcccf3154648b508eba52540fa2a2eaf70` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:4fd3dd7ce387@sha256:aeff067084fa8911d5bee62ca89c3f5bf6bfd63b574343ab671d4287018a98b4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:4fd3dd7ce387@sha256:3c75e6ed91376851ebb8ac4882fa88b5b771b1b08c1d915448fb83664dbdc98c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:4fd3dd7ce387@sha256:3839c9f6b5545b81a905b6d9b4dda4a96a6e374c29c90a941fbc9fb3abb08d53` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:4fd3dd7ce387@sha256:ca37af05225f9f65d564ee757f706bdbf98347319a46eb62466a2da1f3ec7a22` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.449.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.448

<!-- source-commit: 7e2729a7bf4ea6bcdb88ec1b2eba21b89a643874 version: 0.0.0-develop.448 -->
Published 2026-11-10. Archive SHA-256 `a930418739239acf1aa2e39dee559df14d131f366581b444dd8c70c8b9c20dbc`.

- Change: Staging connector: drop the admin-auth keys that commonEnv never renders (#228)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@7e2729a7bf4e](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/7e2729a7bf4ea6bcdb88ec1b2eba21b89a643874)
- Changes since 0.0.0-develop.446: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/1c74138c15aaa4ba425cbb1a731295736797cd20...7e2729a7bf4ea6bcdb88ec1b2eba21b89a643874

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:7e2729a7bf4e@sha256:455117b1b45c3ec0128c43861bc334edbe1a934ba23d92e318ef9dd080937c95` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:7e2729a7bf4e@sha256:13fa05335272509992e4bf31ced7b82ee0a887e972771f61ed59c5d63789ab0e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:7e2729a7bf4e@sha256:ce4eae36fbd6ec67998fcb55df539db9df110614e8390f3b2f8b872ab875d940` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:7e2729a7bf4e@sha256:ce4eae36fbd6ec67998fcb55df539db9df110614e8390f3b2f8b872ab875d940` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:7e2729a7bf4e@sha256:136cce484d14d940f83eaf4cf75065bdabc562b090fbd15daa7750790f5aee1a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:7e2729a7bf4e@sha256:41c444c85580ce863661b96fe6daacca59d81dca3c2566b448a10ec7846092fa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:7e2729a7bf4e@sha256:0d7deb2697d2c1b9230d089489b99f8c496a07a522382c6432b380a0f5eb7534` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:7e2729a7bf4e@sha256:eaa6894b3557ccf6e4776f8d29b4b8879406890a0051711cfb427393aba2fc4c` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.448.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.446

<!-- source-commit: 1c74138c15aaa4ba425cbb1a731295736797cd20 version: 0.0.0-develop.446 -->
Published 2026-11-10. Archive SHA-256 `d21650d44e58d4174fcbd3c4ab7130f4f1f3db3c572b1a38df0d7165fa43aa44`.

- Change: Staging connector: expect the staging Keycloak issuer (#224)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@1c74138c15aa](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/1c74138c15aaa4ba425cbb1a731295736797cd20)
- Changes since 0.0.0-develop.444: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/684febd3b7730edba1a62a200970f91069cf770e...1c74138c15aaa4ba425cbb1a731295736797cd20

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1c74138c15aa@sha256:244de208699f7d1583310e24159281b9f61e68b349bbc11359b28ea7f410d5d6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1c74138c15aa@sha256:90724a2134898fd9b6aab30434a71dc2065ea454a289df176155fd13ce4b08c0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1c74138c15aa@sha256:bd65af5e3d3b4b732a7f634e27efa608343ce1af1cf04eb21851cfbebb428fd3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1c74138c15aa@sha256:bd65af5e3d3b4b732a7f634e27efa608343ce1af1cf04eb21851cfbebb428fd3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1c74138c15aa@sha256:6777b92d8a6750a8385cb04b57c0e4786bd506261b7e70e03241019377824194` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1c74138c15aa@sha256:0ff40275d527a8bd3c3c9f1dd02655e0de9c2d7b8e91cdc9a8487837cfb600fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1c74138c15aa@sha256:b64a9e31dbd07cba822f4b4d5abe70a181b578a846f91a6047e9bd9e4716e5dc` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1c74138c15aa@sha256:cd9510b560d92644563edc2bb690acbbb1b904dcc91e62dd881c1fc3c806101b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.446.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.444

<!-- source-commit: 684febd3b7730edba1a62a200970f91069cf770e version: 0.0.0-develop.444 -->
Published 2026-11-10. Archive SHA-256 `5e8b23fa725b79110e3e060d42479b5e54ce27ad364b3d74f55c9945d23491c0`.

- Change: Add a load sample data option to the staging build (#222)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@684febd3b773](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/684febd3b7730edba1a62a200970f91069cf770e)
- Changes since 0.0.0-develop.443: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b6656cdfba74e284013b774d652daf626ad617f3...684febd3b7730edba1a62a200970f91069cf770e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:684febd3b773@sha256:8588a8673dc17667d4abde75ef25f03466e4a3c7dd656fe87b0b7aeeb0640a6b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:684febd3b773@sha256:343327f45b0b6826847b8a723e57a252188656dbf098ca55a6829eeb52b02593` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:684febd3b773@sha256:96cf8f68236e6270dd3117ae5dc0ef27e04f978c1484ad521c86d521cdced4e1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:684febd3b773@sha256:96cf8f68236e6270dd3117ae5dc0ef27e04f978c1484ad521c86d521cdced4e1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:684febd3b773@sha256:2c32c27f17093d5b500069f0fde56d711a8cf895f7ebe941fa052ae13a03f209` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:684febd3b773@sha256:f80c1d98d313c2abb4d401410999fd1acead6e49a978f01843b9bbf243302ba4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:684febd3b773@sha256:097da9d8ccc1336f6520484594cd711655a93bc3a482658edce989a5f4c89289` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:684febd3b773@sha256:87775242328412aad13ff80ee6ba1d996d5b66e2388f9e835b354faba352b45d` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.444.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.443

<!-- source-commit: b6656cdfba74e284013b774d652daf626ad617f3 version: 0.0.0-develop.443 -->
Published 2026-11-10. Archive SHA-256 `f056be27cd308247496ce612997434ac8b58b9059107a01202705e195c17a9b2`.

- Change: New Dev: point the ODK connectors at odk-central.development.oanstaging.com (#213)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b6656cdfba74](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b6656cdfba74e284013b774d652daf626ad617f3)
- Changes since 0.0.0-develop.441: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/418c8fab326cee99d08aaf59a914c6afb8ecf7a9...b6656cdfba74e284013b774d652daf626ad617f3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:b6656cdfba74@sha256:e6726465d2941204f1a696944043fca0843d1ec3d3fcb97222f369adae0ee630` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:b6656cdfba74@sha256:26c5fd89e500752631b758f303e7d2e8459d0fea682cbc93fd4704af72016fea` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:b6656cdfba74@sha256:128c360c0fe59607a8a30315e57102ec313d06badc9fe540fcfdca9d52ad7dbc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:b6656cdfba74@sha256:128c360c0fe59607a8a30315e57102ec313d06badc9fe540fcfdca9d52ad7dbc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:b6656cdfba74@sha256:fd8837e565ebc8293dea3000847177016e3aef2d8e49df5f3830b452735de307` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:b6656cdfba74@sha256:0e3313ef4acd39f150b3cfdef1d02e09dbb57d8b28a8882b3c910d337108c6ba` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:b6656cdfba74@sha256:77564efdad743018f2683f08c935d92efae0cb7f5e889974e634df769706282a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:b6656cdfba74@sha256:d0e0566f045079106cacebb8464d03e717974923c361daac1fea9fd1db1ab5f9` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.443.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.441

<!-- source-commit: 418c8fab326cee99d08aaf59a914c6afb8ecf7a9 version: 0.0.0-develop.441 -->
Published 2026-11-09. Archive SHA-256 `dac25151b0beb31b0861a400aafe870071e6fc5a8b00a854983d7cb96fd8ffb3`.

- Change: Merge pull request #218 from simretyibeltal-commits/revert-app-publish-v2
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@418c8fab326c](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/418c8fab326cee99d08aaf59a914c6afb8ecf7a9)
- Changes since 0.0.0-develop.435: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/cd63c4c20c6302d2f4696e58cae97f958ce0cec6...418c8fab326cee99d08aaf59a914c6afb8ecf7a9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:418c8fab326c@sha256:d1cc9759f3835d073270cb32e3a1dfa4686f4aa02374f8af96928b3cffca26f1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:418c8fab326c@sha256:aea7c59bd4393613bca3291f57f89d9953dd08bdc996c3ef756bc3db280158a7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:418c8fab326c@sha256:43a774ce42ecf7e5be28535e1cabe62182d90829351a3bde69679503d9681ae9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:418c8fab326c@sha256:43a774ce42ecf7e5be28535e1cabe62182d90829351a3bde69679503d9681ae9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:418c8fab326c@sha256:3431f13a6ab0b185465a7f20e1ace6b17accdebe53b87f7223a0400a1f17d29e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:418c8fab326c@sha256:ddb012e2efbed59200b55a07b5059fc8a9f04b9bab46985371a23fdf3ab00f16` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:418c8fab326c@sha256:33a01eab2e215ae8975b14494956e9700aa92abbaaf6418ad71ccdfd49f818af` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:418c8fab326c@sha256:88183b6ca403f1d46800cfed1ce524a3880ea92bc551c9866e03fcf8de9ced04` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.441.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.435

<!-- source-commit: cd63c4c20c6302d2f4696e58cae97f958ce0cec6 version: 0.0.0-develop.435 -->
Published 2026-11-08. Archive SHA-256 `27cf2432150601e5fc37fdfa4de8d0445276513ee1e9d7c9867c81837e04a2e7`.

- Change: Seed renames the Farmer-reference tables before it writes the archive (#210)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@cd63c4c20c63](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/cd63c4c20c6302d2f4696e58cae97f958ce0cec6)
- Changes since 0.0.0-develop.433: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/455e6ec2eac4e5e12a5719df558efb3a6d40b989...cd63c4c20c6302d2f4696e58cae97f958ce0cec6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:cd63c4c20c63@sha256:4f690993e85241f81289acaa96f6c2f0c2cebcdd1bf61c4f9d25640c8b44c02c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:cd63c4c20c63@sha256:6a181e723f8cab172d0e12112370936d925f63ab70ac35c99b4edb0a278f8582` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:cd63c4c20c63@sha256:054b7f32064b1cea9483c8ece0b06d69f6aa749ac2f907660fd7120e2c3b174d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:cd63c4c20c63@sha256:054b7f32064b1cea9483c8ece0b06d69f6aa749ac2f907660fd7120e2c3b174d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:cd63c4c20c63@sha256:06a6a3cbbda0fa1c62ca55789596d077ab3c3ec7be2adf9b8b37881f72bfd56c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:cd63c4c20c63@sha256:743ef4dd7ef0beb4e54f67bb0d71877673f841e110b7daa93ab498479188dea6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:cd63c4c20c63@sha256:65d97767e053614f871eed9fd770d8d59e04c3893cca44a34c835e1160f068c9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:cd63c4c20c63@sha256:b5c22bcd5e2caf546a67a098a96712f716b95d4a21d6a69fc31215f96e211da6` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.435.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.433

<!-- source-commit: 455e6ec2eac4e5e12a5719df558efb3a6d40b989 version: 0.0.0-develop.433 -->
Published 2026-11-08. Archive SHA-256 `b8eec5f698bd8d46c566309682b1cd655985854cb3647ce12896fbd62b1eac6d`.

- Change: Replace the stale parameter test with a check that the pipeline takes no parameters (#211)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@455e6ec2eac4](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/455e6ec2eac4e5e12a5719df558efb3a6d40b989)
- Changes since 0.0.0-develop.426: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/cc5b130f5aeab6e98d56e80cab9217ee68088f07...455e6ec2eac4e5e12a5719df558efb3a6d40b989

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:455e6ec2eac4@sha256:fa5204d32d9f150b2a0427c1ffb6ae30b4382caf19359819027f302e04dd7a47` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:455e6ec2eac4@sha256:c3ef43b3ccbe4a39add9792257cce2f51cc7e82c70bba580c147d755a714b02f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:455e6ec2eac4@sha256:3e417f0273beceea584f9fde6c0c45eb61d8b2d47dd84b58fe5f3a8c734bc24c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:455e6ec2eac4@sha256:3e417f0273beceea584f9fde6c0c45eb61d8b2d47dd84b58fe5f3a8c734bc24c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:455e6ec2eac4@sha256:0e29d432b49170be9aad7e7349e0d897da66882b3e5be2432e03a332c6b22166` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:455e6ec2eac4@sha256:9a579758a5eb3905a70c8953ec74ac8a83ab4dc8f33c15c4a649f5666a6f59fc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:455e6ec2eac4@sha256:909bcd34cc1e7865d9d07de3f2c974a14a59883aae70279501b263a7cfeb5653` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:455e6ec2eac4@sha256:6d6bd625cc17e2f1ad087828d0a64eb9cce1d51ebf0bfce78219c06e895a1254` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.433.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.426

<!-- source-commit: cc5b130f5aeab6e98d56e80cab9217ee68088f07 version: 0.0.0-develop.426 -->
Published 2026-11-05. Archive SHA-256 `efb8a761dd304fbc7108ede269cff6c1a5866d020c910ebae37c358fcb892265`.

- Change: Merge pull request #199 from asmitonweb/promote-staging-without-rebuilding
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@cc5b130f5aea](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/cc5b130f5aeab6e98d56e80cab9217ee68088f07)
- Changes since 0.0.0-develop.424: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/e5082c54e7ab7404902c324d9ee86ae920a166d2...cc5b130f5aeab6e98d56e80cab9217ee68088f07

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:cc5b130f5aea@sha256:5c6c14ea7011cca09cace8f34d441dc5c1e1592a9fa8a1f3e6d504a71d58f123` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:cc5b130f5aea@sha256:7678c266d04b4a5d8f368af6a22067fe9281be11d8faae027066886b7151e555` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:cc5b130f5aea@sha256:a3378894d49cb3267ef0364a25452428c6779f5a0793e0b55a87ff3907be3fba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:cc5b130f5aea@sha256:a3378894d49cb3267ef0364a25452428c6779f5a0793e0b55a87ff3907be3fba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:cc5b130f5aea@sha256:8e2b12e2fcacb8de4b830fe8979630798218f8759daf92ad0e0382ec3460622d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:cc5b130f5aea@sha256:9e1a17531f33ae7b23312770c542e2073688324867860a61a0f72512efd24e8b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:cc5b130f5aea@sha256:c23f11a12c2e8b7d12edd2581cbfb927acd5174a99b80ee5e770cae88085a336` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:cc5b130f5aea@sha256:0e6a34e3413b317261a74f5dc878fec4573b173f435890ab957d170fc2a6120e@sha256:f105a023e2cf38149ae194eefae91d9d9a9d8ab8c6839a5b8d8c3a2d40958ce9` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.426.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

## 0.0.0-develop.424

<!-- source-commit: e5082c54e7ab7404902c324d9ee86ae920a166d2 version: 0.0.0-develop.424 -->
Published 2026-11-05. Archive SHA-256 `bbc15f61c8ed1081c6b56d814bbb1a6f843dff9f833d9bb5f6ff29fbd8b2a5d1`.

- Change: Move the Livestock chart into this repository and deploy the chart each build packages
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@e5082c54e7ab](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/e5082c54e7ab7404902c324d9ee86ae920a166d2)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:e5082c54e7ab@sha256:ff7100de2038fa19c2c8b2043021521f360fe106187610b81f5f7d65b91de5b7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:e5082c54e7ab@sha256:5ad5d05addcf08c4a03ecfe5d17cac2244d7a309ca9c62f40970424bedd290bf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:e5082c54e7ab@sha256:d839a0535588d7c9fe5bf79135a01d0fe12ceba351e9c6dcd2d145d4bd907783` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:e5082c54e7ab@sha256:d839a0535588d7c9fe5bf79135a01d0fe12ceba351e9c6dcd2d145d4bd907783` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:e5082c54e7ab@sha256:48ec19309180d11c993ac9be2c3df1cf0ef73764e699bed54c3a43545d274095` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:e5082c54e7ab@sha256:18b2b2885546c5c1c5929d93edf50159360efda95219a480890a00de290b1cd3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:e5082c54e7ab@sha256:84141e4a37c54f85de9ed52fa621e4e4bb6243d8dd802f56f56a61c0d444814c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:e5082c54e7ab@sha256:b2d470d8a6e7f33a468dd09049e902ccc1015e2c386aabd0f694ae0e42825870@sha256:f105a023e2cf38149ae194eefae91d9d9a9d8ab8c6839a5b8d8c3a2d40958ce9` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-livestock-registry-0.0.0-develop.424.tgz -n livestock --reset-values -f environments/dev/values/livestock.yaml --wait --timeout 15m
```

