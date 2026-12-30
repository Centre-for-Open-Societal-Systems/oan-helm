# openg2p-farmer-registry: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.18-staging.40

<!-- source-commit: bac293306edd0c71fdcfb169f20f93951481feab version: 1.0.18-staging.40 -->
Published 2026-12-30. Archive SHA-256 `c1a6e798d1af54977bdd1c59c1c7d543c6125ded02485a6bbce65933021f0893`.

- Change: Keep every key of a date typed after the date message (#612)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bac293306edd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bac293306edd0c71fdcfb169f20f93951481feab)
- Changes since 1.0.18-staging.39: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4430a57c786e17649645e9e4d2b5321ef0a56bb1...bac293306edd0c71fdcfb169f20f93951481feab

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-staging.40@sha256:c0a4226f986c1e49ff6acb94493eb2d653cac43896ef9ed388f6259742799b22` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-staging.40@sha256:8db5b2b6193432d3c8804557cc47bdef1e939e86c54e2b645fd245cdbee12b0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-staging.40@sha256:e88be10a36009c140d991e1e14d4a1b94b5f002e438355649fc0ba8e0971aaba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-staging.40@sha256:8dfd1f3174576dad874654390712e0e49463452e5c6db47ba7271b549241363c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-staging.40@sha256:8dfd1f3174576dad874654390712e0e49463452e5c6db47ba7271b549241363c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-staging.40@sha256:c3b24e76ae448fcf2fbeb34562b11ba45b236e92127d16c1666f41ed96e6e110` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-staging.40@sha256:a078a85b1cf53c7c01029ccbcb648652f0aadc81338dcdfe699a159be7422a3c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.18-staging.40.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-staging.39

<!-- source-commit: 4430a57c786e17649645e9e4d2b5321ef0a56bb1 version: 1.0.18-staging.39 -->
Published 2026-12-30. Archive SHA-256 `0ebc03719ecd2903842511ca703ad6db72b3e43c0881deed51b18a2cbd5935d0`.

- Change: chore: bump release version to 1.0.18
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4430a57c786e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4430a57c786e17649645e9e4d2b5321ef0a56bb1)
- Changes since 1.0.17-staging.38: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f750bd953d893d68e3fae6c410eca8876574beef...4430a57c786e17649645e9e4d2b5321ef0a56bb1

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-staging.39@sha256:4df3e8acfa5c5488aa5e215d4274f0676e9c24fe157fc4d175113100742df36f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-staging.39@sha256:b0b0846db93d4788aafa431b34a746a7ba03ea930ac98c6fcca81393407bdeee` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-staging.39@sha256:034f9af8b1fc462aad1ef70caac011131404081b4196834ccda7ecb20fccb657` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-staging.39@sha256:e1fb73ec4a4e9a6402119ed15da87df60ff863cfa9fec0eedeb52d791fb9c38d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-staging.39@sha256:e1fb73ec4a4e9a6402119ed15da87df60ff863cfa9fec0eedeb52d791fb9c38d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-staging.39@sha256:b9917a339996b2d1ee34577c3388cd3330dae1704162070fa13405dd7a16f47d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-staging.39@sha256:c263c4a882295b38cd64bfeed1e041087f1a91dd2a083295a5e37b75557cbaa0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.18-staging.39.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-staging.38

<!-- source-commit: f750bd953d893d68e3fae6c410eca8876574beef version: 1.0.17-staging.38 -->
Published 2026-12-30. Archive SHA-256 `237b189ca8c74fb41c3e9d16baf02165a7509667175752f6f4a37b8818858673`.

- Change: chore: bump release version to 1.0.17
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f750bd953d89](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f750bd953d893d68e3fae6c410eca8876574beef)
- Changes since 1.0.17-staging.37: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f750bd953d893d68e3fae6c410eca8876574beef...f750bd953d893d68e3fae6c410eca8876574beef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-staging.38@sha256:b0b30d456876f7de7642608bf3eaa2432aa2c035622b9c8ec19e5dcb4c415ac9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-staging.38@sha256:8980aac801c409a4e64caaadabe86e9a86d06e098665e2bb2b24c225dba5c271` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-staging.38@sha256:c59837c77af746ee4ee84d1bbf664ca1b0cc1596c16779db0f7e1404812ceb9b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-staging.38@sha256:1ecd7193d59cc008ff4903db5ce7377cb1f41f53d6240ef3638d7b5f9ed5f1d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-staging.38@sha256:1ecd7193d59cc008ff4903db5ce7377cb1f41f53d6240ef3638d7b5f9ed5f1d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-staging.38@sha256:9a16e6de3d65b5b934810ba9ea401f71b97b86dc9ab1bfca40d3c82a0311058e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-staging.38@sha256:a16f1d93793704b9a7c74bca2d9f9fc281257b16ff876a7bc4a486f2b27f0183` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.17-staging.38.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-staging.37

<!-- source-commit: f750bd953d893d68e3fae6c410eca8876574beef version: 1.0.17-staging.37 -->
Published 2026-12-30. Archive SHA-256 `472fb9771577c0ec90cd4356c5c034ba139ec1476186c1aa6d1ac0ed7fc429a2`.

- Change: chore: bump release version to 1.0.17
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f750bd953d89](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f750bd953d893d68e3fae6c410eca8876574beef)
- Changes since 1.0.16-staging.36: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bf5bcf4f35866b579036b42b29909c04c45e2251...f750bd953d893d68e3fae6c410eca8876574beef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-staging.37@sha256:b0b30d456876f7de7642608bf3eaa2432aa2c035622b9c8ec19e5dcb4c415ac9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-staging.37@sha256:8980aac801c409a4e64caaadabe86e9a86d06e098665e2bb2b24c225dba5c271` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-staging.37@sha256:c59837c77af746ee4ee84d1bbf664ca1b0cc1596c16779db0f7e1404812ceb9b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-staging.37@sha256:1ecd7193d59cc008ff4903db5ce7377cb1f41f53d6240ef3638d7b5f9ed5f1d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-staging.37@sha256:1ecd7193d59cc008ff4903db5ce7377cb1f41f53d6240ef3638d7b5f9ed5f1d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-staging.37@sha256:9a16e6de3d65b5b934810ba9ea401f71b97b86dc9ab1bfca40d3c82a0311058e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-staging.37@sha256:a16f1d93793704b9a7c74bca2d9f9fc281257b16ff876a7bc4a486f2b27f0183` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.17-staging.37.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-staging.36

<!-- source-commit: bf5bcf4f35866b579036b42b29909c04c45e2251 version: 1.0.16-staging.36 -->
Published 2026-12-28. Archive SHA-256 `14bcddf3173342980887d16ad5c173e8e4de0b2bd663dc5c6a6b71323cdb1d6e`.

- Change: chore: bump release version to 1.0.16
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bf5bcf4f3586](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bf5bcf4f35866b579036b42b29909c04c45e2251)
- Changes since 1.0.15-staging.34: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/48d92a958fad656577a1e8071598c156b4021329...bf5bcf4f35866b579036b42b29909c04c45e2251

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-staging.36@sha256:79ab8d49bd29045db515d3cacf2bb2b2ee3a9a3e5422ba71c1b8abe8bb426d82` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-staging.36@sha256:16877109e10cdec79ee5b71033915413c0ab2b02660fbbbe8a60f75081af6f22` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-staging.36@sha256:05c26408bcab05120fdeb743493ff9a53e9edd3d3f854c7bcbcb1761dacf29e7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-staging.36@sha256:4f0774af93dcb571dd4e7c6557fb1c40281f98624643be9e745b24c42977f339` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-staging.36@sha256:4f0774af93dcb571dd4e7c6557fb1c40281f98624643be9e745b24c42977f339` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-staging.36@sha256:7614c1f3f1a5fda2be088c4dc93310d4e8d96708a5ec77c803fc2dbc304b1c22` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-staging.36@sha256:077774cc6fd57a809a1db3978bfc1038644f926df566d4d8e0019cd719c3ef32` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.16-staging.36.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-staging.34

<!-- source-commit: 48d92a958fad656577a1e8071598c156b4021329 version: 1.0.15-staging.34 -->
Published 2026-12-28. Archive SHA-256 `63774bb11a21ef96ef226c26bdf8959d01405fd00c8e00a6194c1c6e3d64eee7`.

