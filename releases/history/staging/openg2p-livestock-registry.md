# openg2p-livestock-registry: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.7-staging.20

<!-- source-commit: 148975ec5e2841af6a0dfa53247449a8641e4a6a version: 1.0.7-staging.20 -->
Published 2027-01-01. Archive SHA-256 `efbd256f83bc8d492208f87ec8b9a670a98909ce14aef3946f7f664ea9762362`.

- Change: Keep idle connections to the staff and partner APIs open (#420)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@148975ec5e28](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/148975ec5e2841af6a0dfa53247449a8641e4a6a)
- Changes since 1.0.6-staging.19: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/29daa0476c5afa953f991f1a6433913c39aa669a...148975ec5e2841af6a0dfa53247449a8641e4a6a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.7-staging.20@sha256:b891355c4e47b4e5ea73997be092479dddf4a2bd3ee1d700f647cdcd0ff01208` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.7-staging.20@sha256:868e4975ba017de3cb27b1fbf5a0e04c58bfec792696accf325aa8e41f1ac41e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.7-staging.20@sha256:3fb9f5dd2055cecc6b1312c022b1275feab23522e60dcd3e3212cd8021ba5cfc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.7-staging.20@sha256:3fb9f5dd2055cecc6b1312c022b1275feab23522e60dcd3e3212cd8021ba5cfc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.7-staging.20@sha256:4a936a9570c52dd005eff542549c199052e048409ab05a6f1a78f23320f2f220` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.7-staging.20@sha256:7ebad162f8d27c60ded1a81c142215ead887fe9830469810d23f69771b6ce222` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.7-staging.20@sha256:4062c10c3b75a3bf866ad13c3f5655d08c6c0763a5cc349edbffa991a408b897` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.7-staging.20@sha256:eba1b069ad20e6f9d207e1e57a646e0df5c5044ace762fd111f2a529df55de2a` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.7-staging.20.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.6-staging.19

<!-- source-commit: 29daa0476c5afa953f991f1a6433913c39aa669a version: 1.0.6-staging.19 -->
Published 2026-12-29. Archive SHA-256 `889bb138337e18d19f9a6dede2a6f9fa8cab25223996b5422a6eed49e9568193`.

- Change: Set staff UI keep alive timeout (#395)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@29daa0476c5a](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/29daa0476c5afa953f991f1a6433913c39aa669a)
- Changes since 1.0.5-rc.1: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1...29daa0476c5afa953f991f1a6433913c39aa669a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.6-staging.19@sha256:e58f12a5e71140fd15cbf8ed6220c6ca825ccf1eb0133c07141f391091525db6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.6-staging.19@sha256:9a4c223121b030bf10c2d34d1dca70ed01b1b358329d02b4a8f079e4c3c1b751` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-staging.19@sha256:06cd42ad3359a13f97d954b44e6d238c3eb82a94649a20b5bbde944bed879976` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.6-staging.19@sha256:06cd42ad3359a13f97d954b44e6d238c3eb82a94649a20b5bbde944bed879976` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.6-staging.19@sha256:278d1fd500af196d905e42787308ef27f7c0547a1a463beaee5b5b512d1f99ff` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.6-staging.19@sha256:89225965923526001aa4058b9470e4b880ea139916d42c0d0dc834523588f916` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.6-staging.19@sha256:2f2f4d237992bda591301354d6bda5cd21e9900115391087c09c5b612dc54991` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.6-staging.19@sha256:af96f9fed2bbcc9d3c99fde283020f77881b46e41e9291f8c76fb37ee5d73820` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.6-staging.19.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.5-rc.1

<!-- source-commit: f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1 version: 1.0.5-rc.1 -->
Published 2026-12-28. Archive SHA-256 `ab261015dc3372c6ed0e5101cda73758d500ebd10f8c8ac75951a4aabab3306a`.

- Change: Merge pull request #376 from Centre-for-Open-Societal-Systems/fix/green-checks-latest-run
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@f2c79c18d3d5](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1)
- Changes since 1.0.5-staging.18: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1...f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.5-rc.1@sha256:2b11452d24ff2df411ae841cfa16eff7dddb9bca808b19ae6c0ae1744e66acc9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.5-rc.1@sha256:7daff1798a3cb74ec24e152efea3c5a6250c4dfca3791209ebe3a3b0e6ab2bba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-rc.1@sha256:41ab7955642a485812dffadfdcf1c64ac2bf791233f688061939dd163485d8b6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-rc.1@sha256:41ab7955642a485812dffadfdcf1c64ac2bf791233f688061939dd163485d8b6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.5-rc.1@sha256:cc8c0fbd55bfd377489463cf89d5b3a33269d76efcae5bc04f2ce8dc6387f190` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.5-rc.1@sha256:4514354534220f6313c73ef0ee5bfbbc9bf85a7e9aaa0c22b4948ad60ba99744` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.5-rc.1@sha256:4af0b81a3fddc7b862fe4d357e7844207e1641d1883ccdcd5a24d9fb66d786c1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.5-rc.1@sha256:52b4e704523c951dac5b850473f1a065d052f8792a9bcadb1cf8db3b71a45089` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.5-rc.1.tgz -n live --reset-values -f environments/ati/values/livestock.yaml --wait --timeout 15m
```

## 1.0.5-staging.18

<!-- source-commit: f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1 version: 1.0.5-staging.18 -->
Published 2026-12-28. Archive SHA-256 `7b2142dcedf8d80fa43424801ef7ef6616158702e414c4cf95ac92079e371852`.

