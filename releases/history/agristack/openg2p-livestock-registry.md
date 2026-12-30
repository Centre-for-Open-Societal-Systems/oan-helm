# openg2p-livestock-registry: agristack history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.5-agristack.11

<!-- source-commit: 24debbc14801b0f67326d7ffa7a981aa8c678156 version: 1.0.5-agristack.11 -->
Published 2026-12-30. Archive SHA-256 `323cb23fcbd0f5451c841cb664aed5753b2f10c53d60d2310882cf0f71c08b66`.

- Change: Let a partner search Livestock by the farmer's ID (#411)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@24debbc14801](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/24debbc14801b0f67326d7ffa7a981aa8c678156)
- Changes since 1.0.5-agristack.10: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/35d8717f75e314d45d2a88fe3dc67eb74d1f3b25...24debbc14801b0f67326d7ffa7a981aa8c678156

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.11@sha256:f8b9f57c03c19019ff15494bdf8465f091eacb456eca6a5b6d5bf34d3f6d49d9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.11@sha256:7c3b8799909bfc8481faf7520634405aeaba96a6554502ac0a2f26f3a9d8b5bf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.11@sha256:fd4949f63d89b6c9a2a4ccc54dec6b0433a241372616c330acacba9363f2c863` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.11@sha256:89136b4af897f56e84bbfd058bc98eb0a01042ae0fd97e968daad4b0da1d2329` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.11@sha256:89136b4af897f56e84bbfd058bc98eb0a01042ae0fd97e968daad4b0da1d2329` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.11@sha256:ca5959b8779ac55fe72537bf36bb1057886b315cd95b7820c9c6a5853f3a13c1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.11@sha256:7174ce94456027ef8444b9bb8177886816258964c9b92a4e33f367421970028f` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.11.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.10

<!-- source-commit: 35d8717f75e314d45d2a88fe3dc67eb74d1f3b25 version: 1.0.5-agristack.10 -->
Published 2026-12-30. Archive SHA-256 `79bb68da8cae3b94b6fb0757083877bbc7aba88b0a3f407958d5645cbf72700d`.