- Change: chore: bump release version to 1.0.15
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@48d92a958fad](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/48d92a958fad656577a1e8071598c156b4021329)
- Changes since 1.0.15-staging.33: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/48d92a958fad656577a1e8071598c156b4021329...48d92a958fad656577a1e8071598c156b4021329

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-staging.34@sha256:2881f3c48d4d45970055d620a85051432e90b1d732298bf87ecdef21227ea313` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-staging.34@sha256:347495f38b1512791efa38bdee08feb7db9b744d1bb91def2b7d8b09758d5abc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-staging.34@sha256:82852443b2b2c8f92699471734908231c7dbf24de33885678cbee0b3598fb82f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-staging.34@sha256:1c021cb6b309e7dea6ef478821e646ffad16df93ce674985e62af384660f1810` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-staging.34@sha256:1c021cb6b309e7dea6ef478821e646ffad16df93ce674985e62af384660f1810` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-staging.34@sha256:e931b3691956bdfdeb185d0b65ca80e591e700c7b19f918f4a03639d2bb5c7d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-staging.34@sha256:21d788219b4379db9258d90bb94dd2650fe169bf1bc8f19babcb5804cfabccf5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.15-staging.34.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-staging.33

<!-- source-commit: 48d92a958fad656577a1e8071598c156b4021329 version: 1.0.15-staging.33 -->
Published 2026-12-28. Archive SHA-256 `2428871526d69ce14ffa8dec544546455d8de00eb32f9539d121fc512c3d19f6`.

- Change: chore: bump release version to 1.0.15
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@48d92a958fad](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/48d92a958fad656577a1e8071598c156b4021329)
- Changes since 1.0.14-staging.32: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f0715fda60ee76d273945c6e567a0675baa81637...48d92a958fad656577a1e8071598c156b4021329

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-staging.33@sha256:2881f3c48d4d45970055d620a85051432e90b1d732298bf87ecdef21227ea313` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-staging.33@sha256:347495f38b1512791efa38bdee08feb7db9b744d1bb91def2b7d8b09758d5abc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-staging.33@sha256:82852443b2b2c8f92699471734908231c7dbf24de33885678cbee0b3598fb82f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-staging.33@sha256:1c021cb6b309e7dea6ef478821e646ffad16df93ce674985e62af384660f1810` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-staging.33@sha256:1c021cb6b309e7dea6ef478821e646ffad16df93ce674985e62af384660f1810` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-staging.33@sha256:e931b3691956bdfdeb185d0b65ca80e591e700c7b19f918f4a03639d2bb5c7d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-staging.33@sha256:21d788219b4379db9258d90bb94dd2650fe169bf1bc8f19babcb5804cfabccf5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.15-staging.33.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.14-staging.32

<!-- source-commit: f0715fda60ee76d273945c6e567a0675baa81637 version: 1.0.14-staging.32 -->
Published 2026-12-27. Archive SHA-256 `3d25ad9c4a3aa331e8ed3dbb906ec93a1b802c1bbb862873527c788a1a43e0e0`.