- Change: Merge pull request #376 from Centre-for-Open-Societal-Systems/fix/green-checks-latest-run
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@f2c79c18d3d5](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1)
- Changes since 1.0.2-staging.15: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a08cc482e90df09f31405b128643319994ce36e5...f2c79c18d3d5c99f3bebc6aefcb788b9bf2a3de1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.5-staging.18@sha256:2b11452d24ff2df411ae841cfa16eff7dddb9bca808b19ae6c0ae1744e66acc9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.5-staging.18@sha256:7daff1798a3cb74ec24e152efea3c5a6250c4dfca3791209ebe3a3b0e6ab2bba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-staging.18@sha256:41ab7955642a485812dffadfdcf1c64ac2bf791233f688061939dd163485d8b6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.5-staging.18@sha256:41ab7955642a485812dffadfdcf1c64ac2bf791233f688061939dd163485d8b6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.5-staging.18@sha256:cc8c0fbd55bfd377489463cf89d5b3a33269d76efcae5bc04f2ce8dc6387f190` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.5-staging.18@sha256:4514354534220f6313c73ef0ee5bfbbc9bf85a7e9aaa0c22b4948ad60ba99744` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.5-staging.18@sha256:4af0b81a3fddc7b862fe4d357e7844207e1641d1883ccdcd5a24d9fb66d786c1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.5-staging.18@sha256:52b4e704523c951dac5b850473f1a065d052f8792a9bcadb1cf8db3b71a45089` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.5-staging.18.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-staging.15

<!-- source-commit: a08cc482e90df09f31405b128643319994ce36e5 version: 1.0.2-staging.15 -->
Published 2026-12-15. Archive SHA-256 `592ba4d7b6bf7a9704ae788fc6ffafb52fd894ab2b482705f28dd9fedec9bc0b`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a08cc482e90d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a08cc482e90df09f31405b128643319994ce36e5)
- Changes since 1.0.2-staging.14: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a08cc482e90df09f31405b128643319994ce36e5...a08cc482e90df09f31405b128643319994ce36e5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-staging.15@sha256:e8b3ef25dbaab7a31d2143f53889cb2aa7ebbe5d63f3e7f3f65f8eb04d2a1673` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-staging.15@sha256:342856bedb8956946e1e0a19fe1aea3c406a80f7b0a8eb597b817f1bc3ddd5cd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-staging.15@sha256:7e922823db7620dd2a13ba20dd6467cf7e5ad2efc3954dabe0e955506bfccf98` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-staging.15@sha256:7e922823db7620dd2a13ba20dd6467cf7e5ad2efc3954dabe0e955506bfccf98` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-staging.15@sha256:c32fec3d1c1d094c083f6cbecf64c0aee895643b347f8c24140d63e98a724e5f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.15@sha256:ae5fec435a4818c8d245d3174fe92322cbc5472d20b392da6305b598c271ba7f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.15@sha256:cba32687daa5c050306167bd2843577dbf498a1cb4a71fac5611d5d73339851c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-staging.15@sha256:16d06032262aa39ddd185234f305c82652e04ca9afe59daa0b03bc51cbcce695` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.2-staging.15.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-staging.14

<!-- source-commit: a08cc482e90df09f31405b128643319994ce36e5 version: 1.0.2-staging.14 -->
Published 2026-12-15. Archive SHA-256 `79eddeae205a65236cdec7d64a6eaa62151ec082b37061b9895fd10c8faa5fe9`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a08cc482e90d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a08cc482e90df09f31405b128643319994ce36e5)
- Changes since 1.0.2-staging.13: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/a08cc482e90df09f31405b128643319994ce36e5...a08cc482e90df09f31405b128643319994ce36e5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-staging.14@sha256:245d38b2bcc387782a8e935999513eaf235c58fa0a82f951a0e1cf096ed89b70` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-staging.14@sha256:436f12c05c36d214a9a5936c1bca476f764a951cd1e1624e1d653b135d2bc05b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-staging.14@sha256:1019ed4de21b9d5868e82945d083668fe80922fe912b51cf5e102586bd3617a0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-staging.14@sha256:1019ed4de21b9d5868e82945d083668fe80922fe912b51cf5e102586bd3617a0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-staging.14@sha256:544d1bc8fe2ea774feffeb8d29a015d57b00f84a15e0c2a00fc01549249c5ed1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.14@sha256:34fa18c956a88896d64e1f27a2c127dbdac53a1317308f427e58ee8024fa54fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.14@sha256:e685e8c57f60f741f9d23f05d6661f638f95f860021e815487c0553013e6e009` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-staging.14@sha256:bfef4f56a219f1d7e3e0dab9caa9642aca8a260c0d196ccda5199046ac09bc7b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.2-staging.14.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.2-staging.13

<!-- source-commit: a08cc482e90df09f31405b128643319994ce36e5 version: 1.0.2-staging.13 -->
Published 2026-12-15. Archive SHA-256 `c6ee8498b5f874f769a101d6b6cf6226af0ceea036b8f89cde5645731f690951`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@a08cc482e90d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/a08cc482e90df09f31405b128643319994ce36e5)
- Changes since 1.0.1-staging.11: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/fc9993705c5ef4dead20c87cb66636c02a83902b...a08cc482e90df09f31405b128643319994ce36e5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.2-staging.13@sha256:245d38b2bcc387782a8e935999513eaf235c58fa0a82f951a0e1cf096ed89b70` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.2-staging.13@sha256:436f12c05c36d214a9a5936c1bca476f764a951cd1e1624e1d653b135d2bc05b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-staging.13@sha256:1019ed4de21b9d5868e82945d083668fe80922fe912b51cf5e102586bd3617a0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.2-staging.13@sha256:1019ed4de21b9d5868e82945d083668fe80922fe912b51cf5e102586bd3617a0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.2-staging.13@sha256:544d1bc8fe2ea774feffeb8d29a015d57b00f84a15e0c2a00fc01549249c5ed1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.13@sha256:34fa18c956a88896d64e1f27a2c127dbdac53a1317308f427e58ee8024fa54fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.13@sha256:e685e8c57f60f741f9d23f05d6661f638f95f860021e815487c0553013e6e009` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.2-staging.13@sha256:bfef4f56a219f1d7e3e0dab9caa9642aca8a260c0d196ccda5199046ac09bc7b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.2-staging.13.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.1-staging.11

<!-- source-commit: fc9993705c5ef4dead20c87cb66636c02a83902b version: 1.0.1-staging.11 -->
Published 2026-12-15. Archive SHA-256 `28127a7e61f28eb26f122a21a5d3cffb9a012fed67f6008dbf158e9e3b8f41d3`.

- Change: chore: bump release version to 1.0.1
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@fc9993705c5e](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/fc9993705c5ef4dead20c87cb66636c02a83902b)
- Changes since 1.0.0-staging.10: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2ac4e2552e82cee52e2586643646b0be732cb951...fc9993705c5ef4dead20c87cb66636c02a83902b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.625:1.0.1-staging.11@sha256:cc4d15adc19468be57d8f7ea878d7ed01d8290ed3a9929bce002df88ce129274` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.625:1.0.1-staging.11@sha256:03e150cdefdb14c28f43bcc80be96e356e9b1e39027f8ea9b271b6896f6b5d22` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-staging.11@sha256:e0e587fb366371fda7469cef24f82065237a2d618cf4697a31050bebf236ea3c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.625:1.0.1-staging.11@sha256:e0e587fb366371fda7469cef24f82065237a2d618cf4697a31050bebf236ea3c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.625:1.0.1-staging.11@sha256:1d7d2b28fc9dff1096852109a81a33f3f1c27807ced03f60cea3ffcb3ed1857b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.625:1.0.1-staging.11@sha256:d0b16005de64571cc7b7df259e7c799f0b735af60065d63263c2ccce33378006` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.625:1.0.1-staging.11@sha256:538ae85d95f22d9476faa3f3fbe2f4cf842213ecc37e17546d0bf85a399044f9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.1-staging.11@sha256:24b0085b52c2759da6de7ef3c75e726e08aa29f7c19235da9de17669b3e31bc7` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.1-staging.11.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.10

<!-- source-commit: 2ac4e2552e82cee52e2586643646b0be732cb951 version: 1.0.0-staging.10 -->
Published 2026-12-10. Archive SHA-256 `31a04e8ca7d7d303208a2fb34c007a24e46c9fd2796063848ced17236de369e1`.

- Change: Give the Celery worker the API's intake service and a service token, so ODK intakes are checked and submitted (#306)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2ac4e2552e82](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2ac4e2552e82cee52e2586643646b0be732cb951)
- Changes since 1.0.0-staging.9: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2ac4e2552e82cee52e2586643646b0be732cb951...2ac4e2552e82cee52e2586643646b0be732cb951

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.10@sha256:214b99bf618862f729f752af15b725321a8c7ed290117cdba54f2dc6ded04681` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.10@sha256:72f2637110b131f699cfcef5678bd5d025f70cc3269d4e97362aff471ad47d08` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.10@sha256:92a9bd5ad1d0108c656355e13f19ebdeeef4af55d9d54014f23a9e48010b240a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.10@sha256:92a9bd5ad1d0108c656355e13f19ebdeeef4af55d9d54014f23a9e48010b240a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.10@sha256:955681ad3dc867eebbda2da71631844f1c9f01bb450ef6045ce0e98073e5d802` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.10@sha256:6795870050d6a6baeaf3ff732ce3e991fb5a1764c0590da274817bf15d1db772` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.10@sha256:d92ddfd6a9d481816700564105cc143b623a9cdd1e38382f42872bb92f6f4f62` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.10@sha256:8aac235602127756d4c736fbad37f2baf0cb2a76e25bc891c003ca5f8a370791` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.10.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.9

<!-- source-commit: 2ac4e2552e82cee52e2586643646b0be732cb951 version: 1.0.0-staging.9 -->
Published 2026-12-10. Archive SHA-256 `ccb4b1c32f28a6d507a3dc700bf0dc89ec652dcc696fcaaa9ed8043922856f7c`.

- Change: Give the Celery worker the API's intake service and a service token, so ODK intakes are checked and submitted (#306)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2ac4e2552e82](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2ac4e2552e82cee52e2586643646b0be732cb951)
- Changes since 1.0.0-staging.8: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b4dbf73f1b13c0effbf5037f60bbe2311f6ae845...2ac4e2552e82cee52e2586643646b0be732cb951

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.9@sha256:214b99bf618862f729f752af15b725321a8c7ed290117cdba54f2dc6ded04681` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.9@sha256:72f2637110b131f699cfcef5678bd5d025f70cc3269d4e97362aff471ad47d08` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.9@sha256:92a9bd5ad1d0108c656355e13f19ebdeeef4af55d9d54014f23a9e48010b240a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.9@sha256:92a9bd5ad1d0108c656355e13f19ebdeeef4af55d9d54014f23a9e48010b240a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.9@sha256:955681ad3dc867eebbda2da71631844f1c9f01bb450ef6045ce0e98073e5d802` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.9@sha256:6795870050d6a6baeaf3ff732ce3e991fb5a1764c0590da274817bf15d1db772` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.9@sha256:d92ddfd6a9d481816700564105cc143b623a9cdd1e38382f42872bb92f6f4f62` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.9@sha256:8aac235602127756d4c736fbad37f2baf0cb2a76e25bc891c003ca5f8a370791` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.9.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.8

<!-- source-commit: b4dbf73f1b13c0effbf5037f60bbe2311f6ae845 version: 1.0.0-staging.8 -->
Published 2026-12-10. Archive SHA-256 `ddfdfbdd8b724e01444480719e22ad432069110b61d504f4e96da3305dac8b2d`.

- Change: Read the Farmer record from the farmer_reference block of the Farmer Registry's answer (#304)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b4dbf73f1b13](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b4dbf73f1b13c0effbf5037f60bbe2311f6ae845)
- Changes since 1.0.0-staging.7: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3...b4dbf73f1b13c0effbf5037f60bbe2311f6ae845

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.8@sha256:5d7db4fd14ee37ed95e4f5c384e97a243afdd6cde32cdcbe3e045cbfd15d58ac` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.8@sha256:b50bf6e26210805fbb881d2cd93cd944975c50a43f0910c0c4c957fdcdf5b98c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.8@sha256:2ad892053131257476a30898255e61f7b1648476bf1132bf1c9e4b7398976491` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.8@sha256:2ad892053131257476a30898255e61f7b1648476bf1132bf1c9e4b7398976491` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.8@sha256:283b0edce5a34ce48495fb7c2c058c6d6c59f917939a2d5754251ce13e9aafc6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.8@sha256:80ffd488845085765ea768129f7e9b22b462e0a2ebd51c397bf682c32e115127` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.8@sha256:e2c881c3fb433cb1a93c6dd9c798264bdbc1ddae37112ec0b7d72b547e61fe51` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.8@sha256:a944eab15c77edd3affb3694831c8a7a47de2eea04331c45a5b4589d3ad25418` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.8.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.7

<!-- source-commit: 5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3 version: 1.0.0-staging.7 -->
Published 2026-12-09. Archive SHA-256 `3815938ae516d82ee50ca7d8d25cf41dddcee014deef34d9a003b7b2ac403d69`.

- Change: Name the header fields of the Farmer Registry's answer that differ (#302)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@5f3c608df7b0](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3)
- Changes since 1.0.0-staging.5: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/754d0a7f17c48243b08f0ac192a4a1fd71f7f82c...5f3c608df7b0293cda1a68a6ce1fcdae94e3b2f3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.7@sha256:b4447d087561d0095ff2193a27180749d7c4ade271031e05e44242d075c2152e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.7@sha256:e8e502f8a4fb1bbfcea81192133c0ea09c989543cc112f9960d4a60a20462df5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.7@sha256:663573ec95cc53ec0cc12d08f5cbbb497e26d5c5f10a7fd3d5cd32549854ea06` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.7@sha256:663573ec95cc53ec0cc12d08f5cbbb497e26d5c5f10a7fd3d5cd32549854ea06` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.7@sha256:50a986df8d1bb3e30e1a7f04c56d836e0a5068218aee17ebcc3c522689249c49` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.7@sha256:47aa9c5c79ae181a2b9a16a5eb5eec4c6eba543023ebbb0db9f16f22c38526ee` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.7@sha256:fb73fde8c417699cbae8b1f19dc119e3e1a36e88a83981ec02d1b98784efbb88` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.7@sha256:50fe18ae775fb12afeb181a1bf402c0517152633edb1cef652541dc92ec129f0` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.7.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.5

<!-- source-commit: 754d0a7f17c48243b08f0ac192a4a1fd71f7f82c version: 1.0.0-staging.5 -->
Published 2026-12-09. Archive SHA-256 `a969988f72028c9fd7743bfd3e5f40c0d8c159cbde274f0eff88765a50d627fe`.

- Change: Name the check of the Farmer Registry's answer that failed (#300)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@754d0a7f17c4](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/754d0a7f17c48243b08f0ac192a4a1fd71f7f82c)
- Changes since 1.0.0-staging.4: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/4f5d0672f969791725c95c66d1a255bb671f7015...754d0a7f17c48243b08f0ac192a4a1fd71f7f82c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.5@sha256:350aa12e8fa724564bc5d602cf8be9961a7ebf84be0295cff7b90ebcdc297610` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.5@sha256:c2dcd0e4ac0abeca6d363dc636a2a08fb8fe968ea87589a830ab57ea6722c641` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.5@sha256:1a4ebb3e3e929f61936136eaf1d039b102c5d9499c40e290bbd120562d4058ea` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.5@sha256:1a4ebb3e3e929f61936136eaf1d039b102c5d9499c40e290bbd120562d4058ea` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.5@sha256:60bd44392656170725f932d94cdd319e8b8e2becd7c413ae5b1a43ecc7decdef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.5@sha256:8a7a7bf2191b983ccc6012512f6b6f113c4850df45979ea3585a58c6c954195d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.5@sha256:36ed644ea8b64beae1f081429ea067eb421d1b3a239f5b22294ee436414c82f7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.5@sha256:71bb1878d110c21ea8594cd1a311b2ac912fafbdf5cb6398fae1f220e495b680` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.5.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.4