- Change: Look at the queues a new farmer passes every 15 seconds (#407)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@35d8717f75e3](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/35d8717f75e314d45d2a88fe3dc67eb74d1f3b25)
- Changes since 1.0.5-agristack.9: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2bd99dbfdd2241fd47ef10afdd99d8fec21ef549...35d8717f75e314d45d2a88fe3dc67eb74d1f3b25

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.10@sha256:94644c07877f6636e3123ad8a7367b387bcdea76e4450870249d2be38565d955` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.10@sha256:21629328b385210de919342cff27d6839ff15fc717a1a20ed6b0d773e75f27ce` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.10@sha256:e8f0778bc243354f25c04aa9f1a777711ce05b9c7244fc6cc825a7667a6ca7f4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.10@sha256:dbd61d17010fa0e4bfd06fb403fe77249e2e6be92be09d6762747a7daef4c5e1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.10@sha256:dbd61d17010fa0e4bfd06fb403fe77249e2e6be92be09d6762747a7daef4c5e1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.10@sha256:73a5031b962daad2b76c3cd54de635d287865e0f710db1638e6b4191f582fb66` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.10@sha256:1b1bd7d0643f45d4726049cca7eda3e6b5e32c6b0c8988e72f1acdd7cf2702f9` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.10.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.9

<!-- source-commit: 2bd99dbfdd2241fd47ef10afdd99d8fec21ef549 version: 1.0.5-agristack.9 -->
Published 2026-12-30. Archive SHA-256 `0a3af3d33f7851bf9d944bc208f95c5da10b66dae7fd5422883517316120ac9e`.

- Change: Give approved Livestock records their ID (#406)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2bd99dbfdd22](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2bd99dbfdd2241fd47ef10afdd99d8fec21ef549)
- Changes since 1.0.5-agristack.8: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/3626f5cc4d93c86459de200b762d0fc4aa82bc7a...2bd99dbfdd2241fd47ef10afdd99d8fec21ef549

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.9@sha256:feb70f694465ef683e260b5d00f364a7e0318fab8122c6b1f4b112136c3fda72` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.9@sha256:51d3ac8da6de902ceaf7536f6c748b2310b87e75846328e9d34e420f08404fe9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.9@sha256:813a15e711ab2d3a64b33843f71cd7dd2012b7630719d7aa1620e93bf7532c52` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.9@sha256:6aad767733fa07903518495db9cf03006ee0f832318fb93da34c1610175f3ad7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.9@sha256:6aad767733fa07903518495db9cf03006ee0f832318fb93da34c1610175f3ad7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.9@sha256:2f3ea3f49591204244cd110225adeb2e882c8abbd36194eef90bbdaa5c0e7f67` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.9@sha256:85cb0d75890c5abcfc56f96e2264a2fa1629ec41c5dd3d903f936b8fe36ccbde` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.9.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.8

<!-- source-commit: 3626f5cc4d93c86459de200b762d0fc4aa82bc7a version: 1.0.5-agristack.8 -->
Published 2026-12-29. Archive SHA-256 `7abddfc38b6eddec83ecfda3d1b61f7fe2d5197b8466abbe26b811e9eca40384`.

- Change: Find the sample farmers by FAN instead of FIN (#404)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@3626f5cc4d93](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/3626f5cc4d93c86459de200b762d0fc4aa82bc7a)
- Changes since 1.0.5-agristack.7: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/20d2f80f4759467abc13f3c9609a3ead6f58bb46...3626f5cc4d93c86459de200b762d0fc4aa82bc7a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.8@sha256:213008240aaddabf3b72d0c5704e33ef28d262e9bf98c9d4332a8f0925489c30` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.8@sha256:cbd1bb85bf60e38062e0c574ecd05042b0ead0e7439a1d3fffcb6d0b26e2b1f3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.8@sha256:273f6a3b9aff1e0cffe25fa68a5d3e4b3f9e68643d1d3ef501a508a4bb3d2fef` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.8@sha256:a25bb9850c6d335940003ac327e9c14ff3ff567852aafed3240597e74a1be963` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.8@sha256:a25bb9850c6d335940003ac327e9c14ff3ff567852aafed3240597e74a1be963` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.8@sha256:d5125953213d2c3866542946f206a7ef33f51b1b996a8e16f41eb4514320b006` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.8@sha256:49a8e5f2cdeac5ebe6aaf24dc2fdc65699db6598a3852b82b74e9c2a5533f3a2` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.8.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.7

<!-- source-commit: 20d2f80f4759467abc13f3c9609a3ead6f58bb46 version: 1.0.5-agristack.7 -->
Published 2026-12-29. Archive SHA-256 `c4092504ca9a7e441ec87b5b5e185c2c3c620ede8410050eb6c4e5edf091bba8`.

- Change: Ask Master Data for one place instead of the whole geography (#402)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@20d2f80f4759](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/20d2f80f4759467abc13f3c9609a3ead6f58bb46)
- Changes since 1.0.5-agristack.6: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/59de09974bf7dc74004a15875781a853c2362e45...20d2f80f4759467abc13f3c9609a3ead6f58bb46

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.7@sha256:9b5b72828c11606362b862b56c8cb3b825613b4c37c578574704455e435dda5c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.7@sha256:90096ab0a22c273cc841e55e2c82f1b4fc0a26dbc92072f2f5351bf8b6f5f8f8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.7@sha256:ecda12ff39cb251adbbec04fb809bba5af4fe1843b82100ccfb709af970a09ac` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.7@sha256:f17cc1a09d18beadc636e585032849dea7033030ed98b555c8f3983ebcb834ac` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.7@sha256:f17cc1a09d18beadc636e585032849dea7033030ed98b555c8f3983ebcb834ac` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.7@sha256:cfc643b7bb1cbefab0c86cdccafe2be6630dc7c938185dc961502e7492e1f429` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.7@sha256:aa4d085c980f9a9a00e88c2efe4e8779e84d275062959d520df06e6a24e99c55` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.7.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.6

<!-- source-commit: 59de09974bf7dc74004a15875781a853c2362e45 version: 1.0.5-agristack.6 -->
Published 2026-12-29. Archive SHA-256 `4d88594e7a3a84dc4069a5a2d5af0644024659ddf3c22d0cb6f3b77e657e921b`.

- Change: Check certificates in the sample load job (#400)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@59de09974bf7](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/59de09974bf7dc74004a15875781a853c2362e45)
- Changes since 1.0.5-agristack.5: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/97280ae12acb1bbe3a58eda50e192d8b10a5967b...59de09974bf7dc74004a15875781a853c2362e45

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.6@sha256:440a8066726c1a2c191e46aa158fa27fa199bcc942745157cb9eba32755363e3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.6@sha256:65332507df17aedfa25e64fb10f1155caf13e61cb2542625750382a01f6405fb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.6@sha256:bfc36ddd2d3e2ef58c87250ad468c03be9ef4f9af93f029afd894767bf3fecbd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.6@sha256:a87cf7b4554a5c18b6ad5e88b94475cca084c9302960854c54502ea450f6140d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.6@sha256:a87cf7b4554a5c18b6ad5e88b94475cca084c9302960854c54502ea450f6140d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.6@sha256:33a1dc55e380ac5c51c572a11e023f1f92637e0ed079ed4b4da2d86565f2d345` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.6@sha256:86987273242cad963d6ad866744a6e60e27a51b419be3395cb6ce6f15991a54f` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.6.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.5

<!-- source-commit: 97280ae12acb1bbe3a58eda50e192d8b10a5967b version: 1.0.5-agristack.5 -->
Published 2026-12-29. Archive SHA-256 `f43e1ae8e07b60ce63ca062448671390133031786c053b2babcf5c0010fd7e22`.

- Change: Pin openg2p-data to the corrected sample pack (#399)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@97280ae12acb](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/97280ae12acb1bbe3a58eda50e192d8b10a5967b)
- Changes since 1.0.5-agristack.4: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/d6b326c32266eca247e1f79d8b7f4ca6b327f35e...97280ae12acb1bbe3a58eda50e192d8b10a5967b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.5@sha256:40935fbec01ae6d2fa730d3d71092ebb49bc15aa0534b0e2b122f71b3696ae75` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.5@sha256:83c67555d7b3d0cec568f5c3fca34846edcfd58f1f1a877169feab9f404c158f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.5@sha256:03e0d18b8030481411466c2ca4c59a195802f93a1cf80d5bda7ae0fc8043ec27` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.5@sha256:86f92a40af41546464bbab3208b1fcb644a54c46a9e23185e64018c59c68955c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.5@sha256:86f92a40af41546464bbab3208b1fcb644a54c46a9e23185e64018c59c68955c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.5@sha256:41b2a213d801b51fcbb9c0f7b23afdc954f6cd8ccd7c10ba398fc346358e2669` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.5@sha256:ea62139f65062825cb1e421659d21ef046d850a87596faec1a764477bc91fea9` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.5.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.4

<!-- source-commit: d6b326c32266eca247e1f79d8b7f4ca6b327f35e version: 1.0.5-agristack.4 -->
Published 2026-12-29. Archive SHA-256 `24071bf140968aac496e53410e11e0763a66dd8d3c756ba4b5db1b8f294cd9d7`.

- Change: Run the sample load in its own job, with the Farmer Registry settings (#398)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@d6b326c32266](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/d6b326c32266eca247e1f79d8b7f4ca6b327f35e)
- Changes since 1.0.5-agristack.3: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/3aa1aa8bc630bd344f2d42950a9848216a17ece4...d6b326c32266eca247e1f79d8b7f4ca6b327f35e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.4@sha256:1d2c6cd27c502da5d0b26cbb440f35454d2db8fba49339b0eb200e24407f7da5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.4@sha256:b1a05d9f86debac8f68dce204ae9af9b7b1149e664abf6ad3b3729ba6397e71c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.4@sha256:6ab87476e0cdac80e71c5f9ee91a8dd7fd85ce6cc1160b830dbc127878c9c5fa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.4@sha256:25ab1ae915aa3e32696b337291b24dcae122d271fe716fea56ef103e5313235d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.4@sha256:25ab1ae915aa3e32696b337291b24dcae122d271fe716fea56ef103e5313235d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.4@sha256:e501d7310d85208c8afbb0e8ed9970a41257c4f00e9bfc9259e5188e5e4d33d4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.4@sha256:6480ea9fb0f88a18f4ac812e80d83364de8f4ecc66bf9343ebed50e5173a0754` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.4.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.3

<!-- source-commit: 3aa1aa8bc630bd344f2d42950a9848216a17ece4 version: 1.0.5-agristack.3 -->
Published 2026-12-29. Archive SHA-256 `fe370ec268a676b1e19fe8b87a3522797c1d0e1b085b6f45be5c4fcd24870258`.

- Change: Run the language test in the checks (#396)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@3aa1aa8bc630](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/3aa1aa8bc630bd344f2d42950a9848216a17ece4)
- Changes since 1.0.5-agristack.2: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/db29a4d5a5615319195c43a043d340ed08f77d78...3aa1aa8bc630bd344f2d42950a9848216a17ece4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.3@sha256:59986fdfc2c24523a510b86ca2e2c09d122f546ab706403e949407c20d01d37a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.3@sha256:a14be7fe27482e87d121d11e01f70a3e1739030263be8bd20ac171efaca349c3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.3@sha256:7f7202a2aff155b4b1ca87f58b66350814aacf6e73f23ea308fa7d13530e9ef8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.3@sha256:e9d52c61e8e5b386f7c789adb7955130aa494a3b39e506066553debb50343e7e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.3@sha256:e9d52c61e8e5b386f7c789adb7955130aa494a3b39e506066553debb50343e7e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.3@sha256:9ec5c1dc7ef4ccb7a198c46a46b75282199c186fa1d4e46645ea392897639074` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.3@sha256:ea389d32306268c40635f5ce2c9b1c0130bf5ffddd3b1988fa098a2929b4ee13` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.3.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.2

<!-- source-commit: db29a4d5a5615319195c43a043d340ed08f77d78 version: 1.0.5-agristack.2 -->
Published 2026-12-29. Archive SHA-256 `9eac95a02e021b7f21ec3cc6821ab64e4e2d5a32eae4c62a9bfcb808c87fcfcd`.

- Change: Add the missing common words to the language file (#394)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@db29a4d5a561](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/db29a4d5a5615319195c43a043d340ed08f77d78)
- Changes since 1.0.5-agristack.1: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/bfe5c6193276cfefb1e473ffb8b0b3b493b64ff7...db29a4d5a5615319195c43a043d340ed08f77d78

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.2@sha256:f548a59e7589a10b5a3b13d386736450b26731bed527b9bd1b43a7713212fe27` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.2@sha256:e244dcb3ae3742991413d4d6223550cba32944d9cc87d76380cb3cfc189dac1b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.2@sha256:ebccc8a6dc0e09340ca6f636491244e229b5ca2b64118ba385714e2d37edd997` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.2@sha256:793b8cac4ab832360989310cc6b1c41056d330e4c49fe08e82a56e5d78b81d55` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.2@sha256:793b8cac4ab832360989310cc6b1c41056d330e4c49fe08e82a56e5d78b81d55` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.2@sha256:8a5afd9cd05282f04e89f14c6e789dbd95db3af10df6af3ee60e488bdf3af904` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.2@sha256:3b1ec33accd8cf431b6da276755230791d36881438f5583549e47a006705756e` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.2.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.5-agristack.1

<!-- source-commit: bfe5c6193276cfefb1e473ffb8b0b3b493b64ff7 version: 1.0.5-agristack.1 -->
Published 2026-12-29. Archive SHA-256 `fe0e43aaad158605a516d2141615117881d6e448a25684a744645f91cff55a28`.

- Change: Test that a refused livestock table leaves nothing saved (#392)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@bfe5c6193276](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/bfe5c6193276cfefb1e473ffb8b0b3b493b64ff7)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.3.2:1.0.5-agristack.1@sha256:79749b3f310b6c7ea33b2e95a3eedb239d0551d9b37956c3df08fd49c7830cc2` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.3.2:1.0.5-agristack.1@sha256:c6da50b0338059e080c77da4a3f3f343a4033fcb372221c70359dbacfe9883b9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.3.2:1.0.5-agristack.1@sha256:5b139ea077e9d6e32473054d77701e0801abe3de691d9f67a8c9ec0d6cd329ae` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.1@sha256:4db6d7aedf0588ce697bd336c1797f4cadc444f2b6584439d149edb3e9335cfd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.3.2:1.0.5-agristack.1@sha256:4db6d7aedf0588ce697bd336c1797f4cadc444f2b6584439d149edb3e9335cfd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.3.2:1.0.5-agristack.1@sha256:02d33c3944002d8ae6c1ab88fd192e134814cc7843b20ab627f566f022693156` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.3.2:1.0.5-agristack.1@sha256:52888790236cc72eabe3d7cc4a259eefd62f6ea98afd515955667ac0c74da92a` |
| `dashboardApi.image` | `eoan/livestock-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-livestock-registry-1.0.5-agristack.1.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