- Change: Merge pull request #561 from asmitonweb/record-page-original-sections
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f0715fda60ee](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f0715fda60ee76d273945c6e567a0675baa81637)
- Changes since 1.0.13-staging.31: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/37d0b7498e4dbd3e7e034276aa51f052f3c38a34...f0715fda60ee76d273945c6e567a0675baa81637

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.14-staging.32@sha256:7b63ceb3b441deaf6bff5af36c326fc8cb7cc61ff6c2514884553865598d2dd2` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.14-staging.32@sha256:f9ee535ef96a9deaf7f5b110421844a73e246e742f81b7ac07634cb11c92df88` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.14-staging.32@sha256:f64add2849a79cbd33808846ad956ce04543bfacb6b8a61ea0dce5ca3bdb2475` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-staging.32@sha256:49a676b9952bf4de06a76be281c305e801a09714350895677468395e878b9fda` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-staging.32@sha256:49a676b9952bf4de06a76be281c305e801a09714350895677468395e878b9fda` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.14-staging.32@sha256:192f6c93efc655496e1f7cded4cf13a33b2110d540d74e7b73b191285c10903d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.14-staging.32@sha256:79b21ef634f27b668fb739c309f96e0972b6c5e1887a32c36a90f63c9fe8de0c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.14-staging.32.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-staging.31

<!-- source-commit: 37d0b7498e4dbd3e7e034276aa51f052f3c38a34 version: 1.0.13-staging.31 -->
Published 2026-12-23. Archive SHA-256 `e4901b73c4b13132ed77839f8b63051c36a489c5f17b6f7e735f148cae3c6a3b`.

- Change: chore: bump release version to 1.0.13
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@37d0b7498e4d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/37d0b7498e4dbd3e7e034276aa51f052f3c38a34)
- Changes since 1.0.12-staging.29: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8696f0d5f4f7706bf4583a0ef815f6d438eaa88d...37d0b7498e4dbd3e7e034276aa51f052f3c38a34

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-staging.31@sha256:c675c3d2c3342583bb399ab2b5fc1b8bc65837455940ad29e3c8896658778716` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-staging.31@sha256:b767ad922988f24564638e9a1553370d92dbf7df3fbd12c3f96385e607d5501b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-staging.31@sha256:7c0ea83f28d3973932f8f33d3e881bd09a9debd5a718b6d0826a5eb8668cd020` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-staging.31@sha256:eef40fb90daf2b2d6f1e6665c24b806802ae84f5cb85e33f9d705213f61d8d35` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-staging.31@sha256:eef40fb90daf2b2d6f1e6665c24b806802ae84f5cb85e33f9d705213f61d8d35` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-staging.31@sha256:738fe82da1882af27b7df70ae506c1fa629511eaf8733991a833baf9f03837e0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-staging.31@sha256:141f21f6a541b87c4780c3155cf37b52b9885444d4b515020e1e073f167b40e2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.13-staging.31.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-staging.29

<!-- source-commit: 8696f0d5f4f7706bf4583a0ef815f6d438eaa88d version: 1.0.12-staging.29 -->
Published 2026-12-21. Archive SHA-256 `701499a4f7d99adc97932c8fcbe58b42434fe4d4f53ea6c4f6faa213bb71adc9`.

- Change: chore: bump release version to 1.0.12
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8696f0d5f4f7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8696f0d5f4f7706bf4583a0ef815f6d438eaa88d)
- Changes since 1.0.11-staging.28: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3a7e808c2006e2184689d5543b27c5dc88f934bf...8696f0d5f4f7706bf4583a0ef815f6d438eaa88d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-staging.29@sha256:001257022530243c6d763a8ccbbc121fa3b7a6385b7224ef4281aa106add87e4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-staging.29@sha256:8fe12439e6ccd0f664c25f4442214c8a1928785d0285fdf3e9f034a900cc6ec2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-staging.29@sha256:0031af85d38abc5da0ca25ad9a21494aa7ec52710592c1d89f4601b73b8cb0f4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-staging.29@sha256:56564348ec5f735f341cf109bdb5287aad1e2c3fd159d638da53344d57058bd7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-staging.29@sha256:56564348ec5f735f341cf109bdb5287aad1e2c3fd159d638da53344d57058bd7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-staging.29@sha256:b0240d29e05a38ea53a98c05c4e750c31002d430521e976690f272c868c18924` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-staging.29@sha256:27640b15bda9d05ec677bcc211069b704efbc7e06ace1da3501c855129516949` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.12-staging.29.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.11-staging.28

<!-- source-commit: 3a7e808c2006e2184689d5543b27c5dc88f934bf version: 1.0.11-staging.28 -->
Published 2026-12-21. Archive SHA-256 `5d57889a66958b349910cf3f55700030ff7db037fd8684d4fe854eeb3f22c680`.

- Change: chore: bump release version to 1.0.11
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3a7e808c2006](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3a7e808c2006e2184689d5543b27c5dc88f934bf)
- Changes since 1.0.10-staging.26: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/90a39d1ed562c35e275fac67a93ba273437bc16c...3a7e808c2006e2184689d5543b27c5dc88f934bf

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.11-staging.28@sha256:8d52dc68de247bae2fd5b86f0d06951b5b42e76ac6a1c33f352a49163439aab9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.11-staging.28@sha256:1041dcebf41ee3b5947b7192b70861647bd9e55e33c0f160d0190bafba78058e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.11-staging.28@sha256:229d4f0d27ff8694af2e7be3df72bccce11d5f5dcbefd358e37d2e5be1f212ca` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-staging.28@sha256:86887629ef98dc0661d62db514a914359a9fd84662c9ae8a87232baca8cb7aa3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-staging.28@sha256:86887629ef98dc0661d62db514a914359a9fd84662c9ae8a87232baca8cb7aa3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.11-staging.28@sha256:81342527f1951c7c20c22fedc0a70bfc4427ae5d30758f669b8ddb00b1dcb64c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.11-staging.28@sha256:5e3b62ce3900d2e1c822696acf0a30eee9b7d31fab02b43736c4c748c53fc842` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.11-staging.28.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-staging.26

<!-- source-commit: 90a39d1ed562c35e275fac67a93ba273437bc16c version: 1.0.10-staging.26 -->
Published 2026-12-20. Archive SHA-256 `7fdc8de3202a83f1693c94f55ac2b7fa275ab149dcbc8f96fad2383cfc0b3698`.

- Change: chore: bump release version to 1.0.10
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@90a39d1ed562](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/90a39d1ed562c35e275fac67a93ba273437bc16c)
- Changes since 1.0.9-staging.25: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/09e7c83e658a32a797317479b56e521325c6ee5b...90a39d1ed562c35e275fac67a93ba273437bc16c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-staging.26@sha256:7a66da221d68ff9af3f67373d5e122f075316d39273dba8845c451f76324c592` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-staging.26@sha256:2b7d6b6e4dee514a7340748b412dd250e0803570358450d9e8a54a5b5e7cc0ff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-staging.26@sha256:401f52170de1150aea40d4d26cae357e3871fbf6554f43928dafc6bbfaea0c62` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-staging.26@sha256:ebe25df7b6176299927e44954a9c0c4b2cd5fbdc3f533624bfe91df2643e235f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-staging.26@sha256:ebe25df7b6176299927e44954a9c0c4b2cd5fbdc3f533624bfe91df2643e235f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-staging.26@sha256:6baa1ae32e1e6462417b4b3967f791b276717ae1d5f383595dd32794faa2b2b9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-staging.26@sha256:cee9a76eb31bab2353bf881588a6e48aa3a3fdbed76a3c6349da7848d764a61a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.10-staging.26.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.9-staging.25

<!-- source-commit: 09e7c83e658a32a797317479b56e521325c6ee5b version: 1.0.9-staging.25 -->
Published 2026-12-18. Archive SHA-256 `76aa82c97e27941daad2bf7c0f6723ea3e3bb4d9c1d59146d4082bece5d866c8`.

- Change: Merge pull request #522 from simretyibeltal-commits/develop
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@09e7c83e658a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/09e7c83e658a32a797317479b56e521325c6ee5b)
- Changes since 1.0.8-staging.24: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e6297bc70ed944da6ef4de8cb66ce4aadcb67e38...09e7c83e658a32a797317479b56e521325c6ee5b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.9-staging.25@sha256:1914d6ce6ff73394ed2f50bd4d2559bcdbfd0019decfc674df4210efa761c7dd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.9-staging.25@sha256:ff567b9364f48607969252d96ab7495622aeef4f5805c38e16d0eabb1d7000ef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.9-staging.25@sha256:883aeda5b70227d895238bad7dd3435db4e98d411701fa519e64d77da6046495` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-staging.25@sha256:4c726d7e130498b4a6dbca5df415c341b172bc8332a0dc1ae3194263f677f20c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-staging.25@sha256:4c726d7e130498b4a6dbca5df415c341b172bc8332a0dc1ae3194263f677f20c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.9-staging.25@sha256:8996fae27ee42bd577678e55e83095d4e1769ec90a2a4c83ef9d45e46f296de1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.9-staging.25@sha256:8481db0611184539d73c077ec445676291011729571ce26960135ff29eb51911` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.9-staging.25.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.8-staging.24

<!-- source-commit: e6297bc70ed944da6ef4de8cb66ce4aadcb67e38 version: 1.0.8-staging.24 -->
Published 2026-12-18. Archive SHA-256 `63c8ca6744a10b685e19279812eba90e29c1e1c3af07ea6e16b67027869b6470`.

- Change: chore: bump release version to 1.0.8
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e6297bc70ed9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e6297bc70ed944da6ef4de8cb66ce4aadcb67e38)
- Changes since 1.0.5-staging.18: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...e6297bc70ed944da6ef4de8cb66ce4aadcb67e38

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.8-staging.24@sha256:3895270751980f2fae4115cf4f54b5a348cdef114f49fb0549169991ce771631` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.8-staging.24@sha256:3ac35664c8ade2c5501fa4f23aa0f17e7a3eef666cd6f9c71619bb0ceb3068c8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.8-staging.24@sha256:f37f8875839a7cac39f5c0dc479ce6b4167a2aed38e8a05d70473124d1dc0d4f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.8-staging.24@sha256:0ec8f11c96131c862536f7cb0d066e3bcc83754c108bb4d3cce4b347ffdfc149` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.8-staging.24@sha256:0ec8f11c96131c862536f7cb0d066e3bcc83754c108bb4d3cce4b347ffdfc149` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.8-staging.24@sha256:e9969cb34b65adb8fb404eaf2876342a9e0c7b14f4e392ec9e88891710d8e26f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.8-staging.24@sha256:85aa3fc95305fccd541ca0caaab6ec99e4a4a382e72994534468b5b7d98b56d1` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.8-staging.24.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-staging.18

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-staging.18 -->
Published 2026-12-15. Archive SHA-256 `96c0dcbabde7f0a4994a0efd9840d7bba7e800b9ce4dc662e32200cee21c0668`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.5-staging.17: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-staging.18@sha256:adbce71c392577401bdd82e19c9e3630b997bf28c1201617fe889f36075a42fd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-staging.18@sha256:f435f109eae5d55390013a4b7db4870d4f667a49539e47da589025ad4d542058` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-staging.18@sha256:4415d0957eab160e912844a355da1a18768eab2cdf7986b5d2085ef2a86504e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.18@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.18@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-staging.18@sha256:a8c2f7a6a82e4c511ac6369702cc8e51c7871f20824cac184c70e95e35d7392d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-staging.18@sha256:9d4058cc536ce6315d0df7377c171f07eb5ada55b4d3d02fe5ba6c588a8b96d7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.5-staging.18.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-staging.17

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-staging.17 -->
Published 2026-12-15. Archive SHA-256 `198afa04adb4e96af2473587cae931275ba21b61f71c572fc1751fca9b7067d6`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.5-staging.16: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-staging.17@sha256:adbce71c392577401bdd82e19c9e3630b997bf28c1201617fe889f36075a42fd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-staging.17@sha256:f435f109eae5d55390013a4b7db4870d4f667a49539e47da589025ad4d542058` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-staging.17@sha256:4415d0957eab160e912844a355da1a18768eab2cdf7986b5d2085ef2a86504e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.17@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.17@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-staging.17@sha256:a8c2f7a6a82e4c511ac6369702cc8e51c7871f20824cac184c70e95e35d7392d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-staging.17@sha256:9d4058cc536ce6315d0df7377c171f07eb5ada55b4d3d02fe5ba6c588a8b96d7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.5-staging.17.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-staging.16

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-staging.16 -->
Published 2026-12-15. Archive SHA-256 `d40106c63f238966404b1613e8e63173cc20eb3ecd763f8962f3ac0877dd1590`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.5-staging.15: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-staging.16@sha256:adbce71c392577401bdd82e19c9e3630b997bf28c1201617fe889f36075a42fd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-staging.16@sha256:f435f109eae5d55390013a4b7db4870d4f667a49539e47da589025ad4d542058` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-staging.16@sha256:4415d0957eab160e912844a355da1a18768eab2cdf7986b5d2085ef2a86504e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.16@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.16@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-staging.16@sha256:a8c2f7a6a82e4c511ac6369702cc8e51c7871f20824cac184c70e95e35d7392d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-staging.16@sha256:9d4058cc536ce6315d0df7377c171f07eb5ada55b4d3d02fe5ba6c588a8b96d7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.5-staging.16.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-staging.15

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-staging.15 -->
Published 2026-12-15. Archive SHA-256 `1f00ca44f2389df4ad71562241ebd077faa4ecddee654309dcf6319d34b92fca`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.3-staging.10: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/356956ceeffd48edfe41141b22e4b9b28bf56489...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-staging.15@sha256:243099b21b66663417a3413f376fe0fdfa63bf2070ffea7b37cf2c0e6e80c0ce` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-staging.15@sha256:ec0f024dfa6d84a09e5c069fc899ccddd4323472e134b1cc89a8a61f0aa61448` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-staging.15@sha256:3975342a4220df208f016846be67f68e60224204cbab4dc9438bd68117833cc1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.15@sha256:710a0b84389f2e3077fea2cf3a694da1899ae122ac737c3859042cb1e2705fb5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-staging.15@sha256:710a0b84389f2e3077fea2cf3a694da1899ae122ac737c3859042cb1e2705fb5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-staging.15@sha256:e478c2d53af0246973dac5d0cf023b31683192cbe71419ca46c4948ccbf864da` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-staging.15@sha256:2c6dc8c1f155cee1e878e723979441083d926b523abff1d2757dcd94d507ef66` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.5-staging.15.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.3-staging.10

<!-- source-commit: 356956ceeffd48edfe41141b22e4b9b28bf56489 version: 1.0.3-staging.10 -->
Published 2026-12-15. Archive SHA-256 `7f3e824eafae6035658d929b5d4b8b7159e5ccd94116b872ffa12f0ab6535f4e`.