<!-- source-commit: 4f5d0672f969791725c95c66d1a255bb671f7015 version: 1.0.0-staging.4 -->
Published 2026-12-09. Archive SHA-256 `316fbd8eb6a1c679b47bcbba07d189f6431aec1c1f957fbbf26b5609968cfa06`.

- Change: Keep the Farmer Registry field mapping in the code, not in a contract file (#298)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@4f5d0672f969](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/4f5d0672f969791725c95c66d1a255bb671f7015)
- Changes since 1.0.0-staging.3: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c972c8171385c750657f01f15924f4330eca0c15...4f5d0672f969791725c95c66d1a255bb671f7015

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.4@sha256:96c2f08beb2d4091a3979bcd2dddd5bbd86c4baec7a2a90e30768aac6c311d28` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.4@sha256:cb890b3f86e11875b163110b80deb9a008484200cac8578720aaf20f2a49d72c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.4@sha256:9b6febbb13b40b5e41df5e16adad63d000f3face5aee57383db2a6d64bb73e43` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.4@sha256:9b6febbb13b40b5e41df5e16adad63d000f3face5aee57383db2a6d64bb73e43` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.4@sha256:64fd1fb129ed65872492cbebb6ff24858a2cf2ad609638faca938629a8570488` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.4@sha256:7f5c899aa28808241b192ba11bfc718563a629295b3b38c5bfff9d036a09b13c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.4@sha256:328c1a8ca299e25b3a605ada5621ee29a6280e0aa5a542f53ebf9e5bd77b52a1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.4@sha256:375a84ba2291b7988d6cf2a443958028c778acf3fbc39ce80e6652deacba012d` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.4.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.3

<!-- source-commit: c972c8171385c750657f01f15924f4330eca0c15 version: 1.0.0-staging.3 -->
Published 2026-12-09. Archive SHA-256 `e83a976efe9ad5c58649699f1a2527e77a7dafa8a65bb743492d13ec68899b40`.

- Change: Install the seed image libraries past the base image's PEP 668 marker (#292)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c972c8171385](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c972c8171385c750657f01f15924f4330eca0c15)
- Changes since 1.0.0-staging.2: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/c972c8171385c750657f01f15924f4330eca0c15...c972c8171385c750657f01f15924f4330eca0c15

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.3@sha256:645ab87d1bb88019c67ff259a8e262a2943ce8d56876e92f75fe936c7847f5ef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.3@sha256:069ba9f8d2dbffa57f09edec06950726084a617fae26d93cbac5a6b6ef241b13` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.3@sha256:fd70be57bd5860fec11b4a9e5d8ac522015d6cf9fdfdd6860e9e9af6221dea80` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.3@sha256:fd70be57bd5860fec11b4a9e5d8ac522015d6cf9fdfdd6860e9e9af6221dea80` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.3@sha256:b79ac468334ee8eb3c852753a6b40b63ac7737620fd0f8c9dbd51731828e655f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.3@sha256:4f1887bef2a4eb2ff1bc6fdf579c9eb06719a771f6dddee6e4f81f0d19a27ccf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.3@sha256:3ac70fadd80f3b1e0e67f55c70cb46ee6f250ba55e70904586984e362142df79` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.3@sha256:a7e98b9fa50ecf1a8ace6799d44afaf9cb4b7fe0f944da03589edd9794310297` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.3.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-staging.2

<!-- source-commit: c972c8171385c750657f01f15924f4330eca0c15 version: 1.0.0-staging.2 -->
Published 2026-12-09. Archive SHA-256 `91d0ca5c3bb09551a988952563618dbabd97586eee7f5005a8f0a9e28872e612`.

- Change: Install the seed image libraries past the base image's PEP 668 marker (#292)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@c972c8171385](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/c972c8171385c750657f01f15924f4330eca0c15)
- Changes since 1.0.0-rc.484: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/6c3a0bddbb99701ef143cf3e57fb3630e7b7146c...c972c8171385c750657f01f15924f4330eca0c15

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-staging.2@sha256:645ab87d1bb88019c67ff259a8e262a2943ce8d56876e92f75fe936c7847f5ef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-staging.2@sha256:069ba9f8d2dbffa57f09edec06950726084a617fae26d93cbac5a6b6ef241b13` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.2@sha256:fd70be57bd5860fec11b4a9e5d8ac522015d6cf9fdfdd6860e9e9af6221dea80` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-staging.2@sha256:fd70be57bd5860fec11b4a9e5d8ac522015d6cf9fdfdd6860e9e9af6221dea80` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-staging.2@sha256:b79ac468334ee8eb3c852753a6b40b63ac7737620fd0f8c9dbd51731828e655f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.2@sha256:4f1887bef2a4eb2ff1bc6fdf579c9eb06719a771f6dddee6e4f81f0d19a27ccf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.2@sha256:3ac70fadd80f3b1e0e67f55c70cb46ee6f250ba55e70904586984e362142df79` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/dashboard-api:1.0.0-staging.2@sha256:a7e98b9fa50ecf1a8ace6799d44afaf9cb4b7fe0f944da03589edd9794310297` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-staging.2.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.484

<!-- source-commit: 6c3a0bddbb99701ef143cf3e57fb3630e7b7146c version: 1.0.0-rc.484 -->
Published 2026-11-17. Archive SHA-256 `b27aa4f8d5f412f43bc7bf5e5c5dd0198f8ab8ddca8f5bdd56e2f5cb780c2f37`.

- Change: Postman: check generated answers against Master Data choice lists (#255)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@6c3a0bddbb99](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/6c3a0bddbb99701ef143cf3e57fb3630e7b7146c)
- Changes since 1.0.0-rc.479: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/10298fdc8b3dc52e9921a776ce714809fafc9569...6c3a0bddbb99701ef143cf3e57fb3630e7b7146c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-rc.484@sha256:c1405f19a2b7710acaa4047808e2e7cbc1d1cf645d525500e85f02301ba39a1f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-rc.484@sha256:d726fcfb6650a0cd59a8dc06bda124d2ee17fa978932b7393a8f52987fbf5498` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-rc.484@sha256:454432caa470b5d2549166185e09bfc4e0fc0b525c752b71cb7d2cb06d4957e0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-rc.484@sha256:454432caa470b5d2549166185e09bfc4e0fc0b525c752b71cb7d2cb06d4957e0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-rc.484@sha256:e9800199ced8a3b52e8a987683551d7cc0db32ac9fe06cd9a769ecba53a0e576` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-rc.484@sha256:a15d4ad75bd19a955efaf714e1a33b0900248fafe744528499d086b6581e1c17` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-rc.484@sha256:637e408e45bf3e0118ee3d29f3560dfd166d53604621bc78cbf11533b8a1f857` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.484@sha256:37513c9cf9e96115b7f9d2f30a98a271b10b566bfdef3f9eae478a1dc281e22b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.484.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.479

<!-- source-commit: 10298fdc8b3dc52e9921a776ce714809fafc9569 version: 1.0.0-rc.479 -->
Published 2026-11-16. Archive SHA-256 `f5e9815d4e869e6561002d0b84a58f3f64b3d6951c2484bcb1b855fa8b492d94`.

- Change: Staging Livestock connector: pull with the refreshed livestock-registry-ecr-pull-secret (#248)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@10298fdc8b3d](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/10298fdc8b3dc52e9921a776ce714809fafc9569)
- Changes since 1.0.0-rc.472: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/61a63c3ab4866ec51154bc6b22f44f7ab6621454...10298fdc8b3dc52e9921a776ce714809fafc9569

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-api-1.2.2-rc.614:1.0.0-rc.479@sha256:42399a508fe931c61938549b42aac7262e7b63df7b9b6d090c74b6a5440c3db8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/partner-api-1.2.2-rc.614:1.0.0-rc.479@sha256:3057d1a0b1d7ccd1c9ce1ef1c55ad201deb88ee0e3806e49727d098a98b0df20` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-rc.479@sha256:96f788b14db333456a6fd3f3676f0afe59a7434adf30aa345e663815ce370124` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/celery-1.2.2-rc.614:1.0.0-rc.479@sha256:96f788b14db333456a6fd3f3676f0afe59a7434adf30aa345e663815ce370124` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/db-seed-1.2.2-rc.614:1.0.0-rc.479@sha256:a773286fd3d27273508c9bb3bcd5207f3ba64f10c5dcdecd2969c00568360142` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/staff-ui-1.2.2-rc.614:1.0.0-rc.479@sha256:43ca3c898cbbd26fcb01a804b11d06eed9a3f8cf755093159b62514367348564` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/livestock-registry/sanity-tests-1.2.2-rc.614:1.0.0-rc.479@sha256:b975459d003a69fdf7c398d7c7957f50af263a32187e4dc7cc9b38aefd30e77b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.479@sha256:162cc5eb8d4d871227f8c4b25d0f589ba7312ac6d2a3b2a869ae77b162473964` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.479.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.472

<!-- source-commit: 61a63c3ab4866ec51154bc6b22f44f7ab6621454 version: 1.0.0-rc.472 -->
Published 2026-11-12. Archive SHA-256 `e48041703e50862bde48168777bf892c268bb9f89006b8e55825073a392740d7`.

- Change: Chart: the release keeps its own ECR pull secret, refreshed by a CronJob (#245)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@61a63c3ab486](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/61a63c3ab4866ec51154bc6b22f44f7ab6621454)
- Changes since 1.0.0-rc.470: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/0b74fcd3436fe3949c2b65ed174eb31b9b972233...61a63c3ab4866ec51154bc6b22f44f7ab6621454

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.472@sha256:c7eaf74d5bc203075b965e4483c833b267feacefbc9cc5c73bc70e409c1479bb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.472@sha256:1aeb1e609f28b386a046a990a17e1cef5239f94a87d61cd54f1a9e23a6f7f7db` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.472@sha256:9541bb93154edad10c057674ccce942fadf6600f47558cb10ee08c771ab72f8c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.472@sha256:9541bb93154edad10c057674ccce942fadf6600f47558cb10ee08c771ab72f8c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.472@sha256:ee7d6d9dba4535aae59d245476b3d99fd05285d31c575cc44c615388d0447738` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.472@sha256:1efb8e77e47b8f58546531fb3b2f8413f222c3b4cc97fd430634d1245a9785d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.472@sha256:abd7307c7e3babd8c5055e4084567bc5b04bb046b26068158d60dd196fa42e30` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.472@sha256:be4a72eacbd3d02218dd496bc3081ce852058aa24b27906db1c6642f5999ce50` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.472.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.470

<!-- source-commit: 0b74fcd3436fe3949c2b65ed174eb31b9b972233 version: 1.0.0-rc.470 -->
Published 2026-11-12. Archive SHA-256 `cb7e3fbea406d34707d3f83f5f1e5024d234ed88c6c6a557813b48380c0e3804`.

- Change: Staging Livestock: connector on the staging Gateway; pipeline delivers the dashboard UI (#243)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@0b74fcd3436f](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/0b74fcd3436fe3949c2b65ed174eb31b9b972233)
- Changes since 1.0.0-rc.467: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/602aed8dd912068fb3ebf08288a948abcfaaaf8b...0b74fcd3436fe3949c2b65ed174eb31b9b972233

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.470@sha256:8f294796442415896af56248a944f6add98a67f1f4b5aa9c2607090a9be0b187` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.470@sha256:9963d6383f6d95ae4179cfea54c833e508744b0294382db40127b934828bac83` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.470@sha256:ebad9b91247aab303790a884873039582af5beb9c67d3bccf7365aafea079234` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.470@sha256:ebad9b91247aab303790a884873039582af5beb9c67d3bccf7365aafea079234` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.470@sha256:662c753c81ce2761287b730824a589842887719e3f269403a37749ab917f6153` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.470@sha256:132cb1c44abd71da1de5e5474df805ef291b3753f7ec9ff148322f0e91b3303e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.470@sha256:0776894c02167975c5e5a77939629c1bc4d2af73e013413a6272a9d85a09d44e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.470@sha256:892df8bd31ebdd41858843304055c8823fc92918fe28af85daa545b3715c9bb2` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.470.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.467

<!-- source-commit: 602aed8dd912068fb3ebf08288a948abcfaaaf8b version: 1.0.0-rc.467 -->
Published 2026-11-12. Archive SHA-256 `813e7da2b5b7d3a140c02d2b092e8b8e5d9e2cd219a3ea3a46ccb516c817796c`.

- Change: Staging connector: name the build by the promoted chart's commit (#239)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@602aed8dd912](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/602aed8dd912068fb3ebf08288a948abcfaaaf8b)
- Changes since 1.0.0-rc.464: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b053d120c8e02c59a7db0b57ca66d52d67d3e6bc...602aed8dd912068fb3ebf08288a948abcfaaaf8b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.467@sha256:8f7f1473505939b043361c650de9b17d623302ec580adae77a8da3a48b3f8ce6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.467@sha256:5cc06dd5fbe39ba08b3c7cc181e4eece8acd0306b7c77f890ba01bcf24a219b6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.467@sha256:29df3c5cdfb19e6347a50e544cf91dbf77bbb2efcb8f17ea408fad0e0cfb074c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.467@sha256:29df3c5cdfb19e6347a50e544cf91dbf77bbb2efcb8f17ea408fad0e0cfb074c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.467@sha256:fd815b41bc68d4feba34a05916f4f0ddc7ba976e9e69b916c592bfeb4f25002d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.467@sha256:caa79694f169db384620324f31cbb04a1370de3deb5047e09e043d266e1b1663` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.467@sha256:528c2fdf369bb32c5fa98b973d2180470a63314065f64e69d80674cfddd9c326` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.467@sha256:db71e0579ce05954f6582b575eb191acbeab8ce036337ee230dbddca4ddd40dc` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.467.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.464

<!-- source-commit: b053d120c8e02c59a7db0b57ca66d52d67d3e6bc version: 1.0.0-rc.464 -->
Published 2026-11-12. Archive SHA-256 `9eb3d18b645a7fa755dd10dda75bfa10800692e4d9d74961d23b25fed8f18a06`.

- Change: Staging connector moves to the qa.oanstaging.com scope (#234)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b053d120c8e0](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b053d120c8e02c59a7db0b57ca66d52d67d3e6bc)
- Changes since 1.0.0-rc.461: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/2eeb5e826da13a61179c6bcdd5499bc54cf1e275...b053d120c8e02c59a7db0b57ca66d52d67d3e6bc

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.464@sha256:db862c5249f77ba0a8ebbd7acb81036fc797b62520cbc9a50dd86b41ded5e9a5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.464@sha256:491c55b1f9bfc35e840734f20a2a18b715d86b852a5d29d215d6a7f9f26edb4d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.464@sha256:fa8eb00299d7279a554ce418e01e3dfcde47e844df0d1dcdec8d0c36d0483b43` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.464@sha256:fa8eb00299d7279a554ce418e01e3dfcde47e844df0d1dcdec8d0c36d0483b43` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.464@sha256:29fdf78e002ccf469aaa232bffb30821d1edb4965aa4c8b84162c35fd32b9f72` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.464@sha256:234cb128c8c06f7e3b72e66121b3bf314bbe973cdd14e860168cdac319f720e3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.464@sha256:90cc503964e2c8f087ef7f3f651750a274832557478874e518c6ae46ef6d1574` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.464@sha256:815a6b14439e57e74c552470390dd793fe1050a565d15e8e37871bca8865f369` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.464.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.461

<!-- source-commit: 2eeb5e826da13a61179c6bcdd5499bc54cf1e275 version: 1.0.0-rc.461 -->
Published 2026-11-11. Archive SHA-256 `7040a1fba0170fc9ddaa33b2baa5252de1a6a80fb2482b9cb5cf6a14188f8fd7`.

- Change: CI: on-demand agents: ECR layer cache, retry on agent loss, real Postgres readiness (#229)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@2eeb5e826da1](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/2eeb5e826da13a61179c6bcdd5499bc54cf1e275)
- Changes since 1.0.0-rc.455: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/1c74138c15aaa4ba425cbb1a731295736797cd20...2eeb5e826da13a61179c6bcdd5499bc54cf1e275

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.461@sha256:c42d5144faf5690ae7ee3b580a1a71e0bb496fad18ff3972bc4d064a84f3a820` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.461@sha256:d6755f06a57699a773f2043d77c1b79eec2350c9d4acf5ccf93d4f1f0c74717e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.461@sha256:f81455935ac1c5ec6c9d538ef9d5dc58aee21794f0d7fd66d7fca49938fc3cf8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.461@sha256:f81455935ac1c5ec6c9d538ef9d5dc58aee21794f0d7fd66d7fca49938fc3cf8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.461@sha256:ba79b19ce8e4121e7444a68e39ebd679312c77162a3b563472b35572ff0708b4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.461@sha256:e748260b9eb06a14fccfdc603adae4da0e68f443c0b3fece1b0d52c884818fe0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.461@sha256:320daba33532080bb86ee7d103729bad9b4d289d4b8ff86d5f56e90e72b02358` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.461@sha256:50ea6bed9690fbc11ab8886b293e692d8123568e5638c34d678cd74b2b18620c` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.461.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.455

<!-- source-commit: 1c74138c15aaa4ba425cbb1a731295736797cd20 version: 1.0.0-rc.455 -->
Published 2026-11-10. Archive SHA-256 `cdf168866a4fe9098c2470e0b1b8d19767574ede35de1b6f25c912fdba50b9b9`.

- Change: Staging connector: expect the staging Keycloak issuer (#224)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@1c74138c15aa](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/1c74138c15aaa4ba425cbb1a731295736797cd20)
- Changes since 1.0.0-rc.451: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/b6656cdfba74e284013b774d652daf626ad617f3...1c74138c15aaa4ba425cbb1a731295736797cd20

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.455@sha256:244de208699f7d1583310e24159281b9f61e68b349bbc11359b28ea7f410d5d6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.455@sha256:90724a2134898fd9b6aab30434a71dc2065ea454a289df176155fd13ce4b08c0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.455@sha256:bd65af5e3d3b4b732a7f634e27efa608343ce1af1cf04eb21851cfbebb428fd3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.455@sha256:bd65af5e3d3b4b732a7f634e27efa608343ce1af1cf04eb21851cfbebb428fd3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.455@sha256:6777b92d8a6750a8385cb04b57c0e4786bd506261b7e70e03241019377824194` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.455@sha256:0ff40275d527a8bd3c3c9f1dd02655e0de9c2d7b8e91cdc9a8487837cfb600fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.455@sha256:b64a9e31dbd07cba822f4b4d5abe70a181b578a846f91a6047e9bd9e4716e5dc` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.455@sha256:cd9510b560d92644563edc2bb690acbbb1b904dcc91e62dd881c1fc3c806101b` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.455.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.451

<!-- source-commit: b6656cdfba74e284013b774d652daf626ad617f3 version: 1.0.0-rc.451 -->
Published 2026-11-10. Archive SHA-256 `82bf650eef37248ce5f0985506977613aa51b462c11fd370b14c4c48bbfa8e6b`.

- Change: New Dev: point the ODK connectors at odk-central.development.oanstaging.com (#213)
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@b6656cdfba74](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/b6656cdfba74e284013b774d652daf626ad617f3)
- Changes since 1.0.0-rc.432: https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/compare/cc5b130f5aeab6e98d56e80cab9217ee68088f07...b6656cdfba74e284013b774d652daf626ad617f3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.451@sha256:e6726465d2941204f1a696944043fca0843d1ec3d3fcb97222f369adae0ee630` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.451@sha256:26c5fd89e500752631b758f303e7d2e8459d0fea682cbc93fd4704af72016fea` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.451@sha256:128c360c0fe59607a8a30315e57102ec313d06badc9fe540fcfdca9d52ad7dbc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.451@sha256:128c360c0fe59607a8a30315e57102ec313d06badc9fe540fcfdca9d52ad7dbc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.451@sha256:fd8837e565ebc8293dea3000847177016e3aef2d8e49df5f3830b452735de307` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.451@sha256:0e3313ef4acd39f150b3cfdef1d02e09dbb57d8b28a8882b3c910d337108c6ba` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.451@sha256:77564efdad743018f2683f08c935d92efae0cb7f5e889974e634df769706282a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.451@sha256:d0e0566f045079106cacebb8464d03e717974923c361daac1fea9fd1db1ab5f9` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.451.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

## 1.0.0-rc.432

<!-- source-commit: cc5b130f5aeab6e98d56e80cab9217ee68088f07 version: 1.0.0-rc.432 -->
Published 2026-11-05. Archive SHA-256 `48e069106a4a2bb0477d99a57d151acbb129ffcfaafdb128109b6d8553e5502d`.

- Change: Merge pull request #199 from asmitonweb/promote-staging-without-rebuilding
- Source: [Centre-for-Open-Societal-Systems/livestock-registry@cc5b130f5aea](https://github.com/Centre-for-Open-Societal-Systems/livestock-registry/commit/cc5b130f5aeab6e98d56e80cab9217ee68088f07)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-api:1.0.0-rc.432@sha256:5c6c14ea7011cca09cace8f34d441dc5c1e1592a9fa8a1f3e6d504a71d58f123` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/partner-api:1.0.0-rc.432@sha256:7678c266d04b4a5d8f368af6a22067fe9281be11d8faae027066886b7151e555` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.432@sha256:a3378894d49cb3267ef0364a25452428c6779f5a0793e0b55a87ff3907be3fba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/celery:1.0.0-rc.432@sha256:a3378894d49cb3267ef0364a25452428c6779f5a0793e0b55a87ff3907be3fba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/db-seed:1.0.0-rc.432@sha256:8e2b12e2fcacb8de4b830fe8979630798218f8759daf92ad0e0382ec3460622d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/staff-ui:1.0.0-rc.432@sha256:9e1a17531f33ae7b23312770c542e2073688324867860a61a0f72512efd24e8b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/sanity-tests:1.0.0-rc.432@sha256:c23f11a12c2e8b7d12edd2581cbfb927acd5174a99b80ee5e770cae88085a336` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/livestock-registry/dashboard-api:1.0.0-rc.432@sha256:0e6a34e3413b317261a74f5dc878fec4573b173f435890ab957d170fc2a6120e@sha256:f105a023e2cf38149ae194eefae91d9d9a9d8ab8c6839a5b8d8c3a2d40958ce9` |

Return to this version:

```sh
helm upgrade livestock-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-livestock-registry-1.0.0-rc.432.tgz -n live --reset-values -f environments/staging/values/livestock.yaml --wait --timeout 15m
```