- Change: chore: bump release version to 1.0.3
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@356956ceeffd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/356956ceeffd48edfe41141b22e4b9b28bf56489)
- Changes since 1.0.3-staging.9: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/356956ceeffd48edfe41141b22e4b9b28bf56489...356956ceeffd48edfe41141b22e4b9b28bf56489

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.3-staging.10@sha256:5ce4f01398c0df55fd163389f1d237e44d0308942a2d87bfadd8edd8de556617` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.3-staging.10@sha256:7c8852ebf8cfef8812eb854c36cdcdc52fb32925b50c9c7a194878f9354b71a1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.3-staging.10@sha256:ea0205bdd5c946fc4856799df7b6874b4037c77e7cf6e86ab1735852706b6dc9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.3-staging.10@sha256:12d98ce3890a1d4040d95da13254866f2227651775aabe9517bcb9d0c9d309b2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.3-staging.10@sha256:12d98ce3890a1d4040d95da13254866f2227651775aabe9517bcb9d0c9d309b2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.3-staging.10@sha256:4214ad726639b68524a27462d663034df292a2631ae1f75a1a4b3d4dcea5c556` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.3-staging.10@sha256:755b86bf5357f485f485f9e6833ce78240e72774afc6580099ec316886c4de91` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.3-staging.10.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.3-staging.9

<!-- source-commit: 356956ceeffd48edfe41141b22e4b9b28bf56489 version: 1.0.3-staging.9 -->
Published 2026-12-15. Archive SHA-256 `66015faef273706dfeb4b3d846dcaa4e505e3f57c08dd2c697b13864deebd59d`.

- Change: chore: bump release version to 1.0.3
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@356956ceeffd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/356956ceeffd48edfe41141b22e4b9b28bf56489)
- Changes since 1.0.2-staging.8: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/03170b9c40ec50a40f623fb38cc91e10a8692c92...356956ceeffd48edfe41141b22e4b9b28bf56489

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.3-staging.9@sha256:5ce4f01398c0df55fd163389f1d237e44d0308942a2d87bfadd8edd8de556617` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.3-staging.9@sha256:7c8852ebf8cfef8812eb854c36cdcdc52fb32925b50c9c7a194878f9354b71a1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.3-staging.9@sha256:ea0205bdd5c946fc4856799df7b6874b4037c77e7cf6e86ab1735852706b6dc9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.3-staging.9@sha256:12d98ce3890a1d4040d95da13254866f2227651775aabe9517bcb9d0c9d309b2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.3-staging.9@sha256:12d98ce3890a1d4040d95da13254866f2227651775aabe9517bcb9d0c9d309b2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.3-staging.9@sha256:4214ad726639b68524a27462d663034df292a2631ae1f75a1a4b3d4dcea5c556` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.3-staging.9@sha256:755b86bf5357f485f485f9e6833ce78240e72774afc6580099ec316886c4de91` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.3-staging.9.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-staging.8

<!-- source-commit: 03170b9c40ec50a40f623fb38cc91e10a8692c92 version: 1.0.2-staging.8 -->
Published 2026-12-13. Archive SHA-256 `80479c60dabf681c992055e884c5786c871351dc7ac862a4299b917cab23cdff`.

- Change: G2R-829: upload the farmer photo under a name the document store accepts (#427)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@03170b9c40ec](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/03170b9c40ec50a40f623fb38cc91e10a8692c92)
- Changes since 1.0.2-staging.7: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/03170b9c40ec50a40f623fb38cc91e10a8692c92...03170b9c40ec50a40f623fb38cc91e10a8692c92

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.8@sha256:54f23b4fd05285a970fcae101327c191679cf7bcabadc4aac662e02b460ab1b1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-staging.8@sha256:7a13027686505eb85be93f28241459be791cc2e75884c7bf39c3afb2dcefbe3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-staging.8@sha256:ad2e4207330527d1d6cc2e281ba22f6789d335d274c42d7657fb358bdc963ce7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.8@sha256:97069a7470bf8c89ac315542a4b74ce4ccd835b9acc0ae473e512aeaa42601f4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.8@sha256:97069a7470bf8c89ac315542a4b74ce4ccd835b9acc0ae473e512aeaa42601f4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-staging.8@sha256:a996bc44fd0f80f1d81744d39bf5b6fdae079ec79e9f8b8a68f3042c24d9e26c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.8@sha256:a99a740aee39b3966a86eb4fde3725b2b3dbafeb8f0a01266b41295e5380a9e9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.2-staging.8.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-staging.7

<!-- source-commit: 03170b9c40ec50a40f623fb38cc91e10a8692c92 version: 1.0.2-staging.7 -->
Published 2026-12-13. Archive SHA-256 `bdb3f3cd98b181f202e1e8708dd6ab1acfe7054af62d9a799ac3fb116be51cb9`.

- Change: G2R-829: upload the farmer photo under a name the document store accepts (#427)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@03170b9c40ec](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/03170b9c40ec50a40f623fb38cc91e10a8692c92)
- Changes since 1.0.2-staging.6: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/cd0e71a7911de3786d446f99f2b7b4180cb13a3e...03170b9c40ec50a40f623fb38cc91e10a8692c92

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.7@sha256:54f23b4fd05285a970fcae101327c191679cf7bcabadc4aac662e02b460ab1b1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-staging.7@sha256:7a13027686505eb85be93f28241459be791cc2e75884c7bf39c3afb2dcefbe3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-staging.7@sha256:ad2e4207330527d1d6cc2e281ba22f6789d335d274c42d7657fb358bdc963ce7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.7@sha256:97069a7470bf8c89ac315542a4b74ce4ccd835b9acc0ae473e512aeaa42601f4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.7@sha256:97069a7470bf8c89ac315542a4b74ce4ccd835b9acc0ae473e512aeaa42601f4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-staging.7@sha256:a996bc44fd0f80f1d81744d39bf5b6fdae079ec79e9f8b8a68f3042c24d9e26c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.7@sha256:a99a740aee39b3966a86eb4fde3725b2b3dbafeb8f0a01266b41295e5380a9e9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.2-staging.7.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-staging.6

<!-- source-commit: cd0e71a7911de3786d446f99f2b7b4180cb13a3e version: 1.0.2-staging.6 -->
Published 2026-12-08. Archive SHA-256 `32a81c6239e2b60aa7169a3349b3e160b768460e7916008c1548a70d1981a95f`.

- Change: Remove the unused registry-connector image folder and tidy project metadata (#392)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@cd0e71a7911d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/cd0e71a7911de3786d446f99f2b7b4180cb13a3e)
- Changes since 1.0.2-staging.5: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a...cd0e71a7911de3786d446f99f2b7b4180cb13a3e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.6@sha256:fb00e23a8683bb449f212a24ad84aa8cb72f4d060db6afa52146827849e04ead` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-staging.6@sha256:86e32955790cd9f0f113cbd8e639b651abd916218db5a53706e2ce9be4d4a826` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-staging.6@sha256:fcb364be11cfab0e4e0d9444000163c283111dffa79cb590398ab56daa3aff80` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.6@sha256:ff5926a3b3f1d543e32d48a22fcbc0db6c59c78ffec4cd03b35a5a12fcc89033` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.6@sha256:ff5926a3b3f1d543e32d48a22fcbc0db6c59c78ffec4cd03b35a5a12fcc89033` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-staging.6@sha256:260d37d06c6482eadd46c543b747d80c09ab7feb1ab6a2d0c3611fb14b0d7327` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.6@sha256:7f446a55fa9efa821fec87b9dc0d78f88bc106ef5054ab41ed295cb10b20e46d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.2-staging.6.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-staging.5

<!-- source-commit: a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a version: 1.0.2-staging.5 -->
Published 2026-11-30. Archive SHA-256 `7e96dc8c0a465109102b01a6fd30da9053353f13f5eb835a63a694792d7e78f5`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a5eb792a5adf](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a)
- Changes since 1.0.2-staging.4: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a...a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.5@sha256:870455812aac227dac074b9240a9e910d0b3f58bc3b6a9975fd3c2070f8fa0e8` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-staging.5@sha256:97daa9f85d3d9a50fb3bd973a400349f73e777a7dcaa2217bf35ad33c1d31d2b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-staging.5@sha256:06b9abc3eea9246f87d16720f353233312f6f5da994e907c62ffe207c5cf720e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.5@sha256:15f6f67556eefab77842d0c3801c8957052d5ed44c1e78d188cae9b1e3fcb730` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.5@sha256:15f6f67556eefab77842d0c3801c8957052d5ed44c1e78d188cae9b1e3fcb730` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-staging.5@sha256:0569409f3a7c017996370d08285100ced78a34c58efba651551c56e9ef298d83` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.5@sha256:b6f9d81b91ea31fdcadb6c0e4ddf075589b95562dcf6ad816b69b68aa49f313b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.2-staging.5.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-staging.4

<!-- source-commit: a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a version: 1.0.2-staging.4 -->
Published 2026-11-30. Archive SHA-256 `926ff38f14d3884aab54822d46a5ebc071684eb6c84db776883543fb0acdbdf5`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a5eb792a5adf](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a)
- Changes since 1.0.0-staging.1: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6c254db5ce0e5619bca78e7c200fe6c602c62d49...a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.4@sha256:870455812aac227dac074b9240a9e910d0b3f58bc3b6a9975fd3c2070f8fa0e8` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-staging.4@sha256:97daa9f85d3d9a50fb3bd973a400349f73e777a7dcaa2217bf35ad33c1d31d2b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-staging.4@sha256:06b9abc3eea9246f87d16720f353233312f6f5da994e907c62ffe207c5cf720e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.4@sha256:15f6f67556eefab77842d0c3801c8957052d5ed44c1e78d188cae9b1e3fcb730` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-staging.4@sha256:15f6f67556eefab77842d0c3801c8957052d5ed44c1e78d188cae9b1e3fcb730` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-staging.4@sha256:0569409f3a7c017996370d08285100ced78a34c58efba651551c56e9ef298d83` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.4@sha256:b6f9d81b91ea31fdcadb6c0e4ddf075589b95562dcf6ad816b69b68aa49f313b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.2-staging.4.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-staging.1

<!-- source-commit: 6c254db5ce0e5619bca78e7c200fe6c602c62d49 version: 1.0.0-staging.1 -->
Published 2026-11-29. Archive SHA-256 `aad544c39e3ced13d45097eefae5269e1990a165d59b431ac9ea6d346678066e`.

- Change: Staging: take the object-store host from oan-helm's farmer values (#353)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6c254db5ce0e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6c254db5ce0e5619bca78e7c200fe6c602c62d49)
- Changes since 1.0.0-staging.63: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6c254db5ce0e5619bca78e7c200fe6c602c62d49...6c254db5ce0e5619bca78e7c200fe6c602c62d49

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-staging.1@sha256:afc6544351ae06ae61db482a14cecb13c094888d31f26236f1a0eac18fe992a4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-staging.1@sha256:cbaefb0f0bf6485d1e22c76854c5e1dc80ccfe48e1178d14e2ce6c14034ecdff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-staging.1@sha256:bb75e809f8c9483a2c6b8f6f712f006a84119ebc2a7113bf5196bf6c0dd7826f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.1@sha256:41db977620b8ed33a25e917301dae31e94090abe8d112a2f409592caab3e5021` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.1@sha256:41db977620b8ed33a25e917301dae31e94090abe8d112a2f409592caab3e5021` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-staging.1@sha256:eed402f620b218f90a1a5394ed9f76491d91bfe771302d53386664f5925148b1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-staging.1@sha256:2300176b31a48bf504748174e792483f930320b76ca9e4ece65369537e6e8dba` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-staging.1.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-staging.63

<!-- source-commit: 6c254db5ce0e5619bca78e7c200fe6c602c62d49 version: 1.0.0-staging.63 -->
Published 2026-11-25. Archive SHA-256 `d07e204583e4119fba1630dffd635836227970d96438fa496db1c131acc4fa9b`.

- Change: Staging: take the object-store host from oan-helm's farmer values (#353)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6c254db5ce0e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6c254db5ce0e5619bca78e7c200fe6c602c62d49)
- Changes since 1.0.0-staging.61: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c3862b1317102f18a8f9e8dd2cf93293c80fd2a3...6c254db5ce0e5619bca78e7c200fe6c602c62d49

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-staging.63@sha256:afc6544351ae06ae61db482a14cecb13c094888d31f26236f1a0eac18fe992a4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-staging.63@sha256:cbaefb0f0bf6485d1e22c76854c5e1dc80ccfe48e1178d14e2ce6c14034ecdff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-staging.63@sha256:bb75e809f8c9483a2c6b8f6f712f006a84119ebc2a7113bf5196bf6c0dd7826f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.63@sha256:41db977620b8ed33a25e917301dae31e94090abe8d112a2f409592caab3e5021` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.63@sha256:41db977620b8ed33a25e917301dae31e94090abe8d112a2f409592caab3e5021` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-staging.63@sha256:eed402f620b218f90a1a5394ed9f76491d91bfe771302d53386664f5925148b1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-staging.63@sha256:2300176b31a48bf504748174e792483f930320b76ca9e4ece65369537e6e8dba` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-staging.63.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-staging.61

<!-- source-commit: c3862b1317102f18a8f9e8dd2cf93293c80fd2a3 version: 1.0.0-staging.61 -->
Published 2026-11-25. Archive SHA-256 `b1db88c349597fc11163def00f2cc6b873fdae589f2b537be5b2daf54adf608a`.

- Change: Merge pull request #351 from asmitonweb/ci/farmer-staging-scm-poll
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c3862b131710](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c3862b1317102f18a8f9e8dd2cf93293c80fd2a3)
- Changes since 1.0.0-staging.59: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f...c3862b1317102f18a8f9e8dd2cf93293c80fd2a3

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-staging.61@sha256:ddb3433fca64e815a3a8b48b7dbe6fc82f5991a9ead02b5c8b87369cd7b949e9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-staging.61@sha256:468ff8d8fea92fa6b4e7932252832cf0f9d169ed5f444f55455c0054300a8390` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-staging.61@sha256:63c402acfa51ca3d0ef1ef55335291db7c48f87ee04645a3fb349f21c5a822ec` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.61@sha256:1f9d415ee02b01d8b1fd44526c21f51c2a213b6c633ad684b150b078a1ed460f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.61@sha256:1f9d415ee02b01d8b1fd44526c21f51c2a213b6c633ad684b150b078a1ed460f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-staging.61@sha256:5f1f92fab30a339358518027bf6ae93c1b72e77c1c6bc4ea2654492c27ff3e40` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-staging.61@sha256:083ba48c8af8ac354d50d21d9ade3c0f648d03f809c3470d0e115b93bec0d5f2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-staging.61.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-staging.59

<!-- source-commit: 0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f version: 1.0.0-staging.59 -->
Published 2026-11-25. Archive SHA-256 `546a9899e8dde1ee1afe78d8cb7f3d5c9c7a9614451168eb1cae382951976f5c`.

- Change: fix: weight household address, not size, for duplicate detection (#349)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0136c449a9d3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f)
- Changes since 1.0.0-rc.914: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/313e412af8904de870fb08ac19a63cafe805d2b7...0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-staging.59@sha256:4a2118e5f2f5f6596cb0ef4ac8eac49c7aed836af38a0eac3a1363bcd7a424bd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-staging.59@sha256:57e1d897c304d5a92e9cdac84eaa820b4dae304daf60900e0ef128252cae6472` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-staging.59@sha256:7241c4bec1a24c6e0aaf840d584d1b2efc2fcc30edbab7f77ed5f60cfad18ad8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.59@sha256:f8ee0e18032c2629303ae2f9690b873fd2d31dd915a208c6f58e1eeba20e1157` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-staging.59@sha256:f8ee0e18032c2629303ae2f9690b873fd2d31dd915a208c6f58e1eeba20e1157` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-staging.59@sha256:d2f9ff12606df3e44bb707ae5a0338675517a815ee1641e11418074023795f46` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-staging.59@sha256:62b312071aef2cee72d231d39d4f1c89c88563ec0a58aa5c2e819077d79ccc35` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-staging.59.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.914

<!-- source-commit: 313e412af8904de870fb08ac19a63cafe805d2b7 version: 1.0.0-rc.914 -->
Published 2026-11-19. Archive SHA-256 `7aa47588eb0161fe3c642e86b56f3fefdba50cefecfe43d341c2fafeeec8339a`.

- Change: Connector: read a release's pre-rename values under their oan names (#330)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@313e412af890](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/313e412af8904de870fb08ac19a63cafe805d2b7)
- Changes since 1.0.0-rc.912: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/26693c00b5837b8de4f7e94bbaa39e4a962f2de5...313e412af8904de870fb08ac19a63cafe805d2b7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.914@sha256:22b44cc45b15648e126426c66b39c62b6e1467d44b370ffe4bb1299f2353fafd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.914@sha256:6455679d44454e965620162b11925b36f0b94f64f9fa0d141be176a9846ffc84` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.914@sha256:7d9517b97a436dc09aea0a56199c48811a5c285c0aa08d1adab40b0bc587b754` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.914@sha256:6c10465bc14d12f1439ec25becee5d9b0c5691f996347451516bb0f437e3800b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.914@sha256:6c10465bc14d12f1439ec25becee5d9b0c5691f996347451516bb0f437e3800b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.914@sha256:254a747267fd877af02bc71540c6041594577288f0aa3f172b958631ab644f32` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.914@sha256:5e41b34cd5cddcf6469faf384f7d340e3e44f3d182e003da66ec3804dae1f19c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.914.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.912

<!-- source-commit: 26693c00b5837b8de4f7e94bbaa39e4a962f2de5 version: 1.0.0-rc.912 -->
Published 2026-11-19. Archive SHA-256 `df248ce3c2a5eebf5e807df8434c38398d413548f6cfb11b5fd477d54c175f58`.

- Change: Farmer list: the last name header reads Grandfather's name (#328)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@26693c00b583](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/26693c00b5837b8de4f7e94bbaa39e4a962f2de5)
- Changes since 1.0.0-rc.892: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b8ddaf93422e72f13bb6a913e3897fddbd2c87ad...26693c00b5837b8de4f7e94bbaa39e4a962f2de5

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.912@sha256:0c84a5bffe2bef8dd09140b7be93cc436be952cbda0217fe3dfaecd7e47d8649` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.912@sha256:c7afaec8a28e6c185f51ab8bb7fd8ec8d2eac4e0ed08edb6020bc8e1bc1957ed` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.912@sha256:0a265a2cbb4863ba468986d2c4291459f79ce0623682cd6960f0d7f5ca91ace1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.912@sha256:8e577ffc7db70861b4dd8b19aabd3952f1e26f333008986be78d6f808e41f62d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.912@sha256:8e577ffc7db70861b4dd8b19aabd3952f1e26f333008986be78d6f808e41f62d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.912@sha256:15ab6d601d4cae8f4323d42aa13916cdb1b2fa51d8fddda8820dd32e3c32bbc2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.912@sha256:db2652327e5531d1dd31b5b6486d86c300de898ed9c730257e420970f4656080` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.912.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.892

<!-- source-commit: b8ddaf93422e72f13bb6a913e3897fddbd2c87ad version: 1.0.0-rc.892 -->
Published 2026-11-16. Archive SHA-256 `a144e04cfa43fc4bd3cb4d29a3eded292f65f1569f1bb79c4ab0d27f35094011`.

- Change: Connector definitions hook pulls with the connector API's pull secrets (#310)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b8ddaf93422e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b8ddaf93422e72f13bb6a913e3897fddbd2c87ad)
- Changes since 1.0.0-rc.890: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/13c95fa361c1019919f7edcfeae6ba72d56c94d4...b8ddaf93422e72f13bb6a913e3897fddbd2c87ad

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.892@sha256:e5d3922d457c27080b6677531eca7a00663ca6e8bf71e275db46362aa3c41862` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.892@sha256:2742fbf0ef14881f5c77b698536c91c0de045f3eea7408749dd84d75659cef56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.892@sha256:0de7dca3e28d509e80aeaf0031dea2bb26df8fa070f6bed593b441b558e755b9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.892@sha256:70bc138df695c5b306d185d4de4546790b50bb70f0e533fc2074413c89384fc5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.892@sha256:70bc138df695c5b306d185d4de4546790b50bb70f0e533fc2074413c89384fc5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.892@sha256:cc9de6ac7853c58414a11e17e882a7fad6d7c71469cad20674b1052cdc17705c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.892@sha256:3e33a373a98a03ef07992eab0e00465fab40b9157c8a1d958ef3cb8e7b514a5e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.892.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.890

<!-- source-commit: 13c95fa361c1019919f7edcfeae6ba72d56c94d4 version: 1.0.0-rc.890 -->
Published 2026-11-16. Archive SHA-256 `d3761cdc8cd31df9dfc9f15e69411f774ede5b37f7894692b66d2fcd0acd1e30`.

- Change: One Postman collection for the three registries, passing on New Dev (#307)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@13c95fa361c1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/13c95fa361c1019919f7edcfeae6ba72d56c94d4)
- Changes since 1.0.0-rc.882: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4db9d979983b739639ece05110ec940c34253fe6...13c95fa361c1019919f7edcfeae6ba72d56c94d4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.890@sha256:13de7b56dcfa1b360a64a483a5074c70e62ac7b2f94d60ae91ec4e0f5bf3211e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.890@sha256:3df12c170f9013b73ae959184ed71f99e95620b736b2f6b97b7c12dbeb8cbd2d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.890@sha256:cddff5930ff86f7bdee22a896f09c82517a13d29f3ea7b94aeff8f50f3b5365a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.890@sha256:a03f2b59e383c1378dc42eb770d761ed587f182d7e18bcda04a9ddd03a0dd3b2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.890@sha256:a03f2b59e383c1378dc42eb770d761ed587f182d7e18bcda04a9ddd03a0dd3b2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.890@sha256:8b186179c886de1cf94f562b76683e652659f0ea41cef2be089ae985dff15933` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.890@sha256:f1f4a551e63c746bf8315d6e7fdc670f84e7478f42b3f6a6a9361ab629f55493` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.890.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.882

<!-- source-commit: 4db9d979983b739639ece05110ec940c34253fe6 version: 1.0.0-rc.882 -->
Published 2026-11-13. Archive SHA-256 `6aa9386d4fb0761040938018c95001fca1f88a58abcaae3ac911ae81733ef57f`.

- Change: Reporting views read multi-select columns safely (#297)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4db9d979983b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4db9d979983b739639ece05110ec940c34253fe6)
- Changes since 1.0.0-rc.880: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d1dbe1899224b31e9f973e3737a5484916fb6080...4db9d979983b739639ece05110ec940c34253fe6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.882@sha256:0081da0a23c6730ddb721a739e72271312c161b15756b78b8026d8785698fa17` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.882@sha256:018551b498200ef157ae16dc12d34da95521ea7d821cb5860ebb71d35fa5a53a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.882@sha256:77af81779049f74827eb6785e78d64d48e94f193dad0fdefad3bc5609b5bd473` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.882@sha256:8aa1aed11fcbb7bc7d62343e00ec2c760b3ebeb729531dbe03a22a71b9ec6558` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.882@sha256:8aa1aed11fcbb7bc7d62343e00ec2c760b3ebeb729531dbe03a22a71b9ec6558` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.882@sha256:42ed369c0ee9db33389429635513a0a88c72fc3ac27d139c5ad9aa9f26921da5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.882@sha256:b6ce940d6c2ebc8e44ea3d902b7f9fb353f936888088e21668c332cc3359d8f0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.882.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.880

<!-- source-commit: d1dbe1899224b31e9f973e3737a5484916fb6080 version: 1.0.0-rc.880 -->
Published 2026-11-13. Archive SHA-256 `d05bd38da8a8b7bcd9636b03f1fe6e6caf333679d746dd579922edee0face323`.

- Change: Farmer save: a multi-select answer must be a list (#295)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d1dbe1899224](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d1dbe1899224b31e9f973e3737a5484916fb6080)
- Changes since 1.0.0-rc.872: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9...d1dbe1899224b31e9f973e3737a5484916fb6080

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.880@sha256:c72bec26fbd38f4f5823954ca5a89da25fa3be38ea8b6cde404e6e67a33027d6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.880@sha256:f81699025360619480f54bea37fa3dae3edf450befc52027b4c999560015111e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.880@sha256:790ba582a3dedfdb81ff64265887c934f062f6b8b7750e6e66c6833e9d0ad9a8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.880@sha256:8fbd0fc86f4d3520f4476398f39338f708e2778f662851a0c3447dea950b11df` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.880@sha256:8fbd0fc86f4d3520f4476398f39338f708e2778f662851a0c3447dea950b11df` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.880@sha256:1ff02d7791237ddfe957c0c7f176e25d728d6cf4ab24ea6862b5a14a2f8a8037` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.880@sha256:99d7194de21b78b38e0dba74eba097a5efb583355231c8494d3e9066355251c1` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.880.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.872

<!-- source-commit: f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9 version: 1.0.0-rc.872 -->
Published 2026-11-12. Archive SHA-256 `8a743c22eafe32130f826e16a68696e2ae612d116804352533338689eec0e4e4`.

- Change: Deploy: the ECR refresher is a reviewed new resource (#290)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f34933b40049](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9)
- Changes since 1.0.0-rc.868: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a...f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.872@sha256:fb4bf97e57e553d6b5e30f2f87d1e3d01344c638fd911f72d6695438b7b4f870` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.872@sha256:e6fa00695738eb72cafbd1b6a70b318145699110141b94478dc74581795ae026` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.872@sha256:7fba8f00a56375a1036cceaab0fac0f41eb3de5884e80820f5be766757996d77` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.872@sha256:cc9e4f29b1eaa7cbbdec896af3f48edf29fd1e5a9fa095e22cfc4dcbd3c8aea2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.872@sha256:cc9e4f29b1eaa7cbbdec896af3f48edf29fd1e5a9fa095e22cfc4dcbd3c8aea2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.872@sha256:aa2430d0a9010e81a38b54340d969d4553ef9650c32bc4518ebc6b996a5e769c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.872@sha256:130ff37d7c8b773542fb99941f8998a626de260aeec6cbea4d82ed4c77cfe26f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.872.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.868

<!-- source-commit: e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a version: 1.0.0-rc.868 -->
Published 2026-11-12. Archive SHA-256 `e3892737bee3bac3e353af6a4efafd74045077c588a8aed93fd6931487db1307`.

- Change: Staging: the promotion delivers the Farmer dashboard UI from oan-helm (#286)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e7b12a88065c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a)
- Changes since 1.0.0-rc.866: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1e21bd9c1c57cc22fff206d2aed7019a7d8389a2...e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.868@sha256:3192c067c474e9b43ba229b3e105758050b2930e69ee061129026fe0b9d4a4fe` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.868@sha256:f1b289926341a682a97cc8b67370a066dfd2a5df984e95f2720875a73815366f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.868@sha256:a314e93f2583b2b29518a4c8d3d3fcb227da5543fee639d0684dcdae79efe00f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.868@sha256:4e8bc804691f4d6d2c22a0c753a9f2f0836ac0569db35fdc919690a93b3bd0b8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.868@sha256:4e8bc804691f4d6d2c22a0c753a9f2f0836ac0569db35fdc919690a93b3bd0b8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.868@sha256:281cd76bbbe0c704494214a4bc94730683e16595a7abe99fc958822bcf865e16` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.868@sha256:df846582bb6dce97835a0149d89476d2ab8bd1dd35c8a5070f2337891f0e5134` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.868.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.866

<!-- source-commit: 1e21bd9c1c57cc22fff206d2aed7019a7d8389a2 version: 1.0.0-rc.866 -->
Published 2026-11-12. Archive SHA-256 `f9467a3f1713316f9dd38fa45ea1d3848a134336c54c3b153832317d6aa15852`.

- Change: New Dev deploy check: allow the sample loader there (#284)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1e21bd9c1c57](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1e21bd9c1c57cc22fff206d2aed7019a7d8389a2)
- Changes since 1.0.0-rc.862: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/35c4c97bf1d708989adf68eee8b8c598a86c2112...1e21bd9c1c57cc22fff206d2aed7019a7d8389a2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.866@sha256:1b051eef395c2a895f717f82bd32fc9c9c852025dc7f512541de75cad7985195` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.866@sha256:8feaf32b918d10e1a700e1eaf86ab6a3ab82739108188be3fa2203f65c89c87a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.866@sha256:3ec720ec75b983c17a48f37e27c01a47255967d7d1387e3aa2790a533b106b55` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.866@sha256:b0d59f39ef6474e5c6987b0f09ee415e50b500800943d828e3493e02513d61af` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.866@sha256:b0d59f39ef6474e5c6987b0f09ee415e50b500800943d828e3493e02513d61af` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.866@sha256:815963508372966d7a5cefd534ec353491566e9785863712f0405bb12bf8ce41` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.866@sha256:b7401c033d227e825c02064a70c8651a3a60cd2b5881065ffe669fc9fe8e1cd0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.866.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.862

<!-- source-commit: 35c4c97bf1d708989adf68eee8b8c598a86c2112 version: 1.0.0-rc.862 -->
Published 2026-11-12. Archive SHA-256 `32d9f3d4b28d34fd28464256db3de2f1bc30e7a58112536c443e384c009f31ac`.

- Change: Staging promotion upgrades the Farmer connector to oan-helm's staging values (#279)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@35c4c97bf1d7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/35c4c97bf1d708989adf68eee8b8c598a86c2112)
- Changes since 1.0.0-rc.859: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d1b420dc667b17d74ea588d0e225fc7eac0757e8...35c4c97bf1d708989adf68eee8b8c598a86c2112

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.862@sha256:5e5a0ca4b9deeca3f1c58c93f7acf7b4c8efea4e863a95ab56790c5609a605c5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.862@sha256:c91570766c811357f536f2d799b05825d13b48ffcb8880edf6b57f992f341f92` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.862@sha256:71db82071059ed52c2eefd61530b979375e3a690320df4335054cde72b32b41a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.862@sha256:7ac442424c6e2a95de1f8991650ef73adc78fd6c623aa1c6e2fd6d2a8388db6b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.862@sha256:7ac442424c6e2a95de1f8991650ef73adc78fd6c623aa1c6e2fd6d2a8388db6b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.862@sha256:b924af00e2bcf53b8deeb0c9f7c97934364f1a298efc517e419d9cc8d0175733` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.862@sha256:bfac253bddb0779469e71dbda593163ae350701689854fbcc33968483c24969a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.862.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.859

<!-- source-commit: d1b420dc667b17d74ea588d0e225fc7eac0757e8 version: 1.0.0-rc.859 -->
Published 2026-11-12. Archive SHA-256 `03170ec106790f9c1c6bdc80b1cf15dc276bf6147d934424d8fca94e19c593e0`.

- Change: Staging Farmer moves to the qa.oanstaging.com scope (#273)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d1b420dc667b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d1b420dc667b17d74ea588d0e225fc7eac0757e8)
- Changes since 1.0.0-rc.856: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/83049b98b473162e9f8c50b400f990983d69a197...d1b420dc667b17d74ea588d0e225fc7eac0757e8

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.859@sha256:20c70a841acbef01209864229e63518b936c0dcb2b81dde7163c5336df38aae4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.859@sha256:a16ca1792974c11834e9a51930ae74221275be4f77093580f8cd0e16a9a3a14e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.859@sha256:6ab5af40ab7118b53a62f1c9429484d3f31843925e28e93b92485c1fc0a6c0da` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.859@sha256:1167186a26a72999f7a1a4d0af0856c5099ef436753023b605a865fb32414411` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.859@sha256:1167186a26a72999f7a1a4d0af0856c5099ef436753023b605a865fb32414411` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.859@sha256:3fdcada2dbf85948e4f101350bc2da05e52cca2f59c527c27077f955408bee03` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.859@sha256:fb6558c1c46a0dc2b3187204378207c412cbb4ded1a3f47c8f255bbdc960c695` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.859.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.856

<!-- source-commit: 83049b98b473162e9f8c50b400f990983d69a197 version: 1.0.0-rc.856 -->
Published 2026-11-11. Archive SHA-256 `0846c21bfe89d92453c72395fe0dd2f05587ac20fa37d71d70fb89ea301bc92c`.

- Change: Re-publish farmers whose first notice carried the TEMP- placeholder (#272)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@83049b98b473](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/83049b98b473162e9f8c50b400f990983d69a197)
- Changes since 1.0.0-rc.853: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fd9d33ce18fd3ff6cc2b0becac75304900839a55...83049b98b473162e9f8c50b400f990983d69a197

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.856@sha256:be712dc85c6db7a13abe3e0a94cfd504fb73168657f7dee1871bdfb684563e67` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.856@sha256:d874f25953b6ac2b2e3cad23fd8be7c51b3ff048155d260f4f8e2ec29106117c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.856@sha256:6954c34296f0fbd71fbd57f4897d45183001be33d45594341e5417d8d316009f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.856@sha256:d316886298b2cb82107c240293d948e1cc87c627e640d95931d1a3126454119b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.856@sha256:d316886298b2cb82107c240293d948e1cc87c627e640d95931d1a3126454119b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.856@sha256:9b1de2e604a38ecb95f0314b3ff2b4807980dd5720d06c11a443b8679f40292d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.856@sha256:692d81d2fae5aeba49f3a34f6897eb3982e9d7364e7f8a176d15ace9acd57a22` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.856.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.853

<!-- source-commit: fd9d33ce18fd3ff6cc2b0becac75304900839a55 version: 1.0.0-rc.853 -->
Published 2026-11-11. Archive SHA-256 `2d1b2c6d0cd7f8326184dcf423c4afeb5a03d06ef8403a24fe2a6c872990dac0`.

- Change: Sample loader: a failed head's members don't stop the load; no samples is SKIPPED (#269)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fd9d33ce18fd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fd9d33ce18fd3ff6cc2b0becac75304900839a55)
- Changes since 1.0.0-rc.850: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d...fd9d33ce18fd3ff6cc2b0becac75304900839a55

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.853@sha256:63de1bec53aae52f4a03785f4717f867fcacb0eae2d97e841821465d2672ce76` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.853@sha256:f56af7f2af1453413be76334c41e350583fbcfeaa99014d0d82f92597ce3b7d0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.853@sha256:032f10ac3686aff4a23fc0f51962e6c3eff958c3d511ae46aa7d5745529bb470` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.853@sha256:ff9ee7f10078c70ad15ba81a4419b9345dd5303d4ef78c8d99473711af12f438` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.853@sha256:ff9ee7f10078c70ad15ba81a4419b9345dd5303d4ef78c8d99473711af12f438` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.853@sha256:441b7f6af55323ce4c0a1dac315c3f7b583624ba7e1d2ba11eaf65f467f7242d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.853@sha256:85fe11ffbcb410e526cb98d76a142ea51e4cad6c64d70bf4eaf4373af0d971c6` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.853.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.850

<!-- source-commit: ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d version: 1.0.0-rc.850 -->
Published 2026-11-11. Archive SHA-256 `5060c69a31ce0507ea96baadffa893f976725c2db59bec9ae65e63bf74f55e0f`.

- Change: AWE callback registration follows the registry's HMAC Secret (#266)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ae21b3b8a4e2](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d)
- Changes since 1.0.0-rc.848: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/2681f31e6c2e77ed66e3143b622cc4c463ae6250...ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.850@sha256:0066dc0ca2f10220802b6744596a4fc4b715b00196bc38cbd00bfaf8b87ed662` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.850@sha256:004c945bb9257e0ad26bc4cced94beeddaf6a9ca0c6807b46507de174e10bab4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.850@sha256:69bad1168153b351985b645396decbf667bb52d09e4baefed2d80823f9c98d4c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.850@sha256:1eae5fe8570c0bfc3faeca710c8385c22a7d6d09e227ba7208f5e5e211c484d4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.850@sha256:1eae5fe8570c0bfc3faeca710c8385c22a7d6d09e227ba7208f5e5e211c484d4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.850@sha256:7f23374fa84fb82e77c26c8b762d470cd2469f17f19a3f5e503596d99e3dfa42` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.850@sha256:037fd8eb7269ffe1f3f1f4fc847526317794e67f10b401c5b23b45638108dea3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.850.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.848

<!-- source-commit: 2681f31e6c2e77ed66e3143b622cc4c463ae6250 version: 1.0.0-rc.848 -->
Published 2026-11-11. Archive SHA-256 `08ac61046aaa8b7e06f4e97eaf05f55db9693b59804d02eb934171d36a35d961`.

- Change: Sample loader: a failed load never fails the registry upgrade (#264)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@2681f31e6c2e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/2681f31e6c2e77ed66e3143b622cc4c463ae6250)
- Changes since 1.0.0-rc.846: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ac551813beb073b996f54cd51dcc18a9649ab567...2681f31e6c2e77ed66e3143b622cc4c463ae6250

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.848@sha256:170da3c35fc59d0bee124753921dd7af4ee885ce5b1252010e3360da6a1de3b9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.848@sha256:a0fb2010db56b80a35761b5c7d214f994d426e9e2db301a62a0cbbb378617183` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.848@sha256:9c053c75a4714b8480190d33b9d591a777c29a81b222cf6c8521359707c5ff7b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.848@sha256:6ff7a487a6911e94d9a88731eaf14a70fd7ebc3494ace9149b7bac7a9cd55910` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.848@sha256:6ff7a487a6911e94d9a88731eaf14a70fd7ebc3494ace9149b7bac7a9cd55910` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.848@sha256:2eff8c823d22663092f4f339112a97980ac5ee9dc658b53b895fe745c55d3dc8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.848@sha256:539c91bc3409064944c05e73413d60a0e7ceace59f8dbf25c47fd9f8c4ba4090` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.848.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.846

<!-- source-commit: ac551813beb073b996f54cd51dcc18a9649ab567 version: 1.0.0-rc.846 -->
Published 2026-11-11. Archive SHA-256 `ce24871277a8f8345144a40ebe804abfd7f3a681608cbebbdb3934c63c79830b`.

- Change: Run the sample loader as the chart's own hook Job with its settings (#262)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ac551813beb0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ac551813beb073b996f54cd51dcc18a9649ab567)
- Changes since 1.0.0-rc.844: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/72f2fa0903fe8c77601146d13509ac695ae6525f...ac551813beb073b996f54cd51dcc18a9649ab567

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.846@sha256:f108f7ac876be3f09fc1a9d9e05993e78c3aa581ff7f932c077c8d0e93dc2726` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.846@sha256:a0e047abc9b133e0c229789881de7e01b14a65215df1a7247c5d68881885c4a5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.846@sha256:3332a1e55243b719613963ea6a38d8dc12215d1cec7562a058aab6e4a9b5f082` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.846@sha256:4cd28e752d686f90160fac6925ad4f2b3dc2a68be7213826818fe7c94ebb5342` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.846@sha256:4cd28e752d686f90160fac6925ad4f2b3dc2a68be7213826818fe7c94ebb5342` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.846@sha256:20ef8a7811bca1d964b1f8bd51b0750a33f0fd3f0417c72b243dc9f630a0be78` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.846@sha256:9cb06ee7865fbd550f1ab44dba20a9d7127e084579ca7a92ad88bb157b49ac6c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.846.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.844

<!-- source-commit: 72f2fa0903fe8c77601146d13509ac695ae6525f version: 1.0.0-rc.844 -->
Published 2026-11-11. Archive SHA-256 `cc33c7ec32aab5e8644f82c4ad101971ffc131e8db07c68fc69379121b118afd`.

- Change: CI: on-demand agents: retry on agent loss, real Postgres readiness (#258)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@72f2fa0903fe](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/72f2fa0903fe8c77601146d13509ac695ae6525f)
- Changes since 1.0.0-rc.839: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/72f2fa0903fe8c77601146d13509ac695ae6525f...72f2fa0903fe8c77601146d13509ac695ae6525f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.844@sha256:bbfea215f2dcb82bcda88a947bdf143b2b1621c1fd3e0f14249012b15e9a35f6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.844@sha256:56d8927bbe723bfc949e8e2070712df5c267fe7325da98f899c750c4d9dae22d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.844@sha256:4933d57d99cb307f0e3d0b87f8d68029a2080765d8afe635e636f5daa0bc59d4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.844@sha256:0d93d0efb9042469ef60b30c57222a6e1badaf48f65b90ecdb70d52808f29092` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.844@sha256:0d93d0efb9042469ef60b30c57222a6e1badaf48f65b90ecdb70d52808f29092` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.844@sha256:493f92bfe9a20e9d92e02b928bc5528ed529371beda010b9c34f7964cdbcfec2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.844@sha256:1513cff530766ea658527912a337f798078c21932738175093b5cf4c34b40a89` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.844.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.839

<!-- source-commit: 72f2fa0903fe8c77601146d13509ac695ae6525f version: 1.0.0-rc.839 -->
Published 2026-11-11. Archive SHA-256 `a3706c94abfe3efa5d66bd18a7d7eaba614f2371a96b567099cc27e3dce681d4`.

- Change: CI: on-demand agents: retry on agent loss, real Postgres readiness (#258)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@72f2fa0903fe](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/72f2fa0903fe8c77601146d13509ac695ae6525f)
- Changes since 1.0.0-rc.838: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4...72f2fa0903fe8c77601146d13509ac695ae6525f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.839@sha256:bbfea215f2dcb82bcda88a947bdf143b2b1621c1fd3e0f14249012b15e9a35f6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.839@sha256:56d8927bbe723bfc949e8e2070712df5c267fe7325da98f899c750c4d9dae22d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.839@sha256:4933d57d99cb307f0e3d0b87f8d68029a2080765d8afe635e636f5daa0bc59d4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.839@sha256:0d93d0efb9042469ef60b30c57222a6e1badaf48f65b90ecdb70d52808f29092` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.839@sha256:0d93d0efb9042469ef60b30c57222a6e1badaf48f65b90ecdb70d52808f29092` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.839@sha256:493f92bfe9a20e9d92e02b928bc5528ed529371beda010b9c34f7964cdbcfec2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.839@sha256:1513cff530766ea658527912a337f798078c21932738175093b5cf4c34b40a89` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.839.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.838

<!-- source-commit: b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4 version: 1.0.0-rc.838 -->
Published 2026-11-10. Archive SHA-256 `ad961cc8974148d53d3b5b59a2e3fe94b30fda19ee3e2a64b6aaf684c6ae11fd`.

- Change: Add a load sample data option to the staging build (#253)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b46a215b6731](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4)
- Changes since 1.0.0-rc.836: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/303596597adba08315502216488bea9b136cc376...b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.838@sha256:85920aeed4529b9fcf630c67f6c3875f54a9ffdf29694edf8ec13869413a8e5e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.838@sha256:45b5b667331132a6e70c1c2bcb0928bf7039ba3b3e800572f7f7365b62e36ad8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.838@sha256:f699d8c7cc9014f9ff3817a77dff5fd8c0ab77489acdd8583dcddd98b3e45a0c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.838@sha256:2404f834d2bb51d4ca175a289b274c89a8fcddac481d52c3fcff400402967a0e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.838@sha256:2404f834d2bb51d4ca175a289b274c89a8fcddac481d52c3fcff400402967a0e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.838@sha256:a3337950770856e1c7bfa8edf8155652b3192dcd24539cf6ccd2989918ebdc9c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.838@sha256:40a4f98b1a8a097f68a559ae8d2647d080d0793b67f64878db3f79e1fcd945f9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.838.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.836

<!-- source-commit: 303596597adba08315502216488bea9b136cc376 version: 1.0.0-rc.836 -->
Published 2026-11-10. Archive SHA-256 `a6fa5b153f3cb793046e07be55adab595615df3a8531884a2b2c2cb5072583d4`.

- Change: Docs: use the .development New Dev hostnames (#251)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@303596597adb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/303596597adba08315502216488bea9b136cc376)
- Changes since 1.0.0-rc.813: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/90b2649a7b10d8ba6db48164fdb478f49fcc878b...303596597adba08315502216488bea9b136cc376

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.836@sha256:9150e30f52e4a7cc1c2111d93bb6bf82baec365303adc3246ea2b6920265e1ef` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.836@sha256:81dfb799dbe72c62d9d697b47ba5ad221467a5b650fefb6748071d35d3fac75e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.836@sha256:6e6fbca65d7484037fd3cd503d7de1470726e9da068b1e45501f925579c42bee` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.836@sha256:2aa5652e77c577cd89639c1ff588c0592aa25d1bb074c093d91a1271c4880824` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.836@sha256:2aa5652e77c577cd89639c1ff588c0592aa25d1bb074c093d91a1271c4880824` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.836@sha256:b042452d6e5062a011330469edf20289e4e58d5442303dc8f430334e18bca132` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.836@sha256:2967c5ec1d657b92f5e49e31ffaf3e19182135931554980d668a2ca13c506234` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.836.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-rc.813

<!-- source-commit: 90b2649a7b10d8ba6db48164fdb478f49fcc878b version: 1.0.0-rc.813 -->
Published 2026-11-05. Archive SHA-256 `e333c92ec12bdb5e6672af07b62bf4502dcd7163840e33f74ef0807a33d4d5ed`.

- Change: Merge pull request #228 from asmitonweb/promote-staging-automatically
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@90b2649a7b10](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/90b2649a7b10d8ba6db48164fdb478f49fcc878b)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1.0.0-rc.813@sha256:6092fc7a640a0074dac414584082eb608077a8aaeb7f2c30f3e8521a4dc83f14` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1.0.0-rc.813@sha256:cb47eea3ae977e5fd7b18ec5bb67c6ed96cfd275d4b6def7b709fce47d256351` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1.0.0-rc.813@sha256:c9aaecb15edc64432823824b7125593c3da020bb99afa7bc1719af98263e1b67` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.813@sha256:77c260d130c5bfc2e5cb36d41b29242f0b2dabc03aff7fe9dfff41287a4a9be0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1.0.0-rc.813@sha256:77c260d130c5bfc2e5cb36d41b29242f0b2dabc03aff7fe9dfff41287a4a9be0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1.0.0-rc.813@sha256:8529be9464b04716af761d40d5b0f70c1d6e1e1e142843ed11f68611f4e47de9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1.0.0-rc.813@sha256:4f5b5f2f3405ff6aaf4cf9761d106a06f683a39284f9e9624bf83c1dbeb09f5f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-farmer-registry-1.0.0-rc.813.tgz -n farmer --reset-values -f environments/staging/values/farmer.yaml --wait --timeout 15m
```

