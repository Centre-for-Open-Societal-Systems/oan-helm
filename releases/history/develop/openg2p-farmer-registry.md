# openg2p-farmer-registry: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.19-develop.244

<!-- source-commit: 096c806171607b69348394176b49026896bd3f28 version: 1.0.19-develop.244 -->
Published 2027-01-01. Archive SHA-256 `2365502d18e79552be4a58f3df4c3bf14c4262d9327edbc2468f1fcd8de93625`.

- Change: Repeat the staff screen build after a font download error (#632)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@096c80617160](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/096c806171607b69348394176b49026896bd3f28)
- Changes since 1.0.19-develop.243: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/096c806171607b69348394176b49026896bd3f28...096c806171607b69348394176b49026896bd3f28

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.244@sha256:76022febedfd6cba8b92c3c3dfa6f50c10fef86c44d73c560801b74d35f4f458` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.244@sha256:15b0aa72fa67310fd2672d4d7b781827b2bebceaea8b8e2df383617f3229b809` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.244@sha256:82e3abbec31aefcbcfbd219348bfbef56e7b0057b015d103f72ea8ce76987542` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.244@sha256:4a41220c940456e500741387df2011ab0d081c6db7c9d98d06d16f48c9a2797a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.244@sha256:4a41220c940456e500741387df2011ab0d081c6db7c9d98d06d16f48c9a2797a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.244@sha256:e50aee46be2d1c5a3fee41999408a3b6edcd5e89d4323c6c3c751b7ef184f62b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.244@sha256:000514cb2454e8174074b6186ffa03ff39a48f512add7767ac643c43bf962927` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.244.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.243

<!-- source-commit: 096c806171607b69348394176b49026896bd3f28 version: 1.0.19-develop.243 -->
Published 2027-01-01. Archive SHA-256 `6ed8f20abeef17f7e509086499f1c9514a843e48bc1dae604b74160e1d330804`.

- Change: Repeat the staff screen build after a font download error (#632)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@096c80617160](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/096c806171607b69348394176b49026896bd3f28)
- Changes since 1.0.19-develop.242: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/5f5c7446e472a19ff514c60d56b3370ccc0b955a...096c806171607b69348394176b49026896bd3f28

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.243@sha256:5fb46253a104d5881e9781c5afecc50ba8278bf8c46d64a2c8647a657c9992ee` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.243@sha256:063be6061da460d367c50a7c375f0a9383c2425273dd785c94805e6f1b75cfb2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.243@sha256:770559edef52dffbfb2399c262adede7dcea9c541001330cd4d5382dded5b6d4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.243@sha256:49ca64098b3ea86ecd8a34bfee902c0765dc50f55b91e24e43d8c14222382f9a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.243@sha256:49ca64098b3ea86ecd8a34bfee902c0765dc50f55b91e24e43d8c14222382f9a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.243@sha256:8b2832c0bd746b0691da86642fcd0daa5ece7b248104a7f41fdda2e257856d89` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.243@sha256:5707d04e5928013586e282c4be49a310a05b0af520550ac5e0619d274a9690eb` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.243.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.242

<!-- source-commit: 5f5c7446e472a19ff514c60d56b3370ccc0b955a version: 1.0.19-develop.242 -->
Published 2027-01-01. Archive SHA-256 `3d3c5db0cdcb1d5c9aea8753e6c5c76b616a981b257c54ff1b13d05c962efcd8`.

- Change: Clear the applied New Dev image changes (#629)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@5f5c7446e472](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/5f5c7446e472a19ff514c60d56b3370ccc0b955a)
- Changes since 1.0.19-develop.241: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/71a9209a6e514253f87d217a0d17a7bfb8a0cf25...5f5c7446e472a19ff514c60d56b3370ccc0b955a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.242@sha256:06efbf46ed4d324619f0920763039f8f1e22f1adaf05ec523d7857953ea4ab07` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.242@sha256:caa30b35e352c29c9df4561db38d588c556d0fb21cb5dee83c5601d8ea176a12` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.242@sha256:d167e1125620f27e7d3a298c5ed768017fb1f82477fdea8f37bd4daed3a1ce35` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.242@sha256:5e53d8276366affcfcfabbc74b95ae46454d3c7ca299554158ee9a73bbfe2e7d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.242@sha256:5e53d8276366affcfcfabbc74b95ae46454d3c7ca299554158ee9a73bbfe2e7d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.242@sha256:9fa87982a5ea4c5addc730c6bb383371b2f9010b3b22e6a701648502d9baf828` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.242@sha256:e7dcad1eae3547c7724080883c013491fa9d6aacb75f37503a76988dc69206b2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.242.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.241

<!-- source-commit: 71a9209a6e514253f87d217a0d17a7bfb8a0cf25 version: 1.0.19-develop.241 -->
Published 2027-01-01. Archive SHA-256 `eed02db05142ee7f83c125768beeb4a037ee3938f9130e65a7ce7212623001cd`.

- Change: Fix the helper images of the chart to an exact version (#627)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@71a9209a6e51](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/71a9209a6e514253f87d217a0d17a7bfb8a0cf25)
- Changes since 1.0.19-develop.240: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/832a9704be13f7e5282ab50d38a8374cb8492e27...71a9209a6e514253f87d217a0d17a7bfb8a0cf25

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.241@sha256:83ba3817eac983e7c0bb1bb06c89776c34371a2b57c80f8be311a77fad7254e3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.241@sha256:39a2b2da8e95cbfb5512959891f6f00800e78b13b98b7db9b0c70198b24bdbfe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.241@sha256:3e128480bf96091dcf20d064b93ef7d18243f8c52e6bb88e17e81d9def732cb8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.241@sha256:09f4a3dfda57b337c823538a36c01dabd07fca889280ca3f66113686612840d3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.241@sha256:09f4a3dfda57b337c823538a36c01dabd07fca889280ca3f66113686612840d3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.241@sha256:5ce580b0f5213260b2bf18636e5c0c98f8f1125cf40a86a36495f4f520221b81` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.241@sha256:5a16386974ff33994ca4e12b8a215c2dd022619290423ad7ab012f2d96fa7a72` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.241.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.240

<!-- source-commit: 832a9704be13f7e5282ab50d38a8374cb8492e27 version: 1.0.19-develop.240 -->
Published 2027-01-01. Archive SHA-256 `abd32d0ce9b5e553054f9d1c7b5ee811c8e838efcd7bb1551d9a2a7d90d5e982`.

- Change: Send the Docker Hub token only to Docker Hub in the platform version check (#625)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@832a9704be13](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/832a9704be13f7e5282ab50d38a8374cb8492e27)
- Changes since 1.0.19-develop.239: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ab82cb596954a7c53aa00a448496f18d645acd71...832a9704be13f7e5282ab50d38a8374cb8492e27

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.240@sha256:d6a1442d197be7793eebcd26bee4d9e9e6ddba0b079b1efef58e7cf5d1508f00` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.240@sha256:38288af6aa9ca623fe7995af5404aad3195dd537ddc63c8bddf0c63c6d0f6412` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.240@sha256:e49b56872ab0a3400a6228b597cbe3eb806f430cf00773e0fd28fd0cf9295690` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.240@sha256:4374e1ce0133aacbd931ce11b3db5b923ebc98098fb940955fcaf6b5acafb0b4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.240@sha256:4374e1ce0133aacbd931ce11b3db5b923ebc98098fb940955fcaf6b5acafb0b4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.240@sha256:d41f78f45edc1a444e89e868f8cc06011da2047dab6428e24fe6cf26a7f16558` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.240@sha256:9ddb69be6c2a88e450d1db16ee93839515848e577b42a6b083e2dfb3eded8a6c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.240.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.239

<!-- source-commit: ab82cb596954a7c53aa00a448496f18d645acd71 version: 1.0.19-develop.239 -->
Published 2027-01-01. Archive SHA-256 `d201215e700a70c36fe5907d2d6ad367ad7a9720da63e8dfa7dc6af82caf019d`.

- Change: Give the NRLAIS integration its own package (#623)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ab82cb596954](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ab82cb596954a7c53aa00a448496f18d645acd71)
- Changes since 1.0.19-develop.238: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d49727e37f9e63bcbe55aab26e37480bb7cd5bfd...ab82cb596954a7c53aa00a448496f18d645acd71

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.239@sha256:f992ef0f2542c1d2f6f462a5a6879274ec4c9d7048aecb1c4f63d4d7c0e6ba33` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.239@sha256:3d48e28996608601ecd6d7cdabed9f64baf291912e182ec187ab2f002c9fb8c0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.239@sha256:ba2de17ff7770fb84a9dfc8ea0005637a9266c02afd49fce068926fc13b73cc7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.239@sha256:fa9449df1868cc98bb7930898611c2ecfb2804158b752dfbbf22e8e25aca3e15` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.239@sha256:fa9449df1868cc98bb7930898611c2ecfb2804158b752dfbbf22e8e25aca3e15` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.239@sha256:7a573a44e5e83f81f76eab84a05261912c76f0ad707689a77a0c535c8938d42a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.239@sha256:9377f6cb7370129ac3fb439b487e934d23a488d7155e450812570987c2884a31` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.239.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.238

<!-- source-commit: d49727e37f9e63bcbe55aab26e37480bb7cd5bfd version: 1.0.19-develop.238 -->
Published 2026-12-31. Archive SHA-256 `2d01326e2c54fbc43066e4bce722e2e109d87e3b7a68dc84006286ac91e02b29`.

- Change: Keep idle connections to the staff and partner APIs open (#622)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d49727e37f9e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d49727e37f9e63bcbe55aab26e37480bb7cd5bfd)
- Changes since 1.0.19-develop.237: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bbcc547a1654c50de7c6d99a38c2e8822d060fbe...d49727e37f9e63bcbe55aab26e37480bb7cd5bfd

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.238@sha256:8f5ad06f362ecc5c93a258f8c0bb4e8fe802b529983d973c00e872d95b52ca34` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.238@sha256:b48f0f9e5bd74321f92d006b92cdca07a12fcda3d50f9fef33b33423a61ebb59` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.238@sha256:0989803b6391f5fc806c60cf3c6b88218101ab5072e746f9f52be5cc9243848a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.238@sha256:2c0c5f11714a544843cea1156bf5638fd77a810f19074ece24bb33dc21d736a9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.238@sha256:2c0c5f11714a544843cea1156bf5638fd77a810f19074ece24bb33dc21d736a9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.238@sha256:654ed1b4c75daa52be59843f5f7c183bd048531d8ef31ef7c48dad576851facd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.238@sha256:7508967b069e70dba5d962e52c5408d2b644febf33b52b9207fed516407f88bc` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.238.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.19-develop.237

<!-- source-commit: bbcc547a1654c50de7c6d99a38c2e8822d060fbe version: 1.0.19-develop.237 -->
Published 2026-12-31. Archive SHA-256 `5e32cf28776e9f657c88d8c189f722ec056dbd79b0003b6a4336f0661087f612`.

- Change: Raise the version on develop after a promotion to staging (#621)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bbcc547a1654](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bbcc547a1654c50de7c6d99a38c2e8822d060fbe)
- Changes since 1.0.18-develop.235: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a8ee8bdb03154198a3d3bf9a5e455f39dc3f1534...bbcc547a1654c50de7c6d99a38c2e8822d060fbe

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.237@sha256:ff04cdbeb80e47ad117d0d6c76299c45bccbc8afeba83b72f51761dfad4290fe` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.19-develop.237@sha256:4c4c9e0b80318661585704e99778bd1ff8c505c87b034b8b27d6d8343c07a9d6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.19-develop.237@sha256:905cc35cf2621dedac85750af9973a26efb96969563a37da0b6acce6fb6a54d2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.237@sha256:b177b8649bc619990002ae7619ee2bdc6889d993a5212ee630d94ba89333938b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.19-develop.237@sha256:b177b8649bc619990002ae7619ee2bdc6889d993a5212ee630d94ba89333938b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.19-develop.237@sha256:60d64332207f234eb6c1f135fb1f0f87d2c9562c588531388847ac98fee15e6c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.237@sha256:3379403a0a22eb3dd8376f460315250a7ae6a1981f001cf28743cf1311939c99` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.19-develop.237.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.235

<!-- source-commit: a8ee8bdb03154198a3d3bf9a5e455f39dc3f1534 version: 1.0.18-develop.235 -->
Published 2026-12-31. Archive SHA-256 `b03c1e1916b4e169d02926f372b512b289d82c535596d2feb1e37c786a7214da`.

- Change: Let the deployment change the worker's connection setting to 0 (#619)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a8ee8bdb0315](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a8ee8bdb03154198a3d3bf9a5e455f39dc3f1534)
- Changes since 1.0.18-develop.232: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6ee10827c2a603ca4f67cf0786aa5b7e0ba2bb38...a8ee8bdb03154198a3d3bf9a5e455f39dc3f1534

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.235@sha256:0c39618570b69e4ffd0308351d63c5a2ae46126df1134d768f82040e026d2fe6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.235@sha256:f33bea9c84bbda8138be1793f95ef22527f27d7cf15bb5f721b5a53caa0902c3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.235@sha256:cb4a4710d85625e8afeb606c430a4c05cd9bdfedb684f8e8f87043a8f673cb14` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.235@sha256:733d697188a6ebbdcb7700a3c6b482f70097a06d0261fc6347a447f3ac25839c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.235@sha256:733d697188a6ebbdcb7700a3c6b482f70097a06d0261fc6347a447f3ac25839c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.235@sha256:ad74a001a3f6a0dd7cbd8ed8773d10ca486b778e0a20116fecd71fbbe9e943d8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.235@sha256:feb624cfc35d3aa2f52bbdd777e60e7aee774289047e185f3bf920384b8c1a5e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.235.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.232

<!-- source-commit: 6ee10827c2a603ca4f67cf0786aa5b7e0ba2bb38 version: 1.0.18-develop.232 -->
Published 2026-12-30. Archive SHA-256 `94d7f9c24ef86355feaf42af74ef9e3299dde753242fe42877b84f7ce5a23617`.

- Change: Keep the date rules with the newer widget package (#616)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6ee10827c2a6](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6ee10827c2a603ca4f67cf0786aa5b7e0ba2bb38)
- Changes since 1.0.18-develop.231: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3ff8faa00f4609a69cfbb57723eb1010a8a18d5b...6ee10827c2a603ca4f67cf0786aa5b7e0ba2bb38

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.232@sha256:baee96b3a88db70a5e214211cdba205f23260bd5ac5828951603131f3052ec04` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.232@sha256:39cde22591e84168b10e565c57f335e7b327aa51340dbf69e00764c38f2de3c9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.232@sha256:ea6c475b7b452dba9fa8fe0d2ddafa9cff8a9e0bd8bbad74685d6fb3a8747646` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.232@sha256:c3db0e52c529b8235ce7953509f03f1a8ddb1a30377f9f587107b2e2c893ff07` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.232@sha256:c3db0e52c529b8235ce7953509f03f1a8ddb1a30377f9f587107b2e2c893ff07` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.232@sha256:87497f2a19491955fb270df264833006f17ff1c9b97cd5be60e00a58d72dcad7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.232@sha256:be33273cbe7a623b7a89c1a4469783b0b6a642c8ed3268b6779435504e40af6b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.232.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.231

<!-- source-commit: 3ff8faa00f4609a69cfbb57723eb1010a8a18d5b version: 1.0.18-develop.231 -->
Published 2026-12-30. Archive SHA-256 `0a62f6e9dec8a3a7c833a8d0bf662054cc0bb7c1266454ff32c03fc889661fb4`.

- Change: Say in plain words why an imported row is refused (#614)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3ff8faa00f46](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3ff8faa00f4609a69cfbb57723eb1010a8a18d5b)
- Changes since 1.0.18-develop.230: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bac293306edd0c71fdcfb169f20f93951481feab...3ff8faa00f4609a69cfbb57723eb1010a8a18d5b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.231@sha256:974a7aaca8f21b1c79997ce9ae55fedbb224a089155106258a5f38f7c875f68b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.231@sha256:176be67f5dd2234719b5c18bb17dba51c80aa208f56e326ab33b70cbdc4e2a7d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.231@sha256:067ad38fea36b6a68bda086ff708c7c5e9dc5cbcf5ddcaca2883db27c7279bec` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.231@sha256:b5f94d1a1fb84f7685da8a0581fbe68b9542f787fddc9005a040b5a8ec70adc0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.231@sha256:b5f94d1a1fb84f7685da8a0581fbe68b9542f787fddc9005a040b5a8ec70adc0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.231@sha256:61bbf101fbeab586616f33d3db50d1cdb115c0fc07ba5f5f3e63b377a2a4a7fa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.231@sha256:7b7522196e0efac9147c79b272c45dc83563a7fdda4b49a39f9301797d6f3925` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.231.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.230

<!-- source-commit: bac293306edd0c71fdcfb169f20f93951481feab version: 1.0.18-develop.230 -->
Published 2026-12-30. Archive SHA-256 `6ae202d73b65c799d9939a49c09e9c07055a8283fe11594710990d938923ef41`.

- Change: Keep every key of a date typed after the date message (#612)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bac293306edd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bac293306edd0c71fdcfb169f20f93951481feab)
- Changes since 1.0.18-develop.229: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c1a733aaa3da2b604bbb252e5b9e97d9bf380e7e...bac293306edd0c71fdcfb169f20f93951481feab

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.230@sha256:c0a4226f986c1e49ff6acb94493eb2d653cac43896ef9ed388f6259742799b22` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.230@sha256:8db5b2b6193432d3c8804557cc47bdef1e939e86c54e2b645fd245cdbee12b0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.230@sha256:e88be10a36009c140d991e1e14d4a1b94b5f002e438355649fc0ba8e0971aaba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.230@sha256:8dfd1f3174576dad874654390712e0e49463452e5c6db47ba7271b549241363c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.230@sha256:8dfd1f3174576dad874654390712e0e49463452e5c6db47ba7271b549241363c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.230@sha256:c3b24e76ae448fcf2fbeb34562b11ba45b236e92127d16c1666f41ed96e6e110` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.230@sha256:a078a85b1cf53c7c01029ccbcb648652f0aadc81338dcdfe699a159be7422a3c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.230.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.229

<!-- source-commit: c1a733aaa3da2b604bbb252e5b9e97d9bf380e7e version: 1.0.18-develop.229 -->
Published 2026-12-30. Archive SHA-256 `5c1684058a8418d72cd94c150b8e936a1f90e56f53a0701e31c5c157671fee12`.

- Change: Align livestock Ethiopian date label (#613)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c1a733aaa3da](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c1a733aaa3da2b604bbb252e5b9e97d9bf380e7e)
- Changes since 1.0.18-develop.228: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b945972ffcaee5a248ee176a50fa4a227ade5cdc...c1a733aaa3da2b604bbb252e5b9e97d9bf380e7e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.229@sha256:c18776f7667099a95e00a2d9f98e0ba6a36d0c3c1d9316d7b55284e29d52f328` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.229@sha256:0213dba6e504dbfcd2c46327421a0f5052b5865c6d6f3e206846ac391aa31c7c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.229@sha256:838b3e055d69f4b078b587a38bc0e27a2697623fd4f42e39622f59f3c4228e12` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.229@sha256:8c1def7cfba65250c88fec8af8d143373f0df203402e7849fd80d4198b5eb617` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.229@sha256:8c1def7cfba65250c88fec8af8d143373f0df203402e7849fd80d4198b5eb617` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.229@sha256:e59afad6cae54bd74da9e515e4db5ae10b4a9155e58018c9c85d1d5d01f7d0c1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.229@sha256:4b1aa82a76d87a829fd5dd53834e8a70538f0298d106d676fca39432342f14df` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.229.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.228

<!-- source-commit: b945972ffcaee5a248ee176a50fa4a227ade5cdc version: 1.0.18-develop.228 -->
Published 2026-12-30. Archive SHA-256 `088c13d0afdeac60eae928c964c745e8dc36c05adf7e9dc8919e2e44066586b5`.

- Change: Show the date message when Save is clicked from the box (#610)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b945972ffcae](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b945972ffcaee5a248ee176a50fa4a227ade5cdc)
- Changes since 1.0.18-develop.227: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4430a57c786e17649645e9e4d2b5321ef0a56bb1...b945972ffcaee5a248ee176a50fa4a227ade5cdc

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.228@sha256:5c315ec153eaeb0eb829282bdf22c44f78d08c7da24b7cfe84f85ed7b213e7a8` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.228@sha256:2144c5ecf2f895cee8025b4b2c1938ea7727eca01c55603fe57edc5368865134` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.228@sha256:3a2ca632a00aaa4940275ed745224b482918631475949933421ae90f02d90f3f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.228@sha256:2087c6a3455b27bc431d4ee230a439374a418c24ddd7f21fdba7476b35e4dddf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.228@sha256:2087c6a3455b27bc431d4ee230a439374a418c24ddd7f21fdba7476b35e4dddf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.228@sha256:b4f16b6b336c252bf9cd14bbbc1ed9566b1831ba564f9225bc5c347d5c30437c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.228@sha256:67e04e529f8fd161feb00a7cb874ce70a0622203ef99a19f98d84b924cea740b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.228.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.18-develop.227

<!-- source-commit: 4430a57c786e17649645e9e4d2b5321ef0a56bb1 version: 1.0.18-develop.227 -->
Published 2026-12-30. Archive SHA-256 `bda0adab4a3e1b9197677e89a805d07447675e1b79a9a7e0782f5e11f3a06836`.

- Change: chore: bump release version to 1.0.18
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4430a57c786e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4430a57c786e17649645e9e4d2b5321ef0a56bb1)
- Changes since 1.0.17-develop.226: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/77f7cbaf1831879e906510f10b25c315c46b2f0d...4430a57c786e17649645e9e4d2b5321ef0a56bb1

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.227@sha256:4df3e8acfa5c5488aa5e215d4274f0676e9c24fe157fc4d175113100742df36f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.18-develop.227@sha256:b0b0846db93d4788aafa431b34a746a7ba03ea930ac98c6fcca81393407bdeee` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.18-develop.227@sha256:034f9af8b1fc462aad1ef70caac011131404081b4196834ccda7ecb20fccb657` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.227@sha256:e1fb73ec4a4e9a6402119ed15da87df60ff863cfa9fec0eedeb52d791fb9c38d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.18-develop.227@sha256:e1fb73ec4a4e9a6402119ed15da87df60ff863cfa9fec0eedeb52d791fb9c38d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.18-develop.227@sha256:b9917a339996b2d1ee34577c3388cd3330dae1704162070fa13405dd7a16f47d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.227@sha256:c263c4a882295b38cd64bfeed1e041087f1a91dd2a083295a5e37b75557cbaa0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.18-develop.227.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.226

<!-- source-commit: 77f7cbaf1831879e906510f10b25c315c46b2f0d version: 1.0.17-develop.226 -->
Published 2026-12-30. Archive SHA-256 `100c98462e638fa498cf9022776b1d5ea5e30fdfc86544969fb5878c07b41d1a`.

- Change: Say that an empty land kebele is required (#608)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@77f7cbaf1831](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/77f7cbaf1831879e906510f10b25c315c46b2f0d)
- Changes since 1.0.17-develop.225: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b717868f302c481ba50b136c432250b2d0a2be87...77f7cbaf1831879e906510f10b25c315c46b2f0d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.226@sha256:22ae2e0819fc18fa80fc036d67f8d98e843c682761b348d7e4a0dcd802e3aaf7` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.226@sha256:9ee1272691422b5fa74c059714d26c6551ecc3aeab35bac94bcf3d1d749d27ff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.226@sha256:dea93ced390dcb8509450be797c563b34d29dbcb51fb335519aa7dd09117a0ce` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.226@sha256:07057c7ffeddf17926d449c0966defde850a58c43d6100abd1e585cb7110c1e7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.226@sha256:07057c7ffeddf17926d449c0966defde850a58c43d6100abd1e585cb7110c1e7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.226@sha256:2528df00906008bf31b8170feda313889c1bd50a9c32ba966501c951058226ee` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.226@sha256:46aca76b2436e0a02808ca5c3b54dacd195535129c31c1cc6f500d4140427309` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.226.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.225

<!-- source-commit: b717868f302c481ba50b136c432250b2d0a2be87 version: 1.0.17-develop.225 -->
Published 2026-12-30. Archive SHA-256 `a6886b1dc97c2432e4dfdee31311153fe7ee015161c32d83826e7534c27ed80e`.

- Change: Keep the second click after a half typed date in an empty field (#606)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b717868f302c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b717868f302c481ba50b136c432250b2d0a2be87)
- Changes since 1.0.17-develop.222: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/930a2d46180ec625b4bae0dd805f2dd0b118ee0c...b717868f302c481ba50b136c432250b2d0a2be87

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.225@sha256:47d8adf61910857248495f5660b6140277d0a795aa3096c2ba13962e516ffa0c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.225@sha256:488c2e8331cc524d95290d4a6d879eceaf80e0e5467a2e7f561760c96b76969d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.225@sha256:a3f7888b3b412cdba64b4ea2687223bf98c34a7f590b1069a66e8657a2a7ff60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.225@sha256:e78bb9c63727d3854cb2957e9cc754ae095412a68ec240bbfa03f346aab69611` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.225@sha256:e78bb9c63727d3854cb2957e9cc754ae095412a68ec240bbfa03f346aab69611` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.225@sha256:93ec3c98edb2cfc53df119843914434a4ce8577b5fed1a27b15788ed2c2517dc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.225@sha256:9a64244d468daa8aa9df0b0e999abd6cff37b1d5180bb0af633df578c8c41ea7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.225.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.222

<!-- source-commit: 930a2d46180ec625b4bae0dd805f2dd0b118ee0c version: 1.0.17-develop.222 -->
Published 2026-12-30. Archive SHA-256 `ca0e4ea519f675fdadc3763a659de86a2a51b79401d79bf99fe2501504bccaef`.

- Change: Dates: never save a mixture of a stored and an unfinished date (#605)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@930a2d46180e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/930a2d46180ec625b4bae0dd805f2dd0b118ee0c)
- Changes since 1.0.17-develop.221: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4e822603c9fb48adb508029c7f2d70801d49fbe2...930a2d46180ec625b4bae0dd805f2dd0b118ee0c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.222@sha256:81509646664ab1369b77d1c4e9f7c118ed071fa5d20ce1427c046531f9cf101f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.222@sha256:a76aa3a6c7f9691d965be8de0a1420fdd8bd77e8fc35009ed07a506dc1558e14` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.222@sha256:952846be9edf7a20f78f079b53aa405d14683620bb32328a9029321f62965333` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.222@sha256:dbef461b43311f42383aa641d68345a73e8105de1af184dbd7029e712a29cbd0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.222@sha256:dbef461b43311f42383aa641d68345a73e8105de1af184dbd7029e712a29cbd0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.222@sha256:9ca642bf310fecf7a61dc56c974fdc00dfd96da55986761ccd609b2ec036571f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.222@sha256:dba9a7255b96c99f3ef6553ec29ae5ef2e0488e0f99a17879c9ff2b4a29fe873` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.222.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.221

<!-- source-commit: 4e822603c9fb48adb508029c7f2d70801d49fbe2 version: 1.0.17-develop.221 -->
Published 2026-12-30. Archive SHA-256 `6cff404485de6063c2b017f7600b78d25df4501a376d340c045ee1820ba0bdcf`.

- Change: Farmer file import: a column for every required answer and the kebele of the land (#603)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4e822603c9fb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4e822603c9fb48adb508029c7f2d70801d49fbe2)
- Changes since 1.0.17-develop.219: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bfcbf1e39b00e0dc6b527212d6735842019f5490...4e822603c9fb48adb508029c7f2d70801d49fbe2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.221@sha256:6ee74e81e156683f728491bde6f1b3ab8517ec8b4ff9be82f248e8972079cdfb` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.221@sha256:8bf830c1f6cb14f77885588e3c47bba241707aabb50c259a6f31c8d996d92cfa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.221@sha256:0ac4189b2f454fab69c2c4be30bd349aec13c1d3630dcd0906464ed7cd9ea351` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.221@sha256:b0e7ee61d4eb4dc1a60b72717597206e318780a55bf064b046abf3b624ba7290` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.221@sha256:b0e7ee61d4eb4dc1a60b72717597206e318780a55bf064b046abf3b624ba7290` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.221@sha256:475ff479d7904a1e989f76eac6d14e71756d27f0e11556984bfb2fdc74a02922` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.221@sha256:38adcedc69ae5d039eec764e1b439e5892a5b9cb37519fe7f145b745c087ddc5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.221.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.219

<!-- source-commit: bfcbf1e39b00e0dc6b527212d6735842019f5490 version: 1.0.17-develop.219 -->
Published 2026-12-30. Archive SHA-256 `a7d44e48c1520ab4d0d57d4d036c5bc1e5da44601a597d6242c152977518a76b`.

- Change: Dates: keep the typed year, and one message for a date outside the range (#602)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bfcbf1e39b00](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bfcbf1e39b00e0dc6b527212d6735842019f5490)
- Changes since 1.0.17-develop.216: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d8e616b41b420104440cb7413a10c3e414231fd5...bfcbf1e39b00e0dc6b527212d6735842019f5490

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.219@sha256:401b08e11f1d0c985eff5548e8fc913c4b2b33782683e1454ad1dfe27f2cdd0b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.219@sha256:66c8b1f99b634569e0f024021e62510893c496e09c49ac360433516492bd66e9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.219@sha256:360d2feec42d5a6568f7534be2773230a1ba3d830a0a70815aa724c99f20a70e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.219@sha256:6b2d6c6012158e963d7f5c6c74e346f24274305f439b5f1d535c7136bfe8c247` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.219@sha256:6b2d6c6012158e963d7f5c6c74e346f24274305f439b5f1d535c7136bfe8c247` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.219@sha256:cd170110c6632a2c903def3f2045429425f77caff9cc19db3eff944406588035` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.219@sha256:8d8b578c3048a9a2c0bb7a49086422754a0dfb6c5dee9af2f5a5786389108053` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.219.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.216

<!-- source-commit: d8e616b41b420104440cb7413a10c3e414231fd5 version: 1.0.17-develop.216 -->
Published 2026-12-30. Archive SHA-256 `337aef726407c50b346fa6aeeaafcc458e093a4f15aade40a1aed50aa6ab19f7`.

- Change: Merge pull request #601 from simretyibeltal-commits/develop
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d8e616b41b42](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d8e616b41b420104440cb7413a10c3e414231fd5)
- Changes since 1.0.17-develop.215: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8ad54f708bb68704c545816c2674b5f947ba5c81...d8e616b41b420104440cb7413a10c3e414231fd5

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.216@sha256:7e21d3ee8ab207bcb2e73c7f2ce988472e27dded01db49ae14f45933b2ddfdbf` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.216@sha256:9e323248bf8aa4b0d7d94f8a47c620b9ef5aae83b087df7c069166dd6902b8f9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.216@sha256:f17d864be704bdf380791b5054eb4d4d24d62b19046e4bab234566013d5d8894` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.216@sha256:53a391e1d66a1e429e00a6bd448c7dc72062462fb143717c687e84da648f3b86` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.216@sha256:53a391e1d66a1e429e00a6bd448c7dc72062462fb143717c687e84da648f3b86` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.216@sha256:9c3622dcce5c6f3648d6b4fba6f7cb9f79d1a698e2f06ae0dbbc03cc2ea55f67` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.216@sha256:1c1ec904764b83f4b9409b7772883a9fbaafcfddcd07b0b67be85e180cee3f05` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.216.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.215

<!-- source-commit: 8ad54f708bb68704c545816c2674b5f947ba5c81 version: 1.0.17-develop.215 -->
Published 2026-12-30. Archive SHA-256 `fc99a93c9835c8f65ed663914919b2adfdd4c5e274129a0db041d980226956a5`.

- Change: File import: name the section by its label in the missing information message (#600)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8ad54f708bb6](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8ad54f708bb68704c545816c2674b5f947ba5c81)
- Changes since 1.0.17-develop.214: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f750bd953d893d68e3fae6c410eca8876574beef...8ad54f708bb68704c545816c2674b5f947ba5c81

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.215@sha256:61c7b322bd991fa860c315eb857741e83725b3dc87bd22a43f2dbc08fa995ef7` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.215@sha256:9747887a50e07e5bf1bd4f74202a3473482e9961b3d310da30ecdee7b2047efd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.215@sha256:c86a94ea51912341da15ef08f465dd3d67d616a6cf4b776ace3c2756ada1fa72` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.215@sha256:30b1c46bc2445890a9903dc0e26c7a9051b0bf48c068a850d2f49f24b69b26dc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.215@sha256:30b1c46bc2445890a9903dc0e26c7a9051b0bf48c068a850d2f49f24b69b26dc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.215@sha256:e88d5149357871dac067838be132a8f5a6a1f116c69b4f2799b3a6e90507b512` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.215@sha256:f45a1f38d20d19ec7f92c3c8df8eebd303bc91df67ad25bdfc1afe21a384a25e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.215.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.17-develop.214

<!-- source-commit: f750bd953d893d68e3fae6c410eca8876574beef version: 1.0.17-develop.214 -->
Published 2026-12-29. Archive SHA-256 `107c9b3dacbe0470267f0322bcbe5ebc5aeaa19aaf42d6dc0a881ff4587bc4d5`.

- Change: chore: bump release version to 1.0.17
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f750bd953d89](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f750bd953d893d68e3fae6c410eca8876574beef)
- Changes since 1.0.16-develop.213: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/5ee0e4b42548b420e65588832f00ef5c55c10881...f750bd953d893d68e3fae6c410eca8876574beef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.214@sha256:b0b30d456876f7de7642608bf3eaa2432aa2c035622b9c8ec19e5dcb4c415ac9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.17-develop.214@sha256:8980aac801c409a4e64caaadabe86e9a86d06e098665e2bb2b24c225dba5c271` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.17-develop.214@sha256:c59837c77af746ee4ee84d1bbf664ca1b0cc1596c16779db0f7e1404812ceb9b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.214@sha256:1ecd7193d59cc008ff4903db5ce7377cb1f41f53d6240ef3638d7b5f9ed5f1d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.17-develop.214@sha256:1ecd7193d59cc008ff4903db5ce7377cb1f41f53d6240ef3638d7b5f9ed5f1d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.17-develop.214@sha256:9a16e6de3d65b5b934810ba9ea401f71b97b86dc9ab1bfca40d3c82a0311058e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.214@sha256:a16f1d93793704b9a7c74bca2d9f9fc281257b16ff876a7bc4a486f2b27f0183` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.17-develop.214.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.213

<!-- source-commit: 5ee0e4b42548b420e65588832f00ef5c55c10881 version: 1.0.16-develop.213 -->
Published 2026-12-29. Archive SHA-256 `577e3c091199ea24a8434ba552a7ae118ec41eb14985a455b1fc12327015ea9f`.

- Change: Send only sections the farmer form has from the file import (#595)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@5ee0e4b42548](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/5ee0e4b42548b420e65588832f00ef5c55c10881)
- Changes since 1.0.16-develop.212: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6e5e0b199cb31aaf60397b21428c023a21fe6759...5ee0e4b42548b420e65588832f00ef5c55c10881

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.213@sha256:d37cea2ab6bb851d5b9410ea0cfbdfc56fd1d7954fda6acdbbfada7714e5a918` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.213@sha256:681f7bbc8f9bb3da777d49f4c0a3a533ce3c5b278a669609cfb856d2266d6305` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.213@sha256:87497c7c110087a425def5e27a7132cf379873c380c43c3a53b47424ad225366` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.213@sha256:991df90595dd3408afbf1dd8574b113472b1dde05293ef6d3fda0a56f7a069b1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.213@sha256:991df90595dd3408afbf1dd8574b113472b1dde05293ef6d3fda0a56f7a069b1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.213@sha256:051010276c6651dc2003191f3690b7db58a2e19375e1fd2ed6b657893f8d5189` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.213@sha256:7e949e62a021e64c8a982f0352cbb4e53f14945b67542772c5d24bc7f8e0bf81` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.213.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.212

<!-- source-commit: 6e5e0b199cb31aaf60397b21428c023a21fe6759 version: 1.0.16-develop.212 -->
Published 2026-12-29. Archive SHA-256 `8a7aaaeb561d64abd83ef2ec94c81f031dc91b1a30d115e4af136c7981160ea6`.

- Change: Put PSUT back into the Identity section, editable by staff (#593)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6e5e0b199cb3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6e5e0b199cb31aaf60397b21428c023a21fe6759)
- Changes since 1.0.16-develop.210: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/084fcf799a1f79cc5779f96325c615d3d6db7ee2...6e5e0b199cb31aaf60397b21428c023a21fe6759

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.212@sha256:760e341549bb8279fa092c65ebf23dd586ef9553299f0ea50225211547c6c1bc` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.212@sha256:df8ad21bce79c6134bcdb058962110ab43b1068e3d588f33aa66f19135f045cb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.212@sha256:81e8602ded1172267f416f975a453ae3ccdbc8bb925f4926bedefb19b2c5921d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.212@sha256:b1cfa040862c5643d6341470f0128eb4466217d827295f257bd19c4c0d6280c8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.212@sha256:b1cfa040862c5643d6341470f0128eb4466217d827295f257bd19c4c0d6280c8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.212@sha256:d59dae1278634f07ad28d1048964a53282c0aef0f59c87c2cee02936a7bec07b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.212@sha256:00a87539e172213ebb71a08796b775cbc7b861f7ea49893ac927968b69a65611` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.212.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.210

<!-- source-commit: 084fcf799a1f79cc5779f96325c615d3d6db7ee2 version: 1.0.16-develop.210 -->
Published 2026-12-29. Archive SHA-256 `9f8472aaf87ff8ca7edaf2b31ac922c2e253a03ac006618e3db8de882120ed01`.

- Change: Run the language test in the checks (#591)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@084fcf799a1f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/084fcf799a1f79cc5779f96325c615d3d6db7ee2)
- Changes since 1.0.16-develop.208: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fc5fb57a70f369f34bc523db67b07c269bc8f1b1...084fcf799a1f79cc5779f96325c615d3d6db7ee2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.210@sha256:696e4a027d84150da0aec2d21aed122465ab283ee2f23aa20fec3fc89566d193` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.210@sha256:2dbfd61299b38b31d1141b61467ad515bc1defbb25d7951006921e0f6b0027b8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.210@sha256:ec1b2a95202bac11dd001b9d7f9da107840562bd1751efc8392977a534a66ee2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.210@sha256:28024b8d60536e30dc84466e22fe78a5ba7ea4e86a0f4ee8b839dd89434f80a2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.210@sha256:28024b8d60536e30dc84466e22fe78a5ba7ea4e86a0f4ee8b839dd89434f80a2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.210@sha256:e8afd4c12e7c018b34d3fd7da09e07bdb068bcbba806b029ef44c76b9023ed93` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.210@sha256:52b13ef86367657d3b3156589e26e334b587d2dac1819057992bb1f235fcc7f3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.210.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.208

<!-- source-commit: fc5fb57a70f369f34bc523db67b07c269bc8f1b1 version: 1.0.16-develop.208 -->
Published 2026-12-29. Archive SHA-256 `2e2be18710bd9f3aefce0fecb469845756e1568f7b52254a7bf0535e4a3dfd20`.

- Change: Add the missing common words to the language file (#588)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fc5fb57a70f3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fc5fb57a70f369f34bc523db67b07c269bc8f1b1)
- Changes since 1.0.16-develop.207: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f965a68111d156ecf2d36a83ac3babd5c5507476...fc5fb57a70f369f34bc523db67b07c269bc8f1b1

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.208@sha256:31c839505b3283c884af08744ba2930e7d56f7359c71c993f373fbd85b0f917b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.208@sha256:b435f3856259b411604cf35c31c0302d45f05c75e0ead7f0c9088bf8025658b4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.208@sha256:b15d5257f97462db29b0ed2d9cd294c73080a214105ea8ce7ad56af8f21559eb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.208@sha256:7e7e0890ea2158b6ab58cfdec18876f31665f264d62986835baa7ae63873725b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.208@sha256:7e7e0890ea2158b6ab58cfdec18876f31665f264d62986835baa7ae63873725b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.208@sha256:53a8b193bbaddc058ddea0d44e3cacd9c56135c59819771d8c8fc3029ceca428` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.208@sha256:bc58a1f2fe1d2513060553963467238ea6d5ac5cfc49b9d676eeb15a5255d75e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.208.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.207

<!-- source-commit: f965a68111d156ecf2d36a83ac3babd5c5507476 version: 1.0.16-develop.207 -->
Published 2026-12-29. Archive SHA-256 `8f6daa31530b3bd3c3d26d100652406f8862a7e770d5bbb2307fb94b67d6adab`.

- Change: Add a manual promotion workflow for develop, staging and main (#585)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f965a68111d1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f965a68111d156ecf2d36a83ac3babd5c5507476)
- Changes since 1.0.16-develop.206: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/439ad42c82b1ec7305cb1336304735866cfb316b...f965a68111d156ecf2d36a83ac3babd5c5507476

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.207@sha256:7cea7af90d7b468f2bae0ac0c0cf5b477641b1f796f7393ab67ee2b360333e0b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.207@sha256:961b86621cbfc41ca456fc5825b2ab8c66973c67af32c0686e73ad7f9e1f7755` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.207@sha256:87bdc23e34c342a45fa61e599c437ae5b13d9ba0b114573a299581a5c221ed26` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.207@sha256:ef32fe530b0e6f3308ab3f94af6330d36e209255883e2baaf38c459082c68f20` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.207@sha256:ef32fe530b0e6f3308ab3f94af6330d36e209255883e2baaf38c459082c68f20` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.207@sha256:4a7b4d74d84494d64c0f253d4c44298df7c9c5deb8fa6614c6a54a4c3f53653c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.207@sha256:de8c76c7081dd0f01bc7c2de0521eada9924f59679506b2127d2ed4e69f00e75` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.207.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.206

<!-- source-commit: 439ad42c82b1ec7305cb1336304735866cfb316b version: 1.0.16-develop.206 -->
Published 2026-12-29. Archive SHA-256 `19394c79442d224662e1fc0b0b72334d08ea4a8025e6aa2d7aff166a637e01e4`.

- Change: Merge main into develop (#581)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@439ad42c82b1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/439ad42c82b1ec7305cb1336304735866cfb316b)
- Changes since 1.0.16-develop.205: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/58e92600a346593d4a2df21c35f8b95d04303515...439ad42c82b1ec7305cb1336304735866cfb316b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.206@sha256:a8b48a41143d8d85584a599b19bb6d2d079de6a1a7522acd9d9881454f24950e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.206@sha256:144de1ec14ce30a1359461ab28b71631a86e051ca0b2dd815a45b613b53c3bde` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.206@sha256:3dadbda1f1f3150149f29188cab4aec052963619342e25d87cfb498022060c7c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.206@sha256:f9c38488ce6f35650cdb15650eca3f740fef7d4f85598606811896afb034fc8d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.206@sha256:f9c38488ce6f35650cdb15650eca3f740fef7d4f85598606811896afb034fc8d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.206@sha256:609c130b74c1199e360d2e3831a00a623208d04b963d268286bb502f13a772a9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.206@sha256:d1e787954fbfbdb934640e502350db5ae48ca7fd889c902e8bc104cbf2d8b65a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.206.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.205

<!-- source-commit: 58e92600a346593d4a2df21c35f8b95d04303515 version: 1.0.16-develop.205 -->
Published 2026-12-29. Archive SHA-256 `ee8436e5708101e2551310c47856bb0c18c0d8acca98c108dfe608bedf12ca33`.

- Change: Pin openg2p-data 228300d: ARTI header logo 32 px (#569)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@58e92600a346](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/58e92600a346593d4a2df21c35f8b95d04303515)
- Changes since 1.0.16-develop.204: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b1fd43252801f7eb74226aee32d9797897065ded...58e92600a346593d4a2df21c35f8b95d04303515

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.205@sha256:e13647ea04254885cdb7d5e152aba8464ef31a5c76032fc0ac41d206cae3793e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.205@sha256:015892fd4aaa3d9ec193c4a547e7b4852565f498b95edb86a7e586cbcbd3b8da` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.205@sha256:c12c08ff2179db46c8c13cfd2d0faf6c9dab0ca56fd55d080a5e8dd3af4fc8af` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.205@sha256:fe52ef2e3c3753d9e0ffe5c158159c824276a20ca878adc8bef0ab9210dfc9d8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.205@sha256:fe52ef2e3c3753d9e0ffe5c158159c824276a20ca878adc8bef0ab9210dfc9d8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.205@sha256:37cbed8e876c7c30e13e14a09ec6064757888dded101138b3bf43c353afd1cbf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.205@sha256:1af68408f1b8f7020a3f99964933e81f4aa0449698ac82b3172bb14521a9df83` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.205.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.204

<!-- source-commit: b1fd43252801f7eb74226aee32d9797897065ded version: 1.0.16-develop.204 -->
Published 2026-12-29. Archive SHA-256 `913f5d2564a0fe3f62fbfd375ace2c54aee0466da06a022889f01339e99727eb`.

- Change: Keep the personal phone answer read-only in Personal information (#579)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b1fd43252801](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b1fd43252801f7eb74226aee32d9797897065ded)
- Changes since 1.0.16-develop.203: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bf5bcf4f35866b579036b42b29909c04c45e2251...b1fd43252801f7eb74226aee32d9797897065ded

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.204@sha256:44f75e34a961b337ef2f9d297054629664c82fe539d5e0f6b7ac6242da0bdec4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.204@sha256:ffeb604804a8ccd9fb40c87c930b15f684288877c25739c6e5050eb8c39036fd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.204@sha256:1d0293283ea6a7e2e6ebdd869307f38cc35328dff39658280290e199bc5c4db3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.204@sha256:7ed1a234eafa3eff3a1744d811cfeb88fefdf2f92eac8876da36870b3ed2ba65` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.204@sha256:7ed1a234eafa3eff3a1744d811cfeb88fefdf2f92eac8876da36870b3ed2ba65` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.204@sha256:b1bd34ce37d141ce0cdb2a51424b60395567d6e62b4e791366483d85b0f3b95d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.204@sha256:98f7af8edf0ad06d0f382b91b0c48bbd0c25b289a59ce021120c474bff8a7ac2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.204.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.16-develop.203

<!-- source-commit: bf5bcf4f35866b579036b42b29909c04c45e2251 version: 1.0.16-develop.203 -->
Published 2026-12-28. Archive SHA-256 `8c71ab8b3c4e0ce329d25cfa13d889d707b4d5044457a6cc056083b248bcab1b`.

- Change: chore: bump release version to 1.0.16
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bf5bcf4f3586](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bf5bcf4f35866b579036b42b29909c04c45e2251)
- Changes since 1.0.15-develop.202: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c3f31f3899d1176a87e971d32d4893e33bfa82a6...bf5bcf4f35866b579036b42b29909c04c45e2251

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.203@sha256:79ab8d49bd29045db515d3cacf2bb2b2ee3a9a3e5422ba71c1b8abe8bb426d82` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-develop.203@sha256:16877109e10cdec79ee5b71033915413c0ab2b02660fbbbe8a60f75081af6f22` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-develop.203@sha256:05c26408bcab05120fdeb743493ff9a53e9edd3d3f854c7bcbcb1761dacf29e7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.203@sha256:4f0774af93dcb571dd4e7c6557fb1c40281f98624643be9e745b24c42977f339` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-develop.203@sha256:4f0774af93dcb571dd4e7c6557fb1c40281f98624643be9e745b24c42977f339` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-develop.203@sha256:7614c1f3f1a5fda2be088c4dc93310d4e8d96708a5ec77c803fc2dbc304b1c22` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.203@sha256:077774cc6fd57a809a1db3978bfc1038644f926df566d4d8e0019cd719c3ef32` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.16-develop.203.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.202

<!-- source-commit: c3f31f3899d1176a87e971d32d4893e33bfa82a6 version: 1.0.15-develop.202 -->
Published 2026-12-28. Archive SHA-256 `e8c0869183e0f79427905ca3dc07a689bf66d3598648913ce98c036dc49c253c`.

- Change: Add jenkinsfile for new pipeline
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c3f31f3899d1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c3f31f3899d1176a87e971d32d4893e33bfa82a6)
- Changes since 1.0.15-develop.201: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/92bc2c6a3aac0213f32e2fc418a230330a5153e9...c3f31f3899d1176a87e971d32d4893e33bfa82a6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.202@sha256:3c92328f4047df4079e39d483bd08bf06911abf950dad537f43d2efc6f735a3d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.202@sha256:137ef6e47d43ab3c3ef5c897060836c031b0e9d30baadbbf0b9ecd1a89c650df` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.202@sha256:5d68d7daca15d63874f6c5d80773df318d5be0b87196dc6511a18b00f4d8bc21` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.202@sha256:a4ff262f20840fbc089d9ab332e46cd0018d24b3ad3168113f48dca36cada9c3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.202@sha256:a4ff262f20840fbc089d9ab332e46cd0018d24b3ad3168113f48dca36cada9c3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.202@sha256:99243bc078abd91c71a58906078bfb9ee32b0d8ebb29e141b0f48bef67d4ca90` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.202@sha256:d622b2a64f61b2a0e0fcea2502e3e8aa48c660e7a50f20906d146f73dbf01c7d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.202.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.201

<!-- source-commit: 92bc2c6a3aac0213f32e2fc418a230330a5153e9 version: 1.0.15-develop.201 -->
Published 2026-12-28. Archive SHA-256 `8a3cee94a5e9bc28e0c2ecc5af9a32626033804fae2d41019885414bdea6c830`.

- Change: Move the New Dev Farmer values pin (#575)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@92bc2c6a3aac](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/92bc2c6a3aac0213f32e2fc418a230330a5153e9)
- Changes since 1.0.15-develop.200: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/39181db0dd1a6f9d9b9cd6041e4020971f809bf4...92bc2c6a3aac0213f32e2fc418a230330a5153e9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.201@sha256:9566f83af8d4b2aba7381ab44af077604ccc90c7583bc94c9c84737c965806a8` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.201@sha256:d3c5dbc0aba878accc4b92e18095779742cfd84960d41f78c52a73e4710d1fd3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.201@sha256:23a76350e338d12a7b46feebe8debec9a7abad176e15ce2127ffe85fe895a431` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.201@sha256:7f6ef6edbf640abca1c7a0a3010c8f459073134e26338359ab7022ec460335f4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.201@sha256:7f6ef6edbf640abca1c7a0a3010c8f459073134e26338359ab7022ec460335f4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.201@sha256:856ea1d235b9e3d4ab245420aadb1fe1c8a913df9a21b554c0746808e76c7811` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.201@sha256:061b33cd114dedd12a35e173afd92c24282b60a7cd7ba3009b57c52bbd0878bb` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.201.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.200

<!-- source-commit: 39181db0dd1a6f9d9b9cd6041e4020971f809bf4 version: 1.0.15-develop.200 -->
Published 2026-12-28. Archive SHA-256 `897349868250f548e346af9762bba62390d8028421c1d1669e6a164131cbf36e`.

- Change: Ask the personal phone question only in the phone row (#573)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@39181db0dd1a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/39181db0dd1a6f9d9b9cd6041e4020971f809bf4)
- Changes since 1.0.15-develop.199: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/9d7b1ee9416f4877e5d4cba733de78622650f715...39181db0dd1a6f9d9b9cd6041e4020971f809bf4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.200@sha256:c153cdb21150ff9a1fcc008ffcea9d2956b550dcbaff8d1a49455134ba0ab484` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.200@sha256:237be2b0616bac398220a6a379e8dfee53434eadf3bc29e3b9a9aea645a324d3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.200@sha256:19f50bb574ffad8a313a12bab0ab98e23df151e7fa7c67e1f9c6d095709b0cfe` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.200@sha256:c30089b59b0f3e717ceabf81e99a580ce924da1420a0ce44596d9d05344e4315` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.200@sha256:c30089b59b0f3e717ceabf81e99a580ce924da1420a0ce44596d9d05344e4315` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.200@sha256:e99e4b756a6f510850a66762fa1c2b7c43ff6bf6e8e68faeccf848635381a9b9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.200@sha256:df029d9fccdd12bd2dbfbf60786f16c55c1150a3f1d6fcd30e904604e24eedd6` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.200.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.199

<!-- source-commit: 9d7b1ee9416f4877e5d4cba733de78622650f715 version: 1.0.15-develop.199 -->
Published 2026-12-28. Archive SHA-256 `62a97829a1d5feafae9b1c6c1a9b9c6b6f8555bad4a1995a2cb9918633a38e51`.

- Change: Store the farmer's location as an object from ODK and file import (#572)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@9d7b1ee9416f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/9d7b1ee9416f4877e5d4cba733de78622650f715)
- Changes since 1.0.15-develop.198: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/09a52494ff3d7d2ba1906238449839e4222d2cef...9d7b1ee9416f4877e5d4cba733de78622650f715

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.199@sha256:28ec4281d282e0e9001d42a75ef2297aa703644924fba8fd38c87b2419be1846` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.199@sha256:7623a283ed716ad52c369921ff148e83d0aa008b41ee3bed7224f9537d2021d5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.199@sha256:8b3e898f7d3eefdb34bbd045971e13e4775f716b4432b10ae4798c62c63fda12` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.199@sha256:917b5f32103f8a6473e52691f85c5429adcca7bf5cc520bc83431e19ed4cf92a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.199@sha256:917b5f32103f8a6473e52691f85c5429adcca7bf5cc520bc83431e19ed4cf92a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.199@sha256:b42074985b58205f6d69e2402018e87420e7f6209a68c1d75e160bec31fc2cea` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.199@sha256:ec197f39b7d50a5d34907a1f3b2bd90d3ce9ca7a90eb6053be5e784cc79b9852` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.199.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.198

<!-- source-commit: 09a52494ff3d7d2ba1906238449839e4222d2cef version: 1.0.15-develop.198 -->
Published 2026-12-28. Archive SHA-256 `1108a880c74eb3f25a93b702f3f30688b5174ec783df248763804f5d3520290e`.

- Change: Require phone ownership and omit head relationship choices (#568)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@09a52494ff3d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/09a52494ff3d7d2ba1906238449839e4222d2cef)
- Changes since 1.0.15-develop.197: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/09a52494ff3d7d2ba1906238449839e4222d2cef...09a52494ff3d7d2ba1906238449839e4222d2cef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.198@sha256:331d016353024cf41b4e216fa88b07dfb3c434cdb784a35cc2f069e830a11139` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.198@sha256:869daae34b0173f6bd568d8a12397aaf7e6a67e18aee02df7778ab4fd85b17ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.198@sha256:34740b3f4464f2c4369b3aea496d613a762de46349c4bcfac96bccae424c9c82` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.198@sha256:27474a1e18ccdd111ab995ab9c2cdab228a1372a98993fe4db44f6e39beb7790` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.198@sha256:27474a1e18ccdd111ab995ab9c2cdab228a1372a98993fe4db44f6e39beb7790` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.198@sha256:8a00b10e79a83cea1c7e72a8fcf59fb0aba004c5048594ef155f1f786140e184` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.198@sha256:4034d71c48a02a29dea534f0da243a167f207ffe6c3cb53ed35047a9574dae4e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.198.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.197

<!-- source-commit: 09a52494ff3d7d2ba1906238449839e4222d2cef version: 1.0.15-develop.197 -->
Published 2026-12-28. Archive SHA-256 `305dd5bf43118afeb8ab70eb6a11979350357ca7a888609960474d3a2b3d8c77`.

- Change: Require phone ownership and omit head relationship choices (#568)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@09a52494ff3d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/09a52494ff3d7d2ba1906238449839e4222d2cef)
- Changes since 1.0.15-develop.196: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/48d92a958fad656577a1e8071598c156b4021329...09a52494ff3d7d2ba1906238449839e4222d2cef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.197@sha256:7eed2efe9f7b0cb335ee0c3a11b5aeddb92743410bbe2110d14db3f0633e6e24` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.197@sha256:7b746807706506aa3a9ef0ff79c91f0ab8bbfa6320abb9614920546455e6e3e9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.197@sha256:f3decd36ad898350ebddc89b7dc1e7cb4c889bf3398ca398c5f0a01c6af3f90f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.197@sha256:8629b94dafdabc08670333212dfe65d3fc5a74951ec3d89f08f11eb7e76fed45` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.197@sha256:8629b94dafdabc08670333212dfe65d3fc5a74951ec3d89f08f11eb7e76fed45` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.197@sha256:ba92cd5ec26a10f6b65bf21283c44ca5e41797a4e1e95d7f2f1da3bef3a660d7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.197@sha256:28e6c2793b957f11e7883fb7e3db6a67c11800d9153926c592c3a297d4561d3d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.197.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.15-develop.196

<!-- source-commit: 48d92a958fad656577a1e8071598c156b4021329 version: 1.0.15-develop.196 -->
Published 2026-12-27. Archive SHA-256 `fff025dab368000168c1ba5da3a38946a40a9f8bdc8040caf14d49bb247700fd`.

- Change: chore: bump release version to 1.0.15
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@48d92a958fad](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/48d92a958fad656577a1e8071598c156b4021329)
- Changes since 1.0.14-develop.192: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/814d12ca8bc955058a4085f2b82c8e37a0cd911e...48d92a958fad656577a1e8071598c156b4021329

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.196@sha256:2881f3c48d4d45970055d620a85051432e90b1d732298bf87ecdef21227ea313` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.15-develop.196@sha256:347495f38b1512791efa38bdee08feb7db9b744d1bb91def2b7d8b09758d5abc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.15-develop.196@sha256:82852443b2b2c8f92699471734908231c7dbf24de33885678cbee0b3598fb82f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.196@sha256:1c021cb6b309e7dea6ef478821e646ffad16df93ce674985e62af384660f1810` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.15-develop.196@sha256:1c021cb6b309e7dea6ef478821e646ffad16df93ce674985e62af384660f1810` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.15-develop.196@sha256:e931b3691956bdfdeb185d0b65ca80e591e700c7b19f918f4a03639d2bb5c7d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.196@sha256:21d788219b4379db9258d90bb94dd2650fe169bf1bc8f19babcb5804cfabccf5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.15-develop.196.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.14-develop.192

<!-- source-commit: 814d12ca8bc955058a4085f2b82c8e37a0cd911e version: 1.0.14-develop.192 -->
Published 2026-12-27. Archive SHA-256 `cb105f67cd1bd54fa61a0616541f9eedece0914ad6c20fd7a2a9af45f9b10ae4`.

- Change: Send the required fields of a new intake row, so an incomplete one is still refused (#564)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@814d12ca8bc9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/814d12ca8bc955058a4085f2b82c8e37a0cd911e)
- Changes since 1.0.14-develop.191: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/73d94d60e1eafa01891b43fce7fa7f5584344ad5...814d12ca8bc955058a4085f2b82c8e37a0cd911e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.14-develop.192@sha256:d1b18607bb46c4b132fe81caa4d411bc551b3e3bff1c5d23c4173c3853b79add` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.14-develop.192@sha256:781946e0d2089b4f73e2730f92a70ba5e8dea1f2b622852e209895c189b6034a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.14-develop.192@sha256:2fbe0b83c465d3e939c9147a7e822b31aa993ad82d7cbc324315318e29714833` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.192@sha256:90a0b23c6558ebadbf0011007f51150af7a44f501dc8a57f2e93c5274447bcff` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.192@sha256:90a0b23c6558ebadbf0011007f51150af7a44f501dc8a57f2e93c5274447bcff` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.14-develop.192@sha256:cbc4b71fb02d87d5621d0ca99874632d9b30904c82c19895f6e5a4530f073aa1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.14-develop.192@sha256:2151448564f66ed97b5886cf30a49a1ed9d01e6ea9a965a8cbcff44146be3e21` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.14-develop.192.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.14-develop.191

<!-- source-commit: 73d94d60e1eafa01891b43fce7fa7f5584344ad5 version: 1.0.14-develop.191 -->
Published 2026-12-27. Archive SHA-256 `10c2f6939ee63676d6a0a82cc2b905d1f6a1e4f7b6655a800171198a64370710`.

- Change: fix(dci): give the admin-area chain priority in the farmer place name (#544)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@73d94d60e1ea](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/73d94d60e1eafa01891b43fce7fa7f5584344ad5)
- Changes since 1.0.14-develop.190: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f0715fda60ee76d273945c6e567a0675baa81637...73d94d60e1eafa01891b43fce7fa7f5584344ad5

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.14-develop.191@sha256:1fe9b14e1350c4f147512a65019cb7fdcdce9a93293c229c2898386beff7be56` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.14-develop.191@sha256:bdbb820d43b2a0949f7498afab93a536e197bc6588a660cc26d02275738e9468` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.14-develop.191@sha256:7ed10591109941cb8d8ae7a3290824f1530cf1a06456a1a99af5751d4f856766` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.191@sha256:8a9c3b4144f7f2f7a172e3812f05c8a634b32abc5be1e9fb28737b30e6002846` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.191@sha256:8a9c3b4144f7f2f7a172e3812f05c8a634b32abc5be1e9fb28737b30e6002846` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.14-develop.191@sha256:c7819a366c4a0a2672e99badd6550c6c75e9192d049d8ea971abe755b33b829d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.14-develop.191@sha256:7b9ec94f642f7f437ae5f24e1879381db019702231ab34e70390f8f347338771` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.14-develop.191.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.14-develop.190

<!-- source-commit: f0715fda60ee76d273945c6e567a0675baa81637 version: 1.0.14-develop.190 -->
Published 2026-12-26. Archive SHA-256 `8c825138e2254b816bdf6d9cbbac2c3baf0bc3bfbce3a8687499f4dd3a531e45`.

- Change: Merge pull request #561 from asmitonweb/record-page-original-sections
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f0715fda60ee](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f0715fda60ee76d273945c6e567a0675baa81637)
- Changes since 1.0.14-develop.189: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/090ea56ee0fabfe7fd8534b55c567aa2969135ea...f0715fda60ee76d273945c6e567a0675baa81637

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.14-develop.190@sha256:7b63ceb3b441deaf6bff5af36c326fc8cb7cc61ff6c2514884553865598d2dd2` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.14-develop.190@sha256:f9ee535ef96a9deaf7f5b110421844a73e246e742f81b7ac07634cb11c92df88` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.14-develop.190@sha256:f64add2849a79cbd33808846ad956ce04543bfacb6b8a61ea0dce5ca3bdb2475` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.190@sha256:49a676b9952bf4de06a76be281c305e801a09714350895677468395e878b9fda` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.190@sha256:49a676b9952bf4de06a76be281c305e801a09714350895677468395e878b9fda` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.14-develop.190@sha256:192f6c93efc655496e1f7cded4cf13a33b2110d540d74e7b73b191285c10903d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.14-develop.190@sha256:79b21ef634f27b668fb739c309f96e0972b6c5e1887a32c36a90f63c9fe8de0c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.14-develop.190.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.14-develop.189

<!-- source-commit: 090ea56ee0fabfe7fd8534b55c567aa2969135ea version: 1.0.14-develop.189 -->
Published 2026-12-26. Archive SHA-256 `106c1750504ae42149bcda470b90355e12baa631a49cea9f0c15fed8cbdfd527`.

- Change: chore: bump release version to 1.0.14
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@090ea56ee0fa](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/090ea56ee0fabfe7fd8534b55c567aa2969135ea)
- Changes since 1.0.13-develop.187: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/049b81c0d7d447771c980cbd084b0cfb89d39823...090ea56ee0fabfe7fd8534b55c567aa2969135ea

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.14-develop.189@sha256:d38f8bfb9d4a3ab98647956ba019d83a9626c30f75c125230474e1265c3a1c7a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.14-develop.189@sha256:602a27a560ec705d373003eb6674de90cb29144960b37d5ab6e46f98a7c096a6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.14-develop.189@sha256:4d91e361dfd6f8e5297d2c933c2bcb50849b484f4f1dbe4fa1d9eee4c6c0f6ee` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.189@sha256:53448a408d20af97922745ac099263373927a0068070342df08e96ad10c2e800` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.14-develop.189@sha256:53448a408d20af97922745ac099263373927a0068070342df08e96ad10c2e800` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.14-develop.189@sha256:3904671fdeceb1d0cf385b22facaefc58533a1d6215405ad79708fb7d6989abd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.14-develop.189@sha256:3fb3db143e736d7c899055fabe832de5fd05041786290b4bac25b8d3e298d8d2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.14-develop.189.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.187

<!-- source-commit: 049b81c0d7d447771c980cbd084b0cfb89d39823 version: 1.0.13-develop.187 -->
Published 2026-12-26. Archive SHA-256 `aba66ff5fc20af80eff146e6424d8d3c78fe941dc888e2224ddd8ba1de33fe4f`.

- Change: Return Farmer status in list results (#558)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@049b81c0d7d4](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/049b81c0d7d447771c980cbd084b0cfb89d39823)
- Changes since 1.0.13-develop.186: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/97e2bb718657bfd5c000f8358461339ad39b3d4a...049b81c0d7d447771c980cbd084b0cfb89d39823

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.187@sha256:4b5d2f54784fe6674322f005bdd8bfcb8b3620a08c3db5319691fb5c0ad9af5d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.187@sha256:bfc63c3c22cc7db6d6e5d49c6be6ad75b85df1c5e55938f71e2e3304a77ab4fd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.187@sha256:fbd5fee381ef12c394042bb08d033db71f0ec2719ad430ef97992fb461e525f9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.187@sha256:c37d6bc61d4f67542940ef2c1120a64b0dbe07ff4a345954a8dae1dd0e9864b3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.187@sha256:c37d6bc61d4f67542940ef2c1120a64b0dbe07ff4a345954a8dae1dd0e9864b3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.187@sha256:a54e1a646fc9fff4281a1e4c1e29e1cee6f6d710217c3713a109eaa49a4c64f7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.187@sha256:4bf2f4d5b6802e18b99099e13a598513d07b3110ee88df068b70b0f1e75591a8` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.187.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.186

<!-- source-commit: 97e2bb718657bfd5c000f8358461339ad39b3d4a version: 1.0.13-develop.186 -->
Published 2026-12-25. Archive SHA-256 `2d3f2594ed0a35d02c2ea40aea7494b9c146729ebe696c93877fd157b7e663b4`.

- Change: Fail the seed checks when a record page copy differs from its form section
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@97e2bb718657](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/97e2bb718657bfd5c000f8358461339ad39b3d4a)
- Changes since 1.0.13-develop.185: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4075835d3c6ccbfba5b5747c1bb1c3c05ae81bc7...97e2bb718657bfd5c000f8358461339ad39b3d4a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.186@sha256:f58023a0be5b5d7e89c6c55b3f370f855b9d47c86595f8927d5bf2f98cebe758` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.186@sha256:6099b0e3c162bb8d1f95bcae7c816baeeef2aae8079a86d5348f92d07d37f233` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.186@sha256:3dfa38374f8676b5e88de6930cc58948248ef457dcbeda591f165d1e37c157ec` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.186@sha256:549f9b354eeb6efc8d50431c8e0c6da4a8ac2488f2ebae9412e1df811c08b8fa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.186@sha256:549f9b354eeb6efc8d50431c8e0c6da4a8ac2488f2ebae9412e1df811c08b8fa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.186@sha256:a505a17c4292c88e61042000ddeabfa6c45b710796405cdb5db80de573b20a3f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.186@sha256:85756ad58246982f49ffe2cdc97fca25668356d4480a1dd560f292c62d98767b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.186.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.185

<!-- source-commit: 4075835d3c6ccbfba5b5747c1bb1c3c05ae81bc7 version: 1.0.13-develop.185 -->
Published 2026-12-25. Archive SHA-256 `8e2332b7b19439a4674b97100536d944a00010a141e05345aa64adf226977669`.

- Change: Keep the location required while Woreda (Other) is empty, as on develop
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4075835d3c6c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4075835d3c6ccbfba5b5747c1bb1c3c05ae81bc7)
- Changes since 1.0.13-develop.184: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/aabe9facbf31120fc92e3d21e66261b86313f399...4075835d3c6ccbfba5b5747c1bb1c3c05ae81bc7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.185@sha256:a396375bd4638efccfc2bc9b26f34fdd1afe25ff77d1ef71fc551d48b68ca427` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.185@sha256:488471a49cad14afd42d631148e9e9d6d4f95648904a399762c665228caab017` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.185@sha256:0ebb567a4a84551b7e154a767bfbbc198ef80a50a7dac7d1002b5613f6659705` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.185@sha256:8f72f23d4dbc16c93d367cdac92ef25f83a4a5ab5dcee854a928506bbd219a75` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.185@sha256:8f72f23d4dbc16c93d367cdac92ef25f83a4a5ab5dcee854a928506bbd219a75` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.185@sha256:3f41b65e83ba00d5d83ee4678fb454c03501f218d6fba6e5d6c3fbecf65b44f2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.185@sha256:f485d6f3e532c4690175e6a310963a1c9dbd5fc58e5f93ab5aa5d27be2c54afe` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.185.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.184

<!-- source-commit: aabe9facbf31120fc92e3d21e66261b86313f399 version: 1.0.13-develop.184 -->
Published 2026-12-24. Archive SHA-256 `77ef798ceb14683b26de666cc74065481324f8e3eb8cdf6a6bb84eb266dbfecc`.

- Change: Show "Other" as "Other", not "Other relative" (#552)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@aabe9facbf31](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/aabe9facbf31120fc92e3d21e66261b86313f399)
- Changes since 1.0.13-develop.183: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f1b90b2dba577478a5e4dd835da832bfe8f31d7c...aabe9facbf31120fc92e3d21e66261b86313f399

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.184@sha256:e4b76fa42657ba00597935d2a24df28d1c8c923410990d5566371fe0d8b6215a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.184@sha256:7421007098adb9c31ab2770a4314d40c620419a1ae71755c6726d172866e61f7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.184@sha256:1aa294a47d7939804e676cf798af0d3c47d7ccf027960a604dc0eca795d364d6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.184@sha256:daeac6f96c4640378661b7ee34b5e3f876e2ef380cd1c2a14e6687c5811c2414` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.184@sha256:daeac6f96c4640378661b7ee34b5e3f876e2ef380cd1c2a14e6687c5811c2414` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.184@sha256:bc97760f3d6352a7c2f85045398cd0de59be611ef7c7668c3f09aa80c4cd0825` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.184@sha256:06f0130fc1e09b3f08efed68fee7dff76ceed475bbef23d0b1f2920005aefc07` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.184.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.183

<!-- source-commit: f1b90b2dba577478a5e4dd835da832bfe8f31d7c version: 1.0.13-develop.183 -->
Published 2026-12-24. Archive SHA-256 `b07e7602e182e5fb884b0c1778b2f63aa737c3f7dcc2a6a6ebf212091bc3cb61`.

- Change: Send the farmer's Amharic names to the other registries (#553)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f1b90b2dba57](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f1b90b2dba577478a5e4dd835da832bfe8f31d7c)
- Changes since 1.0.13-develop.182: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/29132af627ba15e617165367701fd5cb1d99b92a...f1b90b2dba577478a5e4dd835da832bfe8f31d7c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.183@sha256:3da92b0329f391ed75a2a567e44bf971f5dc951a49af714ad2726d7b53fcdd1e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.183@sha256:f731b8e7349f52c1d262a6ad4689818db56008175b7440b168be4a8d98192925` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.183@sha256:632f247ac00a78121f532a37c791d0b9b180188ee447fc4dcf8de7cbc760d0f2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.183@sha256:7df160dd37222b25f0d87120758bbe687c5c2ac079ab071997a94348ad99ff06` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.183@sha256:7df160dd37222b25f0d87120758bbe687c5c2ac079ab071997a94348ad99ff06` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.183@sha256:306791bf3d0ca9b1d42a59b604144b99581ad5e2309544dba2b405d180d7ee1a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.183@sha256:60660d5467eda154a11268dc5ff9f5eeb4a003e7910c4c64e50436d7573cefb7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.183.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.182

<!-- source-commit: 29132af627ba15e617165367701fd5cb1d99b92a version: 1.0.13-develop.182 -->
Published 2026-12-24. Archive SHA-256 `6a44e7cee45ea907434f2452f4b99ad2e46e51b7b004c31348ed2f9725944f99`.

- Change: Pin prod to 1.0.13-staging.31 (#527)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@29132af627ba](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/29132af627ba15e617165367701fd5cb1d99b92a)
- Changes since 1.0.13-develop.180: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/37d0b7498e4dbd3e7e034276aa51f052f3c38a34...29132af627ba15e617165367701fd5cb1d99b92a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.182@sha256:f6ee8b92b55c0c96e3009b8faee31c922d4aea1c9f00817e06c72c978e4ceaa4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.182@sha256:0795066e8bdf85eac1c94cee5736544f909f7df01bffbaaf18e89781898e2411` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.182@sha256:349bc729a72b1f8ec3824b8fcd00c2d25dfcce8e36dac69d5f8967bba913000d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.182@sha256:65b8362f64bb9936db6edafed843abc05c700cb477a0271a595993f52d7ac501` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.182@sha256:65b8362f64bb9936db6edafed843abc05c700cb477a0271a595993f52d7ac501` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.182@sha256:cba3e912b6e5d5a48d6cd1f5a16d7276c7b30d50d36d69b5b08e1e7bfaac1709` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.182@sha256:bc1c67f55a4fe3e1ba89e2cbb1b3c9e915819e3bc40934f56ae68341bd6eb473` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.182.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.13-develop.180

<!-- source-commit: 37d0b7498e4dbd3e7e034276aa51f052f3c38a34 version: 1.0.13-develop.180 -->
Published 2026-12-23. Archive SHA-256 `8cbb0ab1fc361bd08861db14cf82d0491ebece1839c82e818595a76e3bfe4e98`.

- Change: chore: bump release version to 1.0.13
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@37d0b7498e4d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/37d0b7498e4dbd3e7e034276aa51f052f3c38a34)
- Changes since 1.0.12-develop.179: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a08fab4531527834a3fb223cff01741da14cd489...37d0b7498e4dbd3e7e034276aa51f052f3c38a34

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.180@sha256:c675c3d2c3342583bb399ab2b5fc1b8bc65837455940ad29e3c8896658778716` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.13-develop.180@sha256:b767ad922988f24564638e9a1553370d92dbf7df3fbd12c3f96385e607d5501b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.13-develop.180@sha256:7c0ea83f28d3973932f8f33d3e881bd09a9debd5a718b6d0826a5eb8668cd020` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.180@sha256:eef40fb90daf2b2d6f1e6665c24b806802ae84f5cb85e33f9d705213f61d8d35` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.13-develop.180@sha256:eef40fb90daf2b2d6f1e6665c24b806802ae84f5cb85e33f9d705213f61d8d35` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.13-develop.180@sha256:738fe82da1882af27b7df70ae506c1fa629511eaf8733991a833baf9f03837e0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.180@sha256:141f21f6a541b87c4780c3155cf37b52b9885444d4b515020e1e073f167b40e2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.13-develop.180.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.179

<!-- source-commit: a08fab4531527834a3fb223cff01741da14cd489 version: 1.0.12-develop.179 -->
Published 2026-12-23. Archive SHA-256 `43f9968fadd3ab25ff972386b54cfe1efa1c14e83ea9d447a01dcec50ed99fed`.

- Change: Read the Gen1 ODK form on staging (#548)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a08fab453152](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a08fab4531527834a3fb223cff01741da14cd489)
- Changes since 1.0.12-develop.178: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8eba1b4a29d81160f429783d68ef99d44f00b277...a08fab4531527834a3fb223cff01741da14cd489

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.179@sha256:ffc976246861bd4724a6e561d46446e59592b21c70bcb942114d9877e3f0dde3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.179@sha256:fe81799e153ffce3ce96d24b27d9bc2dff79a04e7bf12b1e7e180f8165fef00c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.179@sha256:bf7e1f6316cf4c6b46e9242153bc814e23c6231b2d75f421963ed07bb35cad22` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.179@sha256:3f9280352589354fe110d7c0ac738e51888897fb079d780092cb4fc4147f6e15` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.179@sha256:3f9280352589354fe110d7c0ac738e51888897fb079d780092cb4fc4147f6e15` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.179@sha256:2f5095933829d27a7b27b10b760978f54f9c7bba79f389351b9aaad0713620ce` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.179@sha256:a5929156e8a9b3059e2f697f84661557a3dc30adac3a6f4c41d16e3dae63a7bf` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.179.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.178

<!-- source-commit: 8eba1b4a29d81160f429783d68ef99d44f00b277 version: 1.0.12-develop.178 -->
Published 2026-12-23. Archive SHA-256 `9e2bbec1d2055887209dead6762d631c84ea7ba689d6ea503531cffc6bf11138`.

- Change: Add "Other" answers to both Farmer intake forms (#543)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8eba1b4a29d8](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8eba1b4a29d81160f429783d68ef99d44f00b277)
- Changes since 1.0.12-develop.177: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3cf7e7ff8ec9bbb7add4e3bb03933cd309ae5bc8...8eba1b4a29d81160f429783d68ef99d44f00b277

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.178@sha256:6766239f6c86616c67eeb151590355abba294a093637390ff180abb7be986549` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.178@sha256:aa150e0030f78768912757e94f0f087a356a5dd575749f88a16e91726231dc5c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.178@sha256:efdb25d8daedeba55966a0055f4103ed2c3bd47ef9c7e6d25fa6627baf0b56eb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.178@sha256:7f273971bd37a9b223f233636a1771d6dba96a4e8219a56bf8ff089d2911f4f5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.178@sha256:7f273971bd37a9b223f233636a1771d6dba96a4e8219a56bf8ff089d2911f4f5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.178@sha256:2b6f7af14caf1c3eecf9c7c7dae974c6d3dcfd05b9b54be38f0f12c2624c4636` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.178@sha256:e1e4e77791d54272c01886c0efdcb317b8d6b14f3709be048f3b54e719391460` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.178.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.177

<!-- source-commit: 3cf7e7ff8ec9bbb7add4e3bb03933cd309ae5bc8 version: 1.0.12-develop.177 -->
Published 2026-12-23. Archive SHA-256 `113529247ba2c278827d4256f261187e3ab3b66b2065e77dc29238d06e840419`.

- Change: Correct the registry developer guide and skill against the code (#547)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3cf7e7ff8ec9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3cf7e7ff8ec9bbb7add4e3bb03933cd309ae5bc8)
- Changes since 1.0.12-develop.175: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fc35c5a16e5b3072710001a18bcf41999ed800eb...3cf7e7ff8ec9bbb7add4e3bb03933cd309ae5bc8

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.177@sha256:5be3aa2e7898064aec7c4d333842e19568fce5a9c43b952fc9c038783b2d75cf` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.177@sha256:2b33bd6c3653889556ef5b6bad6754970a7d8d5623a7d61a862082b3728fc770` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.177@sha256:8a2367fe1806f6498fc915885687646b43acdb1b4ae5ad18f884e88f94c63ff1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.177@sha256:e234466433cdd7fda5aec7c06e9a283cd751d78d7793532ea5f3496fcc01831a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.177@sha256:e234466433cdd7fda5aec7c06e9a283cd751d78d7793532ea5f3496fcc01831a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.177@sha256:f304542be8b525c2d3bd0ae3d50aa577a2904020fc11aaa760d67ba883d3c843` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.177@sha256:d7712cc5ea1744dbe9952e9ef2e72b7b695919f021849085268e4cb3c3a869d6` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.177.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.175

<!-- source-commit: fc35c5a16e5b3072710001a18bcf41999ed800eb version: 1.0.12-develop.175 -->
Published 2026-12-23. Archive SHA-256 `2c43a2cb6e7e9bc74803ad890d61f53bc917e803f408aa82d4a9e54ff42dc716`.

- Change: docs: link the register development guide from the root README
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fc35c5a16e5b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fc35c5a16e5b3072710001a18bcf41999ed800eb)
- Changes since 1.0.12-develop.174: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6a934a13e1e140100227a794c9d4237f1cda89b6...fc35c5a16e5b3072710001a18bcf41999ed800eb

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.175@sha256:c6a17cbc05b373ca597c370cbabc728d2cd63d9fc85fadbc6ca2f392abde0b66` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.175@sha256:784ae18d3f2dae7f28bb25acf57bc9a997b4c1c29052dac5d2ac0c4640cf75c3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.175@sha256:b77982e78c892e428f71efbb832a789fb310917c251baa80f67845ccc57d714c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.175@sha256:60e1dd1794d46bf0600ead859227751d6307daf3b01924ca22575de162c0c342` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.175@sha256:60e1dd1794d46bf0600ead859227751d6307daf3b01924ca22575de162c0c342` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.175@sha256:755e30fb6bee811b9e045812f82112d75eef9541c6519f4c8af2e1cafc03a9e8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.175@sha256:a71978dc622cf07c6b6bce18877cd8860355297959fa3394055819eeb7de6151` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.175.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.174

<!-- source-commit: 6a934a13e1e140100227a794c9d4237f1cda89b6 version: 1.0.12-develop.174 -->
Published 2026-12-23. Archive SHA-256 `628d4f53878c357f9805ecb383c271dfaa175d743e49ef11cbe6262693bf1586`.

- Change: docs: add a developer guide for building a register in this extension
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6a934a13e1e1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6a934a13e1e140100227a794c9d4237f1cda89b6)
- Changes since 1.0.12-develop.173: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/9c7b3e2b3a38cd100cf232d0b383f6d76b7c3b4e...6a934a13e1e140100227a794c9d4237f1cda89b6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.174@sha256:ed53879f982e3d4a5bb07c928f225e1c1caaea1c8b837438a6721d3a2c4b722d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.174@sha256:272d4ef765618d675476c6084a20329759e19164c733cb92fa1153536542fefe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.174@sha256:1fbab376d221643977896a5519a84486eb8131e06980d7b8df428df6aa68f925` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.174@sha256:b1ce5301f2e0352875b5ad560c715c7e9a9729256e7b5d26f9a551bc64f09913` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.174@sha256:b1ce5301f2e0352875b5ad560c715c7e9a9729256e7b5d26f9a551bc64f09913` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.174@sha256:cfe9682717d7496af6f85537170be508eb877295a2f11dca42dadc19d0abd707` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.174@sha256:5ba0c1c65810001c4f724013a9fcd7bbf7665340db961f423e103df3cc3aa4aa` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.174.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.173

<!-- source-commit: 9c7b3e2b3a38cd100cf232d0b383f6d76b7c3b4e version: 1.0.12-develop.173 -->
Published 2026-12-23. Archive SHA-256 `f92e7cbea5e83cfeb84af0b1ca3688028fe1e5fff7503dcd23e50ed213a943d8`.

- Change: docs(skill): add building-a-registry/extension workflow to openg2p-development skill
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@9c7b3e2b3a38](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/9c7b3e2b3a38cd100cf232d0b383f6d76b7c3b4e)
- Changes since 1.0.12-develop.172: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c3d46ea30731987e7cdda412eb3640fd1510aa0d...9c7b3e2b3a38cd100cf232d0b383f6d76b7c3b4e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.173@sha256:9f02d984d7a31c34ccf4898457eafd4ea7cdc129c5bab6eb31b57e18269d00e9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.173@sha256:2755c9b9766bda7282bd8d4d6b639977ec892739bca91fb49a87c1aec54c96ff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.173@sha256:c6657d1d244a72859e33cfc9d603a799b36d54dce26ea637afc9d2b01223ef6b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.173@sha256:20535706491a1e8cfdd821e32124e04f1632a492c1cfc384e6a039b7e017e49d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.173@sha256:20535706491a1e8cfdd821e32124e04f1632a492c1cfc384e6a039b7e017e49d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.173@sha256:e7cd2438656c965a7a039e32ce7dc1a2aa422912b096f3e276c0554803e90f4d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.173@sha256:55f2e24585b68bad419755c020383bc67c0b15c42a12b2e8b1e9e4fc569f8e69` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.173.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.172

<!-- source-commit: c3d46ea30731987e7cdda412eb3640fd1510aa0d version: 1.0.12-develop.172 -->
Published 2026-12-23. Archive SHA-256 `de2c45503188c98a5fc0186f176c22ad1b5684d04e5e060041e1fb4da6b61b6b`.

- Change: Show the OAN logo and tab icon in the staff portal (#542)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c3d46ea30731](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c3d46ea30731987e7cdda412eb3640fd1510aa0d)
- Changes since 1.0.12-develop.171: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6c8d3d14474c5be871105aa1a02ed1ab3745e4cc...c3d46ea30731987e7cdda412eb3640fd1510aa0d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.172@sha256:e0331c58b317d4a63f1158d9765b2ab602935f58987ec147f372afa1728ba938` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.172@sha256:1a6fa2df054e81f1e5f093383b68bcbfaa605305b67b4be78f9423c6596155f3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.172@sha256:3fda3449bb741bc15f0b68720cc775b118505ea8844be802a911d2655a3235f7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.172@sha256:f8cd128d49c8a861e51b244a9fd74c06e91e53c08627aa3bedb2ccb0f7b6deb0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.172@sha256:f8cd128d49c8a861e51b244a9fd74c06e91e53c08627aa3bedb2ccb0f7b6deb0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.172@sha256:1233e9d8964657049b894e9b7d4e8d37f7c5fa50cda4138167b2adaac922d308` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.172@sha256:18da3341d2647188d7843805dfad7cabf5a77a8a56d19669a2be984a6cde125a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.172.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.171

<!-- source-commit: 6c8d3d14474c5be871105aa1a02ed1ab3745e4cc version: 1.0.12-develop.171 -->
Published 2026-12-22. Archive SHA-256 `db91c849117b3ea1d802d5b05e338650af124da1b39bc6aca4965faf704226a4`.

- Change: Remove the Fayda ID verification card from the record, move PSUT to the migration fields, always ask about other farmers (#541)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6c8d3d14474c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6c8d3d14474c5be871105aa1a02ed1ab3745e4cc)
- Changes since 1.0.12-develop.170: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/9ee4ffe67adbef9a3f0987e2c5d8a592bc091a71...6c8d3d14474c5be871105aa1a02ed1ab3745e4cc

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.171@sha256:1dce078b7863428970c2f3e08227760a2956ec24bd3cbb96f58fe856fb32da26` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.171@sha256:4ebfaa7c822ca2a6153e58e8f49c5d546c1c08f9e35cb80872f826448348d7f5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.171@sha256:29c6ff0f6caf3a2cf8e34f81e0abcbc2f55e6be073e257ced3d710245e0bee09` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.171@sha256:ba7c7c09ea8f20ddeef1a86da4fdea6c478196a45e648533a041b3114923502e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.171@sha256:ba7c7c09ea8f20ddeef1a86da4fdea6c478196a45e648533a041b3114923502e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.171@sha256:812f233844aa38acbb2c11f65c106eec402c6a17cf21e712281a91046da76658` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.171@sha256:c947ee5e006b1ac739245b1fab1052d69a74bb1baa4b0bbc954d87b18625a7f8` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.171.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.170

<!-- source-commit: 9ee4ffe67adbef9a3f0987e2c5d8a592bc091a71 version: 1.0.12-develop.170 -->
Published 2026-12-22. Archive SHA-256 `80b37a56cd8bbdae62079a84db7a948e763e9dd7b8f1a023513014cc74937fa2`.

- Change: Test the ID generator database the chart renders (#468)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@9ee4ffe67adb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/9ee4ffe67adbef9a3f0987e2c5d8a592bc091a71)
- Changes since 1.0.12-develop.169: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e7f8a2f9aca6b841e04afc5f06ef0b192a59b301...9ee4ffe67adbef9a3f0987e2c5d8a592bc091a71

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.170@sha256:59ad1a43756dda29c5916be5683d4f8e1bea0508470eca1f6608a0202d1aa6ff` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.170@sha256:65fbee6d59f81e777cd1007dc2d60b18e98d47fef033d78544caa248bf31329c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.170@sha256:130bd9f328fa7cbcd59ec944e2660d5f0b9c7b0210e8a2fa5daedfcebc1ccf9f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.170@sha256:29f27df83d5e875d3ed8853f3060e14eb8faad679d4dd1ef3d7aec5d2fcf2289` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.170@sha256:29f27df83d5e875d3ed8853f3060e14eb8faad679d4dd1ef3d7aec5d2fcf2289` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.170@sha256:508acdd8cb5b9c1797aa1b80ed229a59f9af0cb6594856118b819f0212f14066` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.170@sha256:0e65e8bc1add9ef57a53e490b7e70f48a38ade20173e7daef712bd2979103c3d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.170.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.169

<!-- source-commit: e7f8a2f9aca6b841e04afc5f06ef0b192a59b301 version: 1.0.12-develop.169 -->
Published 2026-12-22. Archive SHA-256 `0019ecc76619e4050079a5118575ffbf4ffde30a8b11fa695ed2960e701f9fdb`.

- Change: Name the Fayda number "Fayda Alias Number" in the Farmer registry (#539)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e7f8a2f9aca6](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e7f8a2f9aca6b841e04afc5f06ef0b192a59b301)
- Changes since 1.0.12-develop.168: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8696f0d5f4f7706bf4583a0ef815f6d438eaa88d...e7f8a2f9aca6b841e04afc5f06ef0b192a59b301

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.169@sha256:0ac4eacc3c575e9599916ff3b0dabd7bc8f52b61a38f1661c581d3f5af094d1c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.169@sha256:b4fc29e49ad99881a4940168a69b391a3a58dc51a0b5b0e32f8b905a8ae1b66a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.169@sha256:82486f2428182cfd1f9237e230bd4d5a66fc323455ba93815c73a2a85e8fcabf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.169@sha256:04baf00c3f3ba9bdf0a0e8965d3d92096032f77e08ad8b5d1d65c5c65c4e147b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.169@sha256:04baf00c3f3ba9bdf0a0e8965d3d92096032f77e08ad8b5d1d65c5c65c4e147b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.169@sha256:094c62d975619039b24cd228450f3214f1b0d7d561069f1ce936d6fafacc2916` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.169@sha256:b9546ca5f9f971a7b2f94f7f1b770120dec8abd5726517b64e2fb7dd4adb8edd` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.169.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.12-develop.168

<!-- source-commit: 8696f0d5f4f7706bf4583a0ef815f6d438eaa88d version: 1.0.12-develop.168 -->
Published 2026-12-21. Archive SHA-256 `524e8df1a07dd0d566ac3e524bc5c39175c7185aeff014851dc4677997cbdb6f`.

- Change: chore: bump release version to 1.0.12
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8696f0d5f4f7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8696f0d5f4f7706bf4583a0ef815f6d438eaa88d)
- Changes since 1.0.11-develop.167: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/cc6b27ed5c25aa5f9380e3df1f8393e04887a038...8696f0d5f4f7706bf4583a0ef815f6d438eaa88d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.168@sha256:001257022530243c6d763a8ccbbc121fa3b7a6385b7224ef4281aa106add87e4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.12-develop.168@sha256:8fe12439e6ccd0f664c25f4442214c8a1928785d0285fdf3e9f034a900cc6ec2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.12-develop.168@sha256:0031af85d38abc5da0ca25ad9a21494aa7ec52710592c1d89f4601b73b8cb0f4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.168@sha256:56564348ec5f735f341cf109bdb5287aad1e2c3fd159d638da53344d57058bd7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.12-develop.168@sha256:56564348ec5f735f341cf109bdb5287aad1e2c3fd159d638da53344d57058bd7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.12-develop.168@sha256:b0240d29e05a38ea53a98c05c4e750c31002d430521e976690f272c868c18924` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.168@sha256:27640b15bda9d05ec677bcc211069b704efbc7e06ace1da3501c855129516949` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.12-develop.168.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.11-develop.167

<!-- source-commit: cc6b27ed5c25aa5f9380e3df1f8393e04887a038 version: 1.0.11-develop.167 -->
Published 2026-12-21. Archive SHA-256 `567844034e135ea94066c5be6abd8d766230d049973b877183872d654b567684`.

- Change: Align Farmer deduplication weights and birth date matching with OpenG2P docs (#537)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@cc6b27ed5c25](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/cc6b27ed5c25aa5f9380e3df1f8393e04887a038)
- Changes since 1.0.11-develop.166: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fdfec13b084d7967fd83bb687cab701acf34be3f...cc6b27ed5c25aa5f9380e3df1f8393e04887a038

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.167@sha256:fd284fea9db71dac4bbca5634cfa85888aef90870391c4a2c4f9c7777bcb53d1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.11-develop.167@sha256:278180c35955ccbfb9c072ae8d07e37cc49400836d99a508de26d9cb606aafdd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.11-develop.167@sha256:83afe96bed9dcd7084cb26ef6c6b5317d522dc31a27a2b812aa95e6ef69990ff` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.167@sha256:bbe3f0274339b27441b55af5a867a459fb601f22bf3aa67d5edc461a3843434d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.167@sha256:bbe3f0274339b27441b55af5a867a459fb601f22bf3aa67d5edc461a3843434d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.11-develop.167@sha256:87e54cff11ca14d996ab78291ccc83bb1b08bd004f4d2d4250d56813425d20fe` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.167@sha256:59e8eb5a5baa8baf9b5cbaa00e1cb719fcc67249235571a60e299c90a7216c1e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.11-develop.167.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.11-develop.166

<!-- source-commit: fdfec13b084d7967fd83bb687cab701acf34be3f version: 1.0.11-develop.166 -->
Published 2026-12-21. Archive SHA-256 `30351e4e6690e713ba167e7219d164d163c984e7b21e10cbc6d6424e9f74cfd4`.

- Change: Drop the default answer of Other land owner so Next accepts the choice (#536)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fdfec13b084d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fdfec13b084d7967fd83bb687cab701acf34be3f)
- Changes since 1.0.11-develop.165: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7056a4cce6d941640ef72c2ca3b52b2c8b1f4a73...fdfec13b084d7967fd83bb687cab701acf34be3f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.166@sha256:c1f6a3b1c52975029672cc5cabae558236e8aaf0dc28bb2d5f098851819e295f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.11-develop.166@sha256:b750b10bc60d04f9f265ab966867c80d92513c401fce1d17307be3fd0c5038a7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.11-develop.166@sha256:15cdbe33596b630051652c7933c09144df25553b67ac4f86f83ec5c696a99371` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.166@sha256:c46005a68d94ad767503d860e359705d9775a89841ff99d5d8d484288074cab7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.166@sha256:c46005a68d94ad767503d860e359705d9775a89841ff99d5d8d484288074cab7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.11-develop.166@sha256:0a35a0318ac0bbca0a1a70f173b9d1314c713d0d56734d37533bce962f01c4cc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.166@sha256:1a35018787cfb807610b8bc5d9ebb72ce8c44bc88caa859799860f76b39c86b7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.11-develop.166.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.11-develop.165

<!-- source-commit: 7056a4cce6d941640ef72c2ca3b52b2c8b1f4a73 version: 1.0.11-develop.165 -->
Published 2026-12-21. Archive SHA-256 `b6695f9d66ff4dd7a4880bdca4292a5add63e8b2d30def8f4c32e8f1c6f3eed4`.

- Change: Show on the Farmer record what the intake forms ask (#535)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7056a4cce6d9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7056a4cce6d941640ef72c2ca3b52b2c8b1f4a73)
- Changes since 1.0.11-develop.164: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3a7e808c2006e2184689d5543b27c5dc88f934bf...7056a4cce6d941640ef72c2ca3b52b2c8b1f4a73

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.165@sha256:556bd938bb7ad2aa0532ba6869b11ab54f6face33e081a746103c767c6104b3a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.11-develop.165@sha256:f8ce946d21b896b040568d552e745ec9340a314604002e9086032dd6b850c25b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.11-develop.165@sha256:087fb153688057b76e3a44c4e28cfc6dd313043032d1b9c867a67b534bbe7f04` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.165@sha256:b886aee3a4e3dd8a91b7715920f8cc6a467c1c526bdb9d11e01c80bff0a29782` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.165@sha256:b886aee3a4e3dd8a91b7715920f8cc6a467c1c526bdb9d11e01c80bff0a29782` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.11-develop.165@sha256:806eb8ee61f3566c647950e793f31e16dd62ed9950a38bfcbe819be3e8bfa936` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.165@sha256:85c41a18b3aeee4f14c2073d1bf8515db58e3e346996e9b8d19ae78b5855f0a4` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.11-develop.165.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.11-develop.164

<!-- source-commit: 3a7e808c2006e2184689d5543b27c5dc88f934bf version: 1.0.11-develop.164 -->
Published 2026-12-21. Archive SHA-256 `d2382ee6799de7fbfff96fcb769f54431afc44d9b9f4d3cb12314ce2622b5d28`.

- Change: chore: bump release version to 1.0.11
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3a7e808c2006](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3a7e808c2006e2184689d5543b27c5dc88f934bf)
- Changes since 1.0.10-develop.163: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/780d5a0c6268074bc6bc2e5ba831cd32b825059b...3a7e808c2006e2184689d5543b27c5dc88f934bf

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.164@sha256:8d52dc68de247bae2fd5b86f0d06951b5b42e76ac6a1c33f352a49163439aab9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.11-develop.164@sha256:1041dcebf41ee3b5947b7192b70861647bd9e55e33c0f160d0190bafba78058e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.11-develop.164@sha256:229d4f0d27ff8694af2e7be3df72bccce11d5f5dcbefd358e37d2e5be1f212ca` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.164@sha256:86887629ef98dc0661d62db514a914359a9fd84662c9ae8a87232baca8cb7aa3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.11-develop.164@sha256:86887629ef98dc0661d62db514a914359a9fd84662c9ae8a87232baca8cb7aa3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.11-develop.164@sha256:81342527f1951c7c20c22fedc0a70bfc4427ae5d30758f669b8ddb00b1dcb64c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.164@sha256:5e3b62ce3900d2e1c822696acf0a30eee9b7d31fab02b43736c4c748c53fc842` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.11-develop.164.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.163

<!-- source-commit: 780d5a0c6268074bc6bc2e5ba831cd32b825059b version: 1.0.10-develop.163 -->
Published 2026-12-21. Archive SHA-256 `4b7666afccc2b63d838a71ef1a44154c145ba1b052577178e115e280ca19e2e9`.

- Change: Sync staging into develop
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@780d5a0c6268](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/780d5a0c6268074bc6bc2e5ba831cd32b825059b)
- Changes since 1.0.10-develop.162: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b241b04d35699cda8fa28173b2ad4f06c3f31850...780d5a0c6268074bc6bc2e5ba831cd32b825059b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.163@sha256:23dbbe6893a8c7f6b1543e15266ded0bd87bd0f9b1e3d0ae996311965895ba28` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.163@sha256:e4a984294f1f79a7836b039910649364446169891c82b5a0371a2d6ea6c9bf20` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.163@sha256:75f76920c3bf4565899dcdcb4a2afb94e0d9d1c68c2b489ea638d2bc507750b0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.163@sha256:5e8b1af8e94396805d34e41c8e26b4239960d72b88dcb4cf247c8d0b223c2d5a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.163@sha256:5e8b1af8e94396805d34e41c8e26b4239960d72b88dcb4cf247c8d0b223c2d5a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.163@sha256:79308488f4d62512fb7d02149275aad65fdd4e23ddf96869ca0ef3d391cee61e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.163@sha256:116d31f02995ee6d2f30285935740d7e67f544cfe62170d5399e9fd6bdb57427` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.163.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.162

<!-- source-commit: b241b04d35699cda8fa28173b2ad4f06c3f31850 version: 1.0.10-develop.162 -->
Published 2026-12-21. Archive SHA-256 `ab36566937f093194d1d26cdaa5a49cc57df75b9f93d902d1bf91e22ae63f6b6`.

- Change: Make every field optional on the data migration form, except consent (#532)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b241b04d3569](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b241b04d35699cda8fa28173b2ad4f06c3f31850)
- Changes since 1.0.10-develop.161: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/405ff58c05e775850b705f9aa44f383a02525dee...b241b04d35699cda8fa28173b2ad4f06c3f31850

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.162@sha256:324df8a535c8dc3b2dc4fa571400df48bd71ba9f26c06846a9eae270ca6ebc08` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.162@sha256:b358084088c9c0392e4f68b0d8353c2e69537239e9a27b71822609bee261947b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.162@sha256:abb71306ead5b3238d7e9e09b82df82811330ac36d0d476e2871e5d17175405c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.162@sha256:717bd4affc650f3ac7ce9aa738c902b28c5b4bad3dd61bfdf5f420e09e55137c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.162@sha256:717bd4affc650f3ac7ce9aa738c902b28c5b4bad3dd61bfdf5f420e09e55137c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.162@sha256:c3759fc3ca9eed3b7057138e0b81c24e53c1f45d8b9347b1fc4305bc075c9f32` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.162@sha256:18ee221fed13c4d773686978c501fb33be5c7ed6b67c7b842e20278914d5575e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.162.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.161

<!-- source-commit: 405ff58c05e775850b705f9aa44f383a02525dee version: 1.0.10-develop.161 -->
Published 2026-12-21. Archive SHA-256 `a2d44904d236079ebe2747de3160f336b326bd2fd04f718e5b9fa0d85929f484`.

- Change: Include registration_date and record_status_reason in farmer profile notice (#533)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@405ff58c05e7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/405ff58c05e775850b705f9aa44f383a02525dee)
- Changes since 1.0.10-develop.160: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/70088c52b1bbbfaa20c06c546ff10a741f247834...405ff58c05e775850b705f9aa44f383a02525dee

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.161@sha256:70147b4166fe89a31b681a6efa79f2dc936ff72405365ff52b3b245c810c0446` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.161@sha256:52b771cf8c3de696623cd211840df91c7eac5065af37ae8e861cd8f302f7e920` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.161@sha256:41080963f8e5bfced90e7088b0914f67442cc3a63da403d20169fc1e369b888d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.161@sha256:7d9267cd738f97399b8e94cd1b64bad8d38845eed8e28ed6957136cc955fbf17` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.161@sha256:7d9267cd738f97399b8e94cd1b64bad8d38845eed8e28ed6957136cc955fbf17` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.161@sha256:4f80a69bc157595f63c5ade7d9770fe93484cc9ba4b4de8f9f0cc6de98044769` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.161@sha256:9ac9ccfbf630ddcf097ac9f2d806b7ab39f982404c7de95edd3cb50871d0cc39` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.161.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.160

<!-- source-commit: 70088c52b1bbbfaa20c06c546ff10a741f247834 version: 1.0.10-develop.160 -->
Published 2026-12-21. Archive SHA-256 `91d06f263e46a8650f01dd01fb7de33625b304125b436c553e7faa192a0f4c90`.

- Change: Emit only ten-digit Farmer IDs in DCI templates and use them in sanity tests (#531)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@70088c52b1bb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/70088c52b1bbbfaa20c06c546ff10a741f247834)
- Changes since 1.0.10-develop.159: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/18c285e8104e954c7ded9ccf777e6a42f41b754c...70088c52b1bbbfaa20c06c546ff10a741f247834

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.160@sha256:41db38cf87efca3fadd5eb5266007f6f03acff414e79ed835eb2237c01c68d61` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.160@sha256:15acbcbff71ac5fcaf37f13dde0e4dc78b8ac45bd2c127505a34c258f09f8877` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.160@sha256:882e75b05b07be23f54fbe49d4f36286ae75edfca62b52b81b77035b29ab2292` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.160@sha256:521dab79a65c0e3bcb133087def10978e1c5f203ae59f841048e42c1ec971a03` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.160@sha256:521dab79a65c0e3bcb133087def10978e1c5f203ae59f841048e42c1ec971a03` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.160@sha256:7d9372c126bfcfa7bb438d77bf43ea8648efd115e265f5386e4cb12c4f386572` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.160@sha256:7d1ffac6541d38990d7aa7459c5c48db21e0f4afb1140e11e731c122f52bb063` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.160.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.159

<!-- source-commit: 18c285e8104e954c7ded9ccf777e6a42f41b754c version: 1.0.10-develop.159 -->
Published 2026-12-21. Archive SHA-256 `9df953b4f93ecc8ce4da18b27def368577e391f6c1453d173ebbea0206642b04`.

- Change: Fix intake layout findings: Personal Information rows, short labels, … (#528)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@18c285e8104e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/18c285e8104e954c7ded9ccf777e6a42f41b754c)
- Changes since 1.0.10-develop.158: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8f42fc87b1bb190cc6da57e16756e97f3c527efd...18c285e8104e954c7ded9ccf777e6a42f41b754c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.159@sha256:532c97f96dbdddfdb314b022055e43026cfeaa014574d30722986573217cd43a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.159@sha256:becaefc652733a02caadb05f9277601af226768bb074b683a977666dd3d26b06` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.159@sha256:564d51af8b4d62c5260ae8133b993e16ab8d0f6596852596b7e2c28700ffc39e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.159@sha256:308cd9d9b8798037c05699e8d437758eb578f9abb7e03a239be5c043944bda58` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.159@sha256:308cd9d9b8798037c05699e8d437758eb578f9abb7e03a239be5c043944bda58` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.159@sha256:5f92d0b55260fdec34479618e18b36972fecdde3b1fd06661a57b62661b92e5e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.159@sha256:7cadf426c04852114c0d95ea02cdcda2eab6bac08da8041b9f5112658b2f1ed9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.159.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.158

<!-- source-commit: 8f42fc87b1bb190cc6da57e16756e97f3c527efd version: 1.0.10-develop.158 -->
Published 2026-12-21. Archive SHA-256 `09dab55a8f3c76390c01d1882b11dfaa43cdd0421a2a6ab9fd5c181ece2330be`.

- Change: Register the Farmer outgoing topics after a fresh install
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8f42fc87b1bb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8f42fc87b1bb190cc6da57e16756e97f3c527efd)
- Changes since 1.0.10-develop.157: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/cd386f5c11de8877d85eede620b9322d6986edc0...8f42fc87b1bb190cc6da57e16756e97f3c527efd

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.158@sha256:dd01e170c9622fda45448cef1d6b27b16eb7c1e431d56ba41b88836589ddd681` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.158@sha256:741329c8e512556338e680620ad2d9b84220ef015d258dd186f0787a865b857b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.158@sha256:4657f2b1851f28056cffe84c42c67dd2b03027289d4c087913614788fe77f39a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.158@sha256:8defcc1ffb0754f9c617be4a4075785aaad780f62fe03b59eb92e278596a0287` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.158@sha256:8defcc1ffb0754f9c617be4a4075785aaad780f62fe03b59eb92e278596a0287` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.158@sha256:a7d61f20d70d91e823a9363a644f4b8d6c2f556be72738571ed278e0baa3bc6d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.158@sha256:2d489133085fd19b03c77a54eac9c4f92ca45fd0eb971a3eae9fca0326d6451b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.158.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.157

<!-- source-commit: cd386f5c11de8877d85eede620b9322d6986edc0 version: 1.0.10-develop.157 -->
Published 2026-12-21. Archive SHA-256 `c9d70c0e6bd92fb866be87e0f6d6f976f023d7d6c1cedc90c2ce26602912bffd`.

- Change: Cover partner signature and connector TLS verification (#529)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@cd386f5c11de](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/cd386f5c11de8877d85eede620b9322d6986edc0)
- Changes since 1.0.10-develop.156: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4ee01277f9fc657cc4c103a759f25210d5a68d9e...cd386f5c11de8877d85eede620b9322d6986edc0

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.157@sha256:78cf85e7e2d4408ebb2328c905eecf9524c133cf0adf05764666c17fe1db24b3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.157@sha256:e010585aee4b78b811ff4b686343b4efb309f2998bc1db1016f341b793bf0292` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.157@sha256:6dd8064d00e723b33d6b9e6c4178a67bc2f50fbc50f41e2a96377300a5ccab8e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.157@sha256:2c14c6ac25a121477b8fe9774df74a027d9420298c7179efe294e9a934c2f2d4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.157@sha256:2c14c6ac25a121477b8fe9774df74a027d9420298c7179efe294e9a934c2f2d4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.157@sha256:195d28e7e24607561dfd32c6ddb32f9ea6499df0429d29be26ce25ea0e2ff131` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.157@sha256:537a3b9886cdf2903961d32cb0f2d2aed381c6cece542985dab19d8b5c82e893` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.157.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.156

<!-- source-commit: 4ee01277f9fc657cc4c103a759f25210d5a68d9e version: 1.0.10-develop.156 -->
Published 2026-12-21. Archive SHA-256 `e2e48aadfcc4fecc2ca231ed78510b063eebba1637b1b5844cdf1dfe14386487`.

- Change: Remove the performance testing tree (#482)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4ee01277f9fc](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4ee01277f9fc657cc4c103a759f25210d5a68d9e)
- Changes since 1.0.10-develop.155: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/90a39d1ed562c35e275fac67a93ba273437bc16c...4ee01277f9fc657cc4c103a759f25210d5a68d9e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.156@sha256:60c8a0124d96d4e57ade4af01041dea3cb412b57bbe5a55c26eadd37e4a82197` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.156@sha256:61203df2d1138d8c1825901574310c525c424d620efefce4a340feefffd4a4f9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.156@sha256:4025ff37f9c71219b7b124d0c00bb6b62163f5f7d49dd2fbeac516c9cc7876f8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.156@sha256:b17dd4ed28d4e1682a10b0cd0e7fb52bfb973f399c75bd0adf41ee0eeccd35fc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.156@sha256:b17dd4ed28d4e1682a10b0cd0e7fb52bfb973f399c75bd0adf41ee0eeccd35fc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.156@sha256:bf654ca91d74f0dd5c4b97a3fcc14dbc7cb2eaa13985603105df4de2b9232b4a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.156@sha256:05d1b85706ec4a860af70f67d72e1ca4d8244c834b78cac5ba0dd0757d01f3cf` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.156.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.10-develop.155

<!-- source-commit: 90a39d1ed562c35e275fac67a93ba273437bc16c version: 1.0.10-develop.155 -->
Published 2026-12-20. Archive SHA-256 `455afb960730d0f3c4b6da039e0179fd17c3633c101a85a8a660d02fd06f979a`.

- Change: chore: bump release version to 1.0.10
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@90a39d1ed562](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/90a39d1ed562c35e275fac67a93ba273437bc16c)
- Changes since 1.0.9-develop.154: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1be09832c7a02956f9bbabc6512c74ed27218d71...90a39d1ed562c35e275fac67a93ba273437bc16c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.155@sha256:7a66da221d68ff9af3f67373d5e122f075316d39273dba8845c451f76324c592` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.10-develop.155@sha256:2b7d6b6e4dee514a7340748b412dd250e0803570358450d9e8a54a5b5e7cc0ff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.10-develop.155@sha256:401f52170de1150aea40d4d26cae357e3871fbf6554f43928dafc6bbfaea0c62` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.155@sha256:ebe25df7b6176299927e44954a9c0c4b2cd5fbdc3f533624bfe91df2643e235f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.10-develop.155@sha256:ebe25df7b6176299927e44954a9c0c4b2cd5fbdc3f533624bfe91df2643e235f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.10-develop.155@sha256:6baa1ae32e1e6462417b4b3967f791b276717ae1d5f383595dd32794faa2b2b9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.155@sha256:cee9a76eb31bab2353bf881588a6e48aa3a3fdbed76a3c6349da7848d764a61a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.10-develop.155.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.9-develop.154

<!-- source-commit: 1be09832c7a02956f9bbabc6512c74ed27218d71 version: 1.0.9-develop.154 -->
Published 2026-12-19. Archive SHA-256 `2feff99d2c607d2b83bcf297a54ec584fe3b11282accf9d78e116c54978ec3fc`.

- Change: Align the Farmer intake forms: one layout, photo and FIN details, Yes/No answers (#525)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1be09832c7a0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1be09832c7a02956f9bbabc6512c74ed27218d71)
- Changes since 1.0.9-develop.153: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d88c6927aa375b94439a6861f8b9ec16c5ee6a9e...1be09832c7a02956f9bbabc6512c74ed27218d71

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.154@sha256:e4da02d975cfc7324dd9421df81d461ede67a885ec606d7fb799e04fec69e8ec` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.9-develop.154@sha256:3d451bc6e26cad5863b0324817f83e160f45775a137de793accb838b8fa168bb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.9-develop.154@sha256:661d4f5c8883e073ea793286ebd0c1671fa29a86dc5b3bf27684474804445596` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.154@sha256:a626ee140b53a82a9cea5cadbe7ebb798634d14423ec438239f44939c168ece5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.154@sha256:a626ee140b53a82a9cea5cadbe7ebb798634d14423ec438239f44939c168ece5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.9-develop.154@sha256:cf5cc9f68f58749c1800d4969b7579124b2cf027241feb3d181a77019d729bc4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.154@sha256:46250f7fcec60389751f669d8c9cb9d024c55d6ff47f3f85d940b6ca6f6d0505` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.9-develop.154.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.9-develop.153

<!-- source-commit: d88c6927aa375b94439a6861f8b9ec16c5ee6a9e version: 1.0.9-develop.153 -->
Published 2026-12-18. Archive SHA-256 `8ce9401a26da8aaec924e25738a00200fb6ce055b1449e0fd3c3a5b2c503c399`.

- Change: Pick dates in the Gregorian calendar and fill the Ethiopian date at once (#524)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d88c6927aa37](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d88c6927aa375b94439a6861f8b9ec16c5ee6a9e)
- Changes since 1.0.9-develop.152: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/abe39ac991efa7c0bc29c34548796bcdcec6d278...d88c6927aa375b94439a6861f8b9ec16c5ee6a9e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.153@sha256:44e43c56fdb20cd4611a97eeb140e41d757fc33a20ccfd06919b43f5eeb06100` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.9-develop.153@sha256:2503d9862c3b932d8e59458f3619e886d25aa9c8e6bd78aeae132de60a3cf70e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.9-develop.153@sha256:e6d6b0c76ea260b9e58bf296912598da3135abeff0fb58a9bcb462ed768990c8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.153@sha256:9fd6870ae4ecd26593bf8e48b766dbe42c1f5af11d982ba6b94d65204ca23ee2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.153@sha256:9fd6870ae4ecd26593bf8e48b766dbe42c1f5af11d982ba6b94d65204ca23ee2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.9-develop.153@sha256:bc0aa35852ce3cc83eb055b6c0adee2d6fb94c6b8868e0e80ed1a72bb2f10b86` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.153@sha256:cf0015e5d969771e76c5e571b82581cd2ddea9480ab041a22a0ba231cc5b2faa` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.9-develop.153.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.9-develop.152

<!-- source-commit: abe39ac991efa7c0bc29c34548796bcdcec6d278 version: 1.0.9-develop.152 -->
Published 2026-12-18. Archive SHA-256 `95a3c9e717d15491c9f37414196a64eef9e0f12012e8856d85d2938bda3f2e35`.

- Change: docs(skill): add UI engineering design to openg2p-development skill
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@abe39ac991ef](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/abe39ac991efa7c0bc29c34548796bcdcec6d278)
- Changes since 1.0.9-develop.151: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/09e7c83e658a32a797317479b56e521325c6ee5b...abe39ac991efa7c0bc29c34548796bcdcec6d278

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.152@sha256:f99963d451b5cb5c66081027be87c4e2dc8acb1146a087937f2584469f4f44b2` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.9-develop.152@sha256:93be86bdd0c70b673de9fd26003fbff07dc05e4ca08948d02b6514a9ac5853b9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.9-develop.152@sha256:aa6f0cc1e79e712eb24fbf58034c42faa1e2bc78e0af008e74a842917c2eb952` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.152@sha256:04ac027c41e5cac21b852994e8939c5ef503a08039c5610092a6cfa8d02cd32d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.152@sha256:04ac027c41e5cac21b852994e8939c5ef503a08039c5610092a6cfa8d02cd32d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.9-develop.152@sha256:2cbfc793fcfae7f7cd0c267ebe5c0861f23d35d358327c34d05166daa39dc24e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.152@sha256:921b0817c9eb53442d3de89a82deff64fe53edfc5267e4a9d3c9c4b15f00e2cc` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.9-develop.152.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.9-develop.151

<!-- source-commit: 09e7c83e658a32a797317479b56e521325c6ee5b version: 1.0.9-develop.151 -->
Published 2026-12-18. Archive SHA-256 `cbf951fc783e92e51ef97e25c4dc6a906f5631ccb9885a3dba677e12f6e4dd70`.

- Change: Merge pull request #522 from simretyibeltal-commits/develop
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@09e7c83e658a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/09e7c83e658a32a797317479b56e521325c6ee5b)
- Changes since 1.0.9-develop.150: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7720fa4c15e73bcaac6636643694c739d2a024c6...09e7c83e658a32a797317479b56e521325c6ee5b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.151@sha256:1914d6ce6ff73394ed2f50bd4d2559bcdbfd0019decfc674df4210efa761c7dd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.9-develop.151@sha256:ff567b9364f48607969252d96ab7495622aeef4f5805c38e16d0eabb1d7000ef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.9-develop.151@sha256:883aeda5b70227d895238bad7dd3435db4e98d411701fa519e64d77da6046495` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.151@sha256:4c726d7e130498b4a6dbca5df415c341b172bc8332a0dc1ae3194263f677f20c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.151@sha256:4c726d7e130498b4a6dbca5df415c341b172bc8332a0dc1ae3194263f677f20c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.9-develop.151@sha256:8996fae27ee42bd577678e55e83095d4e1769ec90a2a4c83ef9d45e46f296de1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.151@sha256:8481db0611184539d73c077ec445676291011729571ce26960135ff29eb51911` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.9-develop.151.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.9-develop.150

<!-- source-commit: 7720fa4c15e73bcaac6636643694c739d2a024c6 version: 1.0.9-develop.150 -->
Published 2026-12-18. Archive SHA-256 `95288936743578d98b719d667053f236b64c500441314fb68d6cbf120235018e`.

- Change: chore: bump release version to 1.0.9
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7720fa4c15e7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7720fa4c15e73bcaac6636643694c739d2a024c6)
- Changes since 1.0.8-develop.149: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/74a516ac37d3803f4c6dfc044c2bcdee625404e7...7720fa4c15e73bcaac6636643694c739d2a024c6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.150@sha256:7a43139668a05353fb9ba7c821d0242973356acc4d3195a442e5506846256b09` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.9-develop.150@sha256:c58aeef65f3e7c7bc0d768b3874beadebde42b788205d231d0b9dac531a27573` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.9-develop.150@sha256:7302edb9de47e9149f082dd42f01362f86b99355da5e3a5e1df276315a1bd7c9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.150@sha256:bd9a4b8fc265a18a23df2637c70783139264bc0556ec93ec79b16b74efea3865` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.9-develop.150@sha256:bd9a4b8fc265a18a23df2637c70783139264bc0556ec93ec79b16b74efea3865` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.9-develop.150@sha256:c499fcbc452f87f60ad07df74f9b52737f26ba88134642cdede070328694c646` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.150@sha256:2a137c3a8ddb120c959e7cd7800c8ae8055fb00932406a09432efceaab40ce14` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.9-develop.150.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.8-develop.149

<!-- source-commit: 74a516ac37d3803f4c6dfc044c2bcdee625404e7 version: 1.0.8-develop.149 -->
Published 2026-12-18. Archive SHA-256 `a2872543841021105b84afc2fc1566e09e9ed4d22c613a055b2dfa7e37344e05`.

- Change: Merge pull request #520 from Centre-for-Open-Societal-Systems/staging
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@74a516ac37d3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/74a516ac37d3803f4c6dfc044c2bcdee625404e7)
- Changes since 1.0.8-develop.148: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e6297bc70ed944da6ef4de8cb66ce4aadcb67e38...74a516ac37d3803f4c6dfc044c2bcdee625404e7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.149@sha256:f2c6fa13df79523e7aa70c8e757a691a6fd430f759c3dbc4a8a7664b21741301` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.8-develop.149@sha256:c4c1226d6e06b3c8d11ed718bacb2e48f44d837407c659623fd0e1a70fc4f9e9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.8-develop.149@sha256:53375021603c7c9e79b8f32b08bca8b394fddad09194af0d7b9924ec978b2d81` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.8-develop.149@sha256:18b1a838d8bc9e9fa80cc7dcf6f4ae83fe009367f5d70629a653b5e0bcc87337` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.8-develop.149@sha256:18b1a838d8bc9e9fa80cc7dcf6f4ae83fe009367f5d70629a653b5e0bcc87337` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.8-develop.149@sha256:e817fac849c758aa03190107cb6574b801ff3d0af096e865d0c82e6f16fa51ae` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.149@sha256:9fc7b89ac7bd49237869e69147c5ff049285b8d5518929871c33a1f215d0e768` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.8-develop.149.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.8-develop.148

<!-- source-commit: e6297bc70ed944da6ef4de8cb66ce4aadcb67e38 version: 1.0.8-develop.148 -->
Published 2026-12-18. Archive SHA-256 `10155e695bcff4a429db7cf7687f52991dd5f3c837fcbcf17221c855d3629a16`.

- Change: chore: bump release version to 1.0.8
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e6297bc70ed9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e6297bc70ed944da6ef4de8cb66ce4aadcb67e38)
- Changes since 1.0.7-develop.147: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4a1f548eff5b658d53695bf82a987447bd83d852...e6297bc70ed944da6ef4de8cb66ce4aadcb67e38

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.148@sha256:3895270751980f2fae4115cf4f54b5a348cdef114f49fb0549169991ce771631` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.8-develop.148@sha256:3ac35664c8ade2c5501fa4f23aa0f17e7a3eef666cd6f9c71619bb0ceb3068c8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.8-develop.148@sha256:f37f8875839a7cac39f5c0dc479ce6b4167a2aed38e8a05d70473124d1dc0d4f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.8-develop.148@sha256:0ec8f11c96131c862536f7cb0d066e3bcc83754c108bb4d3cce4b347ffdfc149` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.8-develop.148@sha256:0ec8f11c96131c862536f7cb0d066e3bcc83754c108bb4d3cce4b347ffdfc149` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.8-develop.148@sha256:e9969cb34b65adb8fb404eaf2876342a9e0c7b14f4e392ec9e88891710d8e26f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.148@sha256:85aa3fc95305fccd541ca0caaab6ec99e4a4a382e72994534468b5b7d98b56d1` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.8-develop.148.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.147

<!-- source-commit: 4a1f548eff5b658d53695bf82a987447bd83d852 version: 1.0.7-develop.147 -->
Published 2026-12-18. Archive SHA-256 `7a7388136234ed2a197451e690d770b4417aa3a974a497981ee0b5207aff030d`.

- Change: Merge pull request #518 from simretyibeltal-commits/staging
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4a1f548eff5b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4a1f548eff5b658d53695bf82a987447bd83d852)
- Changes since 1.0.7-develop.146: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c76482f427e91441a705472a2edcfca0b584a1eb...4a1f548eff5b658d53695bf82a987447bd83d852

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.147@sha256:ff3354313f3722694567a8d802eb6859e54f76b4b984e1167bb70cda8157a1be` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.147@sha256:5de9913e89ae5d9e156f1c7e612642749c00ef8e44945f47444d35f5751bfe38` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.147@sha256:55652a7989d7b3e3e5f2b555429464bcc3fa5e1dbfc12558ab6dd03b3ca33791` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.147@sha256:ca074efeb542b4f9c44e808a991b3d934a10d033e53ff19eb0c2c43185ef8f22` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.147@sha256:ca074efeb542b4f9c44e808a991b3d934a10d033e53ff19eb0c2c43185ef8f22` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.147@sha256:793c868b59814446dc07124edf2c60fe75e9466d22e0ef7751ba4327673a8fbc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.147@sha256:af83c445aef9b04644dd3272f7250d12678ed362ce612625fb239bf7e4e24d0b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.147.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.146

<!-- source-commit: c76482f427e91441a705472a2edcfca0b584a1eb version: 1.0.7-develop.146 -->
Published 2026-12-18. Archive SHA-256 `e4c789f73436cd09c5230e911c1635ae94c9e08bc1e94eecfad1ac85877eb22d`.

- Change: Show the RID like the Fayda ID in National ID Information (#516)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c76482f427e9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c76482f427e91441a705472a2edcfca0b584a1eb)
- Changes since 1.0.7-develop.144: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/399a42a737d5ce54e6fd41cd47459866173cf285...c76482f427e91441a705472a2edcfca0b584a1eb

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.146@sha256:2e5d3c20d8cff82ecb17c5c0f0b8d3310730179c941cfd16dd1ea53ad2c401f3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.146@sha256:ae3361be63b74ea9edc78e259838519c3ad46445c25ba89d508090fdb2aea853` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.146@sha256:5ead3eb7ee50a76ea84d697eaf93fa6e3f0e3f70b080f39d9fa1dab6c01a5ddc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.146@sha256:98742e94d00af0e44b74039c4f052808ec425a4c4b01e911dd5488a5faf3c2d8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.146@sha256:98742e94d00af0e44b74039c4f052808ec425a4c4b01e911dd5488a5faf3c2d8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.146@sha256:273c8af9afa8fe179d5be79cf5405375c773789fe490f2a33ab0d6e75ce67c97` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.146@sha256:fbdb308fb9f8d9b6da6bf342ecd61e23c6541fa9f8b27bb45952b4e422c8c863` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.146.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.144

<!-- source-commit: 399a42a737d5ce54e6fd41cd47459866173cf285 version: 1.0.7-develop.144 -->
Published 2026-12-18. Archive SHA-256 `12361fa249e0e05ec01cb6212bc5ba6361ddbcf163201f9ff255698257296513`.

- Change: Merge pull request #515 from anteneh1621/fix/land_dialog_fields
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@399a42a737d5](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/399a42a737d5ce54e6fd41cd47459866173cf285)
- Changes since 1.0.7-develop.143: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/42f3103d4df0f726538cc08679751a92b87532a9...399a42a737d5ce54e6fd41cd47459866173cf285

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.144@sha256:bc61444be069bb98165c1fb4b3ae819a3d056e91a55948740402ac578c48986e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.144@sha256:1dd447cee95bad2ca9dd680dd1fb85ac6d5f12d6bdf2c3862ae399969e0ce160` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.144@sha256:adbc54583fa0f5cb0406f7bafb378f0ccb8481ddeced3971aaf682b0c2bdb672` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.144@sha256:31111ced9abda8d421cc889218f349a8fa3bf0aeadc4998df7ded44528939b3e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.144@sha256:31111ced9abda8d421cc889218f349a8fa3bf0aeadc4998df7ded44528939b3e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.144@sha256:71fc4a05e943f324627cf813430352947ad66f3c1b407e853402001ce9c23201` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.144@sha256:3e574d05949dae614fc9f11e237a96be16395a40e0e77fb933dad0219b082d19` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.144.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.143

<!-- source-commit: 42f3103d4df0f726538cc08679751a92b87532a9 version: 1.0.7-develop.143 -->
Published 2026-12-17. Archive SHA-256 `5fc966340148ce31cf2bbf5bdcb1fccfbe5302db9e6d45afe32d470fb95166ba`.

- Change: Label the land's year of acquisition as a date of acquisition (#514)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@42f3103d4df0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/42f3103d4df0f726538cc08679751a92b87532a9)
- Changes since 1.0.7-develop.142: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ca8479df39f09996df10b1ec9f35efe1e66ab9a4...42f3103d4df0f726538cc08679751a92b87532a9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.143@sha256:6ceb8ed3878729743f623545ffb2e834aa800d1f0f02757445dddb7136e285b6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.143@sha256:de05fa5105dab2cd1dace23439c2a9ef1a9415244dbaa338bdf2f1f0a8d3be76` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.143@sha256:10d0a79b332bb5d015efa3b7c4c8b76d3bf9aa53464b8df095e21cef14d2c873` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.143@sha256:7d19347af6b8aa7525e1002897a45a024e7322cfe6a4eed9c8c92e5945174335` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.143@sha256:7d19347af6b8aa7525e1002897a45a024e7322cfe6a4eed9c8c92e5945174335` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.143@sha256:7868a7da509c1a855ce74d239b72b6eec9082ef4c1938f2c93ada9f457df962a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.143@sha256:c7a1c690ce0737d4abafe7773e1265894b477af4c0e69a544bd49b2da0dfc6ae` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.143.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.142

<!-- source-commit: ca8479df39f09996df10b1ec9f35efe1e66ab9a4 version: 1.0.7-develop.142 -->
Published 2026-12-17. Archive SHA-256 `02fd451c67cc94abf7d478eeabbd804fd0ba379fb7227af89c2edaed510c789b`.

- Change: fix(land): label Date of acquisition and send dates from the sample loader (#513)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ca8479df39f0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ca8479df39f09996df10b1ec9f35efe1e66ab9a4)
- Changes since 1.0.7-develop.141: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bbd714bde23581405d630861a9b11656eaf7a46e...ca8479df39f09996df10b1ec9f35efe1e66ab9a4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.142@sha256:e1fc0bef0ccc13d4920d4151cfcfe3df7ba1e13e9f5bfb8ef1562edafeba18ae` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.142@sha256:cd535aeb067496c97a427f0f8360d1b4bab2e9858211537e20ff0a955226301a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.142@sha256:4913b47d1c34ae9ad235b5241ddc6fb7bd9c76340472aed60397d7fe1d2b56a0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.142@sha256:7fab7ac1daba84299af8b0c8df11eaccad627a77473813215be6bf3cf0e962ba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.142@sha256:7fab7ac1daba84299af8b0c8df11eaccad627a77473813215be6bf3cf0e962ba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.142@sha256:25348306c4d05591e8e976192137df877030be2244731292cd519767bcdfa897` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.142@sha256:4c9d1448b101f06360364d8e4129caa9fc97017625d456f7ffcff5528b5116ff` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.142.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.141

<!-- source-commit: bbd714bde23581405d630861a9b11656eaf7a46e version: 1.0.7-develop.141 -->
Published 2026-12-17. Archive SHA-256 `566cb1e1a0fe69566aa2e3a82e8742e4b50ec6f94ef4ca43d9d3e2667b237d53`.

- Change: fix(land): drop the dependent reporting views before converting year_of_acquisition
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bbd714bde235](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bbd714bde23581405d630861a9b11656eaf7a46e)
- Changes since 1.0.7-develop.136: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3e69e062bb51126a0e2f157733621522c0c76290...bbd714bde23581405d630861a9b11656eaf7a46e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.141@sha256:ea2c50cc59b7df9fb35189ba261b7b339c1729aef2bf89e2bcf9029bd61ba4e5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.141@sha256:da226ed9be66a1bba9e02b060c40a974720102e42df1f9f5fdd2835cef0be597` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.141@sha256:e767d0420eb6d89acbace1385a6b84cc2a14d52050f2397dfd4307d4ce47e0c5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.141@sha256:ca904c2e86b2bfeb4ad5cd9dfd7358e95d5ca410381b9911f4c45ab3d4ce611d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.141@sha256:ca904c2e86b2bfeb4ad5cd9dfd7358e95d5ca410381b9911f4c45ab3d4ce611d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.141@sha256:e7f9ac094945c9a35735bfa1bc6b10fd8ca3e5263e5dd3b824952b0b873b27b8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.141@sha256:06feae74354ccd2f1dce544d22cb583f232b53e574af2a2c03edb294108647fd` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.141.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.136

<!-- source-commit: 3e69e062bb51126a0e2f157733621522c0c76290 version: 1.0.7-develop.136 -->
Published 2026-12-17. Archive SHA-256 `208961fb2574df38ca2ff9ce42dc3e3b27b5b00ff57b181c1a18ee545fd33f8f`.

- Change: chore: track .claude/skills so the team shares the same skill set
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3e69e062bb51](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3e69e062bb51126a0e2f157733621522c0c76290)
- Changes since 1.0.7-develop.135: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3a5e215db4285a79786ea3e805a01ba09aeb106f...3e69e062bb51126a0e2f157733621522c0c76290

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.136@sha256:8b485eaeb0f4ddcf351c917a214239e4571f76fdb40583d2d40701df2f2874b5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.136@sha256:ddcd4088f5af79507e053312a5f96c9fcd85ff728fe0f66f3103b53f7a106fd8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.136@sha256:43e27961ce8f99f8529415d7fc4089383624a0f065ed8322d93a924ca2135b3a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.136@sha256:4dd92cbfd51978a9f161aa32eb79d18092a87da89c1303d102847ccb207c3a4b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.136@sha256:4dd92cbfd51978a9f161aa32eb79d18092a87da89c1303d102847ccb207c3a4b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.136@sha256:503dd2dc2ff1a1782a52430b591d93212e08a1bb373537d2b864b4664d9324fc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.136@sha256:aad5ae2c44a8543ed0c4a7726355d5061f6daa2ea52e91cad69f2a73014fb3fc` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.136.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.135

<!-- source-commit: 3a5e215db4285a79786ea3e805a01ba09aeb106f version: 1.0.7-develop.135 -->
Published 2026-12-17. Archive SHA-256 `f1f4c4de07eb1e757433d0a467ab2ed0916a9d3b2c44ddfed78449d2d4241e74`.

- Change: Show the map pin latitude with its decimals and the member ODK id in the Household members table (#510)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3a5e215db428](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3a5e215db4285a79786ea3e805a01ba09aeb106f)
- Changes since 1.0.7-develop.134: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1d70345c9ebaa5b67287444ca70e76e362a7fe53...3a5e215db4285a79786ea3e805a01ba09aeb106f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.135@sha256:cf0919fd9df780dc1f72e4650aae74d61ce9e2ec15e57d0fd17fd02d73db9a8a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.135@sha256:ad53f159822d4d4c25bcd76a6d090a0844f45c7876cd6aa076dff9acb3569157` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.135@sha256:3908d774b7bb4cc540c1726f4ef04922b9233809a83d2f8fb680df612bf5384a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.135@sha256:fa9df1154f36c63d345f90574ef0aab314c9a6499ca7871284ed82b6d8d8fed8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.135@sha256:fa9df1154f36c63d345f90574ef0aab314c9a6499ca7871284ed82b6d8d8fed8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.135@sha256:493241cf8ff5f0667abe6b97586258ce456e6055c4730452e6256e0100e9e07d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.135@sha256:d7c585fc91fcab94d93f683e674a5034750e2c62b74ddb4b82fc3bbf6f0d5323` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.135.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.134

<!-- source-commit: 1d70345c9ebaa5b67287444ca70e76e362a7fe53 version: 1.0.7-develop.134 -->
Published 2026-12-17. Archive SHA-256 `f237c4ca70e6449515cc8cc72000a2051ab6dc3855350d2fa5afe61e9f4238ac`.

- Change: Let an ODK other farmer's intake be submitted with the answers the form gave (#509)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1d70345c9eba](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1d70345c9ebaa5b67287444ca70e76e362a7fe53)
- Changes since 1.0.7-develop.133: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/99cc1f2b2de68d6b4a5c72184503a2b058b16659...1d70345c9ebaa5b67287444ca70e76e362a7fe53

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.134@sha256:5537c8ed303ec84d822fb5fb614a2ddd8645c0f3f4ffd13c69b570848d24d61e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.134@sha256:9ae5674bdebb78887043b02c9a03a8d7651f899dca6fc36ab83bee74e880f1a9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.134@sha256:d8e5b0b08e62c166a34508fe97e605e2a387e95bf73c941e7a6767f95d676153` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.134@sha256:bd7663d3984b75fbd2b35feb863780450d8cf03502ed5baadf98985fb901bb2a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.134@sha256:bd7663d3984b75fbd2b35feb863780450d8cf03502ed5baadf98985fb901bb2a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.134@sha256:617cc710a370e25c143f3a0a3d12f2eae52a031204bbd5995919e39d25c180ec` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.134@sha256:2fffa3bea609bec8a1858799ba74a013328cc3ba715e399955fa124d2bb01774` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.134.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.133

<!-- source-commit: 99cc1f2b2de68d6b4a5c72184503a2b058b16659 version: 1.0.7-develop.133 -->
Published 2026-12-17. Archive SHA-256 `be44d7174e4804b21a04f04b15fdeba5ef9e5b6faa5bb52aab18935079b3d158`.

- Change: Show the migration check fields read-only in the Data migration related section (#507)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@99cc1f2b2de6](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/99cc1f2b2de68d6b4a5c72184503a2b058b16659)
- Changes since 1.0.7-develop.132: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c03dfe80f40ce2af320b3b8fd83ed85c73261032...99cc1f2b2de68d6b4a5c72184503a2b058b16659

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.133@sha256:b7c83dd4504a201cb1eff15010ddf6b07130a45ec34a7a545683fd85a7ef5d54` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.133@sha256:f73ad7ee2477c1c769640977556deb1c63b212414bdf76b240f4ee0ee0bc2418` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.133@sha256:98f116af6f1cda421bf3b487983cd47ed2482656195686fbcc4d389e3af5c9a5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.133@sha256:4e2f391dde8ac37d3919b69481ed6059acc8c119d90c8b10343043230cd3181b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.133@sha256:4e2f391dde8ac37d3919b69481ed6059acc8c119d90c8b10343043230cd3181b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.133@sha256:96fe0e3e56b1cbeacd4c61e8141198a62e277786fce3ab1d46c0e6f38164b45d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.133@sha256:f2c58a949c66f86fa959684e2ae4a3159f105b528084318fcb71cec2e04fbcf6` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.133.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.132

<!-- source-commit: c03dfe80f40ce2af320b3b8fd83ed85c73261032 version: 1.0.7-develop.132 -->
Published 2026-12-17. Archive SHA-256 `e4af9a3d77fb52590234d1d381c32e77c59506423a1b00b6a80012f5888278b2`.

- Change: Add synthetic submissions of the Gen1 form 2.4.4 and run them through the ODK transform (#508)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c03dfe80f40c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c03dfe80f40ce2af320b3b8fd83ed85c73261032)
- Changes since 1.0.7-develop.131: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/800bbf966a32bc2624e1801c0f78342bed9a57ee...c03dfe80f40ce2af320b3b8fd83ed85c73261032

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.132@sha256:d4acf870613ec4be77b2da18bd0ead3a842749844e29db4b67d49d3891408587` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.132@sha256:11e83a3d5718097afebdbf05044081c50bb4a3e59656ce8b3310ac242d310318` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.132@sha256:b97cdfa197afe0f604ca72ba62e6aebdfc92eb00c9a5b4c3c5f22f5191e17a83` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.132@sha256:ee00611ff656dc1080eb113763c61eb1e8dc4f111f8898effd9c9c4f89c28eca` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.132@sha256:ee00611ff656dc1080eb113763c61eb1e8dc4f111f8898effd9c9c4f89c28eca` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.132@sha256:7480a282dcf1fa35b180b76dbc27f724a3ee058502d474f52cb5ef08e3befae9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.132@sha256:c84eb8d9f06aaa30b8fb78e12fdb391efdecfc0661e13f6890c7b0ec6798d04b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.132.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.131

<!-- source-commit: 800bbf966a32bc2624e1801c0f78342bed9a57ee version: 1.0.7-develop.131 -->
Published 2026-12-17. Archive SHA-256 `a5694d35cc76c560faa098cad3a5023c3611f44eacec405c610f78002f8b853f`.

- Change: Poll the Gen1 form farmer_profile_test from git in the dev connector definitions (#506)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@800bbf966a32](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/800bbf966a32bc2624e1801c0f78342bed9a57ee)
- Changes since 1.0.7-develop.130: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b8710ba2a2a7ad2e7b924f1a04c0a2623a305db7...800bbf966a32bc2624e1801c0f78342bed9a57ee

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.131@sha256:da1c61baa71e45b021b7f1e3e4066b36738a8150db20201bd46789555a87f25c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.131@sha256:0f884ba31951897ae4585252c2ebf3bc94fdb78a3208d4a3535f1aeb62df303b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.131@sha256:95c6011e78f605f77d8f130ee7eea5e29b5d2f7f530c580774505a4949be674d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.131@sha256:377e981a68cbf8e1972ca23f163f1b0c57164b1175af591366c6a6dfb91a5e6f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.131@sha256:377e981a68cbf8e1972ca23f163f1b0c57164b1175af591366c6a6dfb91a5e6f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.131@sha256:0981584be3fc1c6827cd380561877c2fd0b317f043f14c4e3eac206c6fb886e8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.131@sha256:da916a24a9cbaad504d90b91a88e1fae79557922dc42539e45f86afba755a303` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.131.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.130

<!-- source-commit: b8710ba2a2a7ad2e7b924f1a04c0a2623a305db7 version: 1.0.7-develop.130 -->
Published 2026-12-17. Archive SHA-256 `21eb454a9a998603d398a1f0b821c42bb8615ac6c86d24b288cd885df828cb86`.

- Change: Restore the Farmer odk_member_id column (#503)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b8710ba2a2a7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b8710ba2a2a7ad2e7b924f1a04c0a2623a305db7)
- Changes since 1.0.7-develop.127: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bd75fb31e98c9e94d1a8dc3c1362444fe8f315a4...b8710ba2a2a7ad2e7b924f1a04c0a2623a305db7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.130@sha256:c2007826e7f26f51b39c5b755818aa2fcedd7bb3c1be7f2be1592870b9d3a514` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.130@sha256:5be5cc4d74a8a3b995c2c5700f28c3acf9817ba779bc0e287b63ed1133620aee` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.130@sha256:aff0f55cac088656e5afe3d888cbe99428e3792b1635d8458a60b69c0ac1f684` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.130@sha256:312072c78bbaf8c5154bda5cf076d454cb2f9c0952983734156f41ca0489f5d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.130@sha256:312072c78bbaf8c5154bda5cf076d454cb2f9c0952983734156f41ca0489f5d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.130@sha256:4813af68b5020de9647fe54eb63be6b69d162641f6581c96c8c3bb5af15b129d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.130@sha256:ba1cfcd5461ea2c7a32ec9989c5287c19c42cb18ff583ca1860ca78f59fe377f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.130.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.7-develop.127

<!-- source-commit: bd75fb31e98c9e94d1a8dc3c1362444fe8f315a4 version: 1.0.7-develop.127 -->
Published 2026-12-17. Archive SHA-256 `c628e60d422f64526f124e4ed1f02f14f89d7b664f5990c610752765ab063ec9`.

- Change: chore: bump release version to 1.0.7
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bd75fb31e98c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bd75fb31e98c9e94d1a8dc3c1362444fe8f315a4)
- Changes since 1.0.6-develop.126: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/2a37e9e71975865021a383cfc1895c8894ecb173...bd75fb31e98c9e94d1a8dc3c1362444fe8f315a4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.127@sha256:cc19e85067fc8ae44f13734fc6375a475e007e6df078ea0c9068fd23a39930e3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.7-develop.127@sha256:0f6edf7ad6f4b1468c698ab9b6c0b006dff5c6ef9bb882b30ba8c3492fe71e9d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.7-develop.127@sha256:346a227a5e7a599207298cd773d32871ef122007c246f1d1831330df26798005` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.127@sha256:14591af2fe001d74fb60d45fc23384012d55e6c920946c4cf8146d45c29f077c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.7-develop.127@sha256:14591af2fe001d74fb60d45fc23384012d55e6c920946c4cf8146d45c29f077c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.7-develop.127@sha256:9cf00ba94eec55f380461db802d8e7264f94e635028e6e3caa70f8d388043072` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.127@sha256:e884099eb71f60d43b44c4e350351b6ee3b926da449780b8a4dad111c02a73f8` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.7-develop.127.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.126

<!-- source-commit: 2a37e9e71975865021a383cfc1895c8894ecb173 version: 1.0.6-develop.126 -->
Published 2026-12-16. Archive SHA-256 `fb8c83001dde3fe7acc8a956466319bc54a59a348abeb6cfbf39c0812d5a6bec`.

- Change: Merge pull request #497 from anteneh1621/feat/odk_with_intake_alignment
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@2a37e9e71975](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/2a37e9e71975865021a383cfc1895c8894ecb173)
- Changes since 1.0.6-develop.124: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1077497c5bce6bdc8ca36e15f9cdbad0c86b4cb2...2a37e9e71975865021a383cfc1895c8894ecb173

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.126@sha256:9e945925a6b371d4ba7f01052d3663e51798640d5b9f36f66e2473850efc2b17` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.126@sha256:3f1fbcc2bb0a07b96a4ce62ee7e3b3047bad7ab12349491fc995e0e34dc6391a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.126@sha256:d163b363a7fe54642a38e9a5d90beeb8195030c7bf66b6029e27d760ae95896d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.126@sha256:f88c13caf822feec8f9f00b82ed99cefb14f5ac37011f404561201ac46b2133f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.126@sha256:f88c13caf822feec8f9f00b82ed99cefb14f5ac37011f404561201ac46b2133f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.126@sha256:6d260f1ebd9141a142a286113ad22258d64ddf126de11cbc9facda2a09ad0b0b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.126@sha256:f43c2920a80274bcbfab2902775951c3a450b5992ca97a7350f4aa97bc7f2080` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.126.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.124

<!-- source-commit: 1077497c5bce6bdc8ca36e15f9cdbad0c86b4cb2 version: 1.0.6-develop.124 -->
Published 2026-12-16. Archive SHA-256 `129e83be78775bc7600e7a6fd81484eb785f020f6c3588f8f17cf048127cacfd`.

- Change: Revert the intake rules from #491, #492, #494 and #495 (#496)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1077497c5bce](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1077497c5bce6bdc8ca36e15f9cdbad0c86b4cb2)
- Changes since 1.0.6-develop.122: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fbbdd2150178cc9be108121f8a72ecc0d0c31837...1077497c5bce6bdc8ca36e15f9cdbad0c86b4cb2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.124@sha256:4134ecc07b60439c7506f34a86515fca0109d0d5448b1b5877e507aa4883d0fc` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.124@sha256:b704a93f38e175f4b9afe2d870ff86e308fcc23d52df2b35e85bc36b653e2262` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.124@sha256:d6de63848eca53814b684b57dd07fcc0666b36de496517bfe5b7845cafa98797` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.124@sha256:9668ee1edff69a1c5685d236ed445ae68695806cb6df5412f1b4493f332de8c1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.124@sha256:9668ee1edff69a1c5685d236ed445ae68695806cb6df5412f1b4493f332de8c1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.124@sha256:a55fcd90d91ec0d8a8730e76bb6425f10370c84c90171146e812506daea0ec36` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.124@sha256:53445dde1d79d6635969a4189de497b063c44fa6995b519c6188503cf2ec4c7f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.124.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.122

<!-- source-commit: fbbdd2150178cc9be108121f8a72ecc0d0c31837 version: 1.0.6-develop.122 -->
Published 2026-12-16. Archive SHA-256 `15462db32fa15034e9c6854b9010af87818c91f1b4da7f7fd416419362dbed9b`.

- Change: Disable the ODK survey ID and the import source once they hold a value (#495)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fbbdd2150178](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fbbdd2150178cc9be108121f8a72ecc0d0c31837)
- Changes since 1.0.6-develop.121: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e620529e454c5bcffd79221762fbedfc737c99b9...fbbdd2150178cc9be108121f8a72ecc0d0c31837

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.122@sha256:0333972a048e626e91f4a812d8eb258917bdc341d44284cb43e4fefd74757357` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.122@sha256:f4551ffb62111ce5c92324f4d625dbc5af577ab19c730d57639fbf5f6ca8c218` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.122@sha256:0d46a997c4411c414d4ba7cb59bb5af9dc2aad3832c4491316e3ed106ff09a43` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.122@sha256:ddbc625586f6af29b5d1fd3f80d7ad1764289682398155dd7edec206ea150c1a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.122@sha256:ddbc625586f6af29b5d1fd3f80d7ad1764289682398155dd7edec206ea150c1a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.122@sha256:ef066cf2de50e2b9b5e04d360d824ce510a74686213394c9fb99d3d2946f69ad` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.122@sha256:bb2603f265ee272995105108a82780a7010854989ae45335d8377c3434f0902d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.122.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.121

<!-- source-commit: e620529e454c5bcffd79221762fbedfc737c99b9 version: 1.0.6-develop.121 -->
Published 2026-12-16. Archive SHA-256 `fdce319a79396bd1371228e5ece1fc972271eae17ec771f012f8b8e8e9238ec4`.

- Change: Ask disability, its type and severity on the web intake as Gen 1 does (#494)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e620529e454c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e620529e454c5bcffd79221762fbedfc737c99b9)
- Changes since 1.0.6-develop.120: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/72c720b2d610e65483a8768d8c7e551d96255140...e620529e454c5bcffd79221762fbedfc737c99b9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.121@sha256:6b5f071655e48912f27923c5c0abdd7b7c5690a4a912fe21c34dcce4ff45984b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.121@sha256:1a574b836e15f97b5c0f27afb6a8e9cc09f8147de1bc115bbe13445fcf8f0625` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.121@sha256:e1b4ac00f7148b5f1ba0c64779307877a339ee6f8a53ad550f5cf0d3ce48b84f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.121@sha256:4a29df81978fa4ded2d7b54d772d5b64dbd4bcf4c2116804ec9f0098c0d5584a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.121@sha256:4a29df81978fa4ded2d7b54d772d5b64dbd4bcf4c2116804ec9f0098c0d5584a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.121@sha256:585200948ea68d5a39791a4f36d34d675ddcea543a728398c5285553a000bb19` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.121@sha256:cb61af4342cc063fd418e8c6204d5451ead5d0fae6cc065cd7462932d0d8c3b1` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.121.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.120

<!-- source-commit: 72c720b2d610e65483a8768d8c7e551d96255140 version: 1.0.6-develop.120 -->
Published 2026-12-16. Archive SHA-256 `4bddd7051de277de61e8fa6dc8f304c83a822701a7f44898107c01c2f33eb24b`.

- Change: Take only the Gen1 2.4.6 name and phone formats in the staff form (#492)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@72c720b2d610](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/72c720b2d610e65483a8768d8c7e551d96255140)
- Changes since 1.0.6-develop.119: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4311cc0adf871c76143baaa80dc99f05237b4f36...72c720b2d610e65483a8768d8c7e551d96255140

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.120@sha256:0d4139e7738d05993da2e0301656c806bdbc779e389662de12ce0e1e21ab8426` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.120@sha256:c53d896d33c8b6a4f642177a8224e85beba0a1c3484bf2b1b5a6d59acb58e672` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.120@sha256:df890ca3496bf984b7b09a5c2367fd4764b13aad621bd0ddfedeb3c14ebc3d9e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.120@sha256:5bc7260ad779c0e118512764be24d2761ec323d36686bad1b58fb8387d3c1439` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.120@sha256:5bc7260ad779c0e118512764be24d2761ec323d36686bad1b58fb8387d3c1439` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.120@sha256:b9143e8260f1f27f64414143aed1b4420b01627bb427978fd61da139cbe29ce6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.120@sha256:fb1ec7169ec65fdda089febf1c04b94b2a24faac5404849358eaadead11c3a4b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.120.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.119

<!-- source-commit: 4311cc0adf871c76143baaa80dc99f05237b4f36 version: 1.0.6-develop.119 -->
Published 2026-12-16. Archive SHA-256 `ba5d42a49762a8c51962feee6d55111f4fdafc70fd084fe81af7df6c84c3133f`.

- Change: Require the Amharic names when the Local Language is Amharic (#491)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4311cc0adf87](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4311cc0adf871c76143baaa80dc99f05237b4f36)
- Changes since 1.0.6-develop.118: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab...4311cc0adf871c76143baaa80dc99f05237b4f36

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.119@sha256:4e59a1892f4809c1ce7064b76eda461139e1c7c66ef3f4851218c82caa2a97b7` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.119@sha256:0aec4d6ba751a5f79aab24e1d3b7eb00c8dd6a0022f8b016b37d611efdf445c5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.119@sha256:deb3bb8edc3f994614f2afe0fdea6e4859f6d8fb77e8cbf460adc20a4b8d4587` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.119@sha256:593c1f29c08f2d5540b8f4b7a1bd1a3ebb513798693685cd8e09d3e9f0864ed8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.119@sha256:593c1f29c08f2d5540b8f4b7a1bd1a3ebb513798693685cd8e09d3e9f0864ed8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.119@sha256:9131e0dbd857a12027459d7e6fc600475fde38b5c0bd421f638a0fa35e580933` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.119@sha256:2e90f7127d76fde19a321515bea17c5b0f29a31fac6f807c3d3785a02c9cec74` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.119.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.118

<!-- source-commit: c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab version: 1.0.6-develop.118 -->
Published 2026-12-16. Archive SHA-256 `010f6d4633f619496472f104ca10958642e77d285e94b8c4aff45d44c670d4b3`.

- Change: Make no farm input row when no input, resource or finance question was answered (#489)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c5e1a9e9e9ce](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab)
- Changes since 1.0.6-develop.117: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab...c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.118@sha256:686f11072823fc35bbf47279e796aac63fa2c1ac13572ba4f99ff405c312be21` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.118@sha256:bca598ed02e101bd130c42b55a98fa0c0245e802aade312c16b40b19230737c2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.118@sha256:0a9d71f1338c531b14be769a41215a5f7b2014497a66fbe235497929867b5c9b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.118@sha256:152ef92709c0acae1154ea25b01fbcb677c7bf8533352f0adbfe9fa37942d0a8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.118@sha256:152ef92709c0acae1154ea25b01fbcb677c7bf8533352f0adbfe9fa37942d0a8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.118@sha256:bc767e6c61ea94b6e7ad9b1bbe558ce346fe7684d509523207dfef1e34625a92` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.118@sha256:d2fce136e81b5c8ae2b0edf0fd771e5bad4e22fe341634fa611072f36ff19434` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.118.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.117

<!-- source-commit: c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab version: 1.0.6-develop.117 -->
Published 2026-12-16. Archive SHA-256 `3b4518a6597e671a7214ca6b0443f464324410dbb5eabe56984b7b869609fad1`.

- Change: Make no farm input row when no input, resource or finance question was answered (#489)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c5e1a9e9e9ce](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab)
- Changes since 1.0.6-develop.116: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ff0d9fb3ec686d9be0fa7e741efc3686ce4e1731...c5e1a9e9e9cedca0c9e95e2a6c9bd493c6079dab

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.117@sha256:f2d7f7235b43757afa62885bc7b2203e92b9377ef0cfe94e1e02777d9179d663` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.117@sha256:71c18419f1424606ccdb82a05fdb69ff0d06c553514bf2e601d01619cb116516` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.117@sha256:9cb695f37d35986646e4ae92c1078c8926d130295b5cc65351510d7e511de9bb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.117@sha256:3580350d73ccd0052b541c2a3b34765cf6c6519b4ccc5e3e373c0af372ed861e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.117@sha256:3580350d73ccd0052b541c2a3b34765cf6c6519b4ccc5e3e373c0af372ed861e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.117@sha256:bbb1347de221f69757faa0c68c4a9dc4282cd1dedceff80802a7ca55c3de5f49` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.117@sha256:bb67d8171c33fb15e250ad54f6b65ee1898164536412db0813e27f99cf3bd95d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.117.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.116

<!-- source-commit: ff0d9fb3ec686d9be0fa7e741efc3686ce4e1731 version: 1.0.6-develop.116 -->
Published 2026-12-16. Archive SHA-256 `890c0e8fc1570ff002c50231b539da66b80300968644e728ffd16e4020ac272b`.

- Change: Show the ODK survey ID and import source only when they hold a value (#487)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ff0d9fb3ec68](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ff0d9fb3ec686d9be0fa7e741efc3686ce4e1731)
- Changes since 1.0.6-develop.115: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8f1d9db78027bbab776f9fd3252c7f12619a3aa2...ff0d9fb3ec686d9be0fa7e741efc3686ce4e1731

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.116@sha256:9b9ba2d3893bbc331632c5548fe01bf0d17dd55164c681a49dc4e5e7273f1182` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.116@sha256:9ac5610857cd4df79d78ab1410bac5a8e69f84df67b8f1cb002d16b517475c3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.116@sha256:04193624db658d53183e5e0598e478d232b2727a65bd275e7fa0d94019b81a06` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.116@sha256:350d217abdb37f1fddd6a5a95a9f425dd882d61cca20cbd16bd7c06340d8f8c4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.116@sha256:350d217abdb37f1fddd6a5a95a9f425dd882d61cca20cbd16bd7c06340d8f8c4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.116@sha256:eb3fc15f2b901af81c83bc5ff4e0b769277d46c61076812cce20c1c793652832` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.116@sha256:c97c42b169d1b603a5b6319a8d33430d5110e72864328246726d9319464e38c9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.116.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.115

<!-- source-commit: 8f1d9db78027bbab776f9fd3252c7f12619a3aa2 version: 1.0.6-develop.115 -->
Published 2026-12-16. Archive SHA-256 `6499168ee0e60216d499de02347d8f81fb7d86cc384339743b344b969fd7068a`.

- Change: Merge pull request #481 from anteneh1621/feat/intake-odk-languages-water-sources-and-dropdowns
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8f1d9db78027](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8f1d9db78027bbab776f9fd3252c7f12619a3aa2)
- Changes since 1.0.6-develop.113: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/34711cc2ba570abe1d14c82cb7d69750755a61cc...8f1d9db78027bbab776f9fd3252c7f12619a3aa2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.115@sha256:906cfee9bec8ee0ca535c51158ee8157b88e67e15ddf58743c606314b90f970d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.115@sha256:02ce3ffbc09c5bb25471991d8d6526c0fd1716c227cb343b72c3a381878e6935` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.115@sha256:45e0f527ba36d72a430a1e1a0a8c9f4345d93de62ca0f548f0d7ebd8534e6a00` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.115@sha256:3b59560504bfe47ad23aa3684356bbd21105d13a65ea431360fe3be416163829` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.115@sha256:3b59560504bfe47ad23aa3684356bbd21105d13a65ea431360fe3be416163829` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.115@sha256:d63f1a4166d8efdfe53cb75ea95c094ccd3d2d4ee5e5e413f2c313feabe66807` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.115@sha256:eac563ef59d5e0c97f93821d9cad795e40fa63bbf105bec0621a244b72cd5c57` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.115.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.113

<!-- source-commit: 34711cc2ba570abe1d14c82cb7d69750755a61cc version: 1.0.6-develop.113 -->
Published 2026-12-16. Archive SHA-256 `66bf4a303c088f8aa1815f79b5053eded2428895e63bb60458be25a58613353c`.

- Change: Merge pull request #479 from anteneh1621/feat/intake-match-odk-sections
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@34711cc2ba57](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/34711cc2ba570abe1d14c82cb7d69750755a61cc)
- Changes since 1.0.6-develop.110: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/815e53cac9c40dd36adaa2d7d71a0db47c7ee247...34711cc2ba570abe1d14c82cb7d69750755a61cc

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.113@sha256:a420b54106edad87382a5ade64e24c85b783161e135c247095a8ea9b695fcf97` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.113@sha256:29cabc303727ba55d3e1ad6978e32009774f00c5bef72a9007276b76298cd761` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.113@sha256:6c5d4d61b166bbf5b19dd7a1f5fc3e3ee63233539767cb4b65edff744234ed3d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.113@sha256:e02d5815cd0451258f910cf0f87d77aa022b03f943598d65351b3dec03539465` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.113@sha256:e02d5815cd0451258f910cf0f87d77aa022b03f943598d65351b3dec03539465` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.113@sha256:59c14edbcf0deb8c85ea46c484ab7067034c3dfe8f0935cd31e4fab2c01600e7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.113@sha256:6fb09f8e3cf51b79d05b55489c570bda3006f14c5370ba44863087c8593a2a38` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.113.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.110

<!-- source-commit: 815e53cac9c40dd36adaa2d7d71a0db47c7ee247 version: 1.0.6-develop.110 -->
Published 2026-12-16. Archive SHA-256 `9f4482643a20e004b2ac4b47c14a0b7aad0c0befd4ff61c0bfb709a0d38f8e36`.

- Change: Sample members answer their relationship to the head; test applies conditional rules (#480)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@815e53cac9c4](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/815e53cac9c40dd36adaa2d7d71a0db47c7ee247)
- Changes since 1.0.6-develop.106: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/af5ab2d48fb5f872df1acff40b3770a7f9f30be8...815e53cac9c40dd36adaa2d7d71a0db47c7ee247

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.110@sha256:d8dfb5517a35f41f2b6975d7dd52396aa209fe77e61efaac8cc4d1d42dc536c3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.110@sha256:b75836fe3ae6a45d52939fc7b3c9fe83337776fcb8f42ea1df4bde704bbde8c9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.110@sha256:d98579b1ed73e98c71280fc8a9bdb4e76a1f8ea5ad8d0cda71eee34cc8c58b91` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.110@sha256:9604c584cb965d9a2ab406bb6ac998617b9bc120c3163460249847a9ec5570ed` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.110@sha256:9604c584cb965d9a2ab406bb6ac998617b9bc120c3163460249847a9ec5570ed` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.110@sha256:93f14df9c489a0e0c66a346f6f3c07a4dfd7a3de66024e3a8e5d3b8b15365ace` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.110@sha256:8c53a7078d8e7d437b83a627682c958a41437969b1637a747ec8b65cf1cc1570` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.110.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.6-develop.106

<!-- source-commit: af5ab2d48fb5f872df1acff40b3770a7f9f30be8 version: 1.0.6-develop.106 -->
Published 2026-12-15. Archive SHA-256 `2cdcc21d07c118b2f1a4abd06176ad99c875e9bbcc5edc6f048f91e9a9ab4788`.

- Change: Sample loader: save the photo with the identity section, the farmer form has no photo section (#477)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@af5ab2d48fb5](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/af5ab2d48fb5f872df1acff40b3770a7f9f30be8)
- Changes since 1.0.5-develop.89: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/93c18d94e9396c4184b512f78594c21f99009a50...af5ab2d48fb5f872df1acff40b3770a7f9f30be8

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.106@sha256:a1d7fe27e802bf92fae2dd544908fcaec226622718f9c79c3a5c0d2127315845` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.6-develop.106@sha256:9975d8a81e0b9dc8201040cebbd13d2b928d6144a922aca1b5df20f5d527cd3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.6-develop.106@sha256:2769d164761fb02c113fa2a52b2502609baa7a3f55d461d5fe1b1c5ff2458f5a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.106@sha256:c6d89b45777561669d10487c04396224e8da77beaeb52575bade98a59ca7ee8a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.6-develop.106@sha256:c6d89b45777561669d10487c04396224e8da77beaeb52575bade98a59ca7ee8a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.6-develop.106@sha256:a87674495d9dfaf88706099d566bea1d7eee3ef0ea9a40baac009e0f4ab231b0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.106@sha256:daab1e52f9b4fd4c31e3410b03c9961e07b2be805c6280b8bb14eb08ddea41ac` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.6-develop.106.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-develop.89

<!-- source-commit: 93c18d94e9396c4184b512f78594c21f99009a50 version: 1.0.5-develop.89 -->
Published 2026-12-15. Archive SHA-256 `a64cf68b51b4e6b32e6b487b8d151d33ca720c6f30db0dd0b63826ae2d8c8053`.

- Change: Refuse a member marked as head who contradicts the farmer's Household Head answer (#448)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@93c18d94e939](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/93c18d94e9396c4184b512f78594c21f99009a50)
- Changes since 1.0.5-develop.88: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...93c18d94e9396c4184b512f78594c21f99009a50

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.89@sha256:949f88d36745ad33060661e0da75437858c2775f5b4d8102f22650e18e643226` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-develop.89@sha256:d952c99f390bae56b666ab0a5312d15da3be5a0f732b2af04f2aa285a331f4c9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-develop.89@sha256:1a331e01b93011c2c7207e03adeef0227a0b86d59ba44426e97c9407b499ac04` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.89@sha256:9eeabfdf8b2b1a3c2d2903c2fdb50d68a836cae8ecb489aebd69ccf8e349d50e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.89@sha256:9eeabfdf8b2b1a3c2d2903c2fdb50d68a836cae8ecb489aebd69ccf8e349d50e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-develop.89@sha256:e5208aeeaa18f63ef5bdcdadf70232b9b6d94537be9af61c15d81ecb2e11712d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.89@sha256:2bb2c62bd2bfc85a103cfbf76e9734980a47559e89508df45765182c18fe16dd` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.5-develop.89.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-develop.88

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-develop.88 -->
Published 2026-12-15. Archive SHA-256 `8e64ebbd7418e3e37233d75b8d22456e33c4b5f4bbbe126f3e140dde228fd8a8`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.5-develop.87: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.88@sha256:adbce71c392577401bdd82e19c9e3630b997bf28c1201617fe889f36075a42fd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-develop.88@sha256:f435f109eae5d55390013a4b7db4870d4f667a49539e47da589025ad4d542058` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-develop.88@sha256:4415d0957eab160e912844a355da1a18768eab2cdf7986b5d2085ef2a86504e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.88@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.88@sha256:e87e4c9abea4d1cdbd20702fe21153064dc2bcafad026ae608a9e9cedd936573` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-develop.88@sha256:a8c2f7a6a82e4c511ac6369702cc8e51c7871f20824cac184c70e95e35d7392d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.88@sha256:9d4058cc536ce6315d0df7377c171f07eb5ada55b4d3d02fe5ba6c588a8b96d7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.5-develop.88.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-develop.87

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-develop.87 -->
Published 2026-12-15. Archive SHA-256 `6366776890acc78651f20291679587312783ac0fec5861ae448170efa93b71fb`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.5-develop.86: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/25d8e0ed10050d9a18f8a2c15c5c745039704c80...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.87@sha256:87085d6d0fa7b79506ddc9cf9cf7128196661ccbc452035ff679e4d782105efd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-develop.87@sha256:767c939bb2e4e9975eff6bddfb70971fd3c8f29008f86e13eafce4c422df4a35` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-develop.87@sha256:3b4b69ca76f7f97df49e6a7bdc2993bb03d0d50bb2886ad23ead52f9ebc076b0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.87@sha256:83f2620ff24ffbe33b655fe86fea6ba1a9e817c52f50981a66a67d5a88165aab` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.87@sha256:83f2620ff24ffbe33b655fe86fea6ba1a9e817c52f50981a66a67d5a88165aab` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-develop.87@sha256:940b340fdc82ae42eafb4d9aab023312444be8c5be633f9fd3aab2eddedb1722` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.87@sha256:7029b5317f0581114dbb065c01f50d051a3800bc6daf5a3e2ff6d6c472a32317` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.5-develop.87.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-develop.86

<!-- source-commit: 25d8e0ed10050d9a18f8a2c15c5c745039704c80 version: 1.0.5-develop.86 -->
Published 2026-12-15. Archive SHA-256 `ef2e6d768dd1842f99950f7b97b461a63e4795baad71e1ed90f1af1b2918137e`.

- Change: Poverty score: take the arguments the platform's score worker passes (#459)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@25d8e0ed1005](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/25d8e0ed10050d9a18f8a2c15c5c745039704c80)
- Changes since 1.0.5-develop.85: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/658111fa0d4978c05750044200f088054b8389aa...25d8e0ed10050d9a18f8a2c15c5c745039704c80

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.86@sha256:243099b21b66663417a3413f376fe0fdfa63bf2070ffea7b37cf2c0e6e80c0ce` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-develop.86@sha256:ec0f024dfa6d84a09e5c069fc899ccddd4323472e134b1cc89a8a61f0aa61448` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-develop.86@sha256:3975342a4220df208f016846be67f68e60224204cbab4dc9438bd68117833cc1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.86@sha256:710a0b84389f2e3077fea2cf3a694da1899ae122ac737c3859042cb1e2705fb5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.86@sha256:710a0b84389f2e3077fea2cf3a694da1899ae122ac737c3859042cb1e2705fb5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-develop.86@sha256:e478c2d53af0246973dac5d0cf023b31683192cbe71419ca46c4948ccbf864da` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.86@sha256:2c6dc8c1f155cee1e878e723979441083d926b523abff1d2757dcd94d507ef66` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.5-develop.86.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.5-develop.85

<!-- source-commit: 658111fa0d4978c05750044200f088054b8389aa version: 1.0.5-develop.85 -->
Published 2026-12-15. Archive SHA-256 `38bce581a0cdeecef3e0b990b6530c894ef9084482be08075106332046caad96`.

- Change: chore: bump release version to 1.0.5
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@658111fa0d49](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/658111fa0d4978c05750044200f088054b8389aa)
- Changes since 1.0.4-develop.84: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/65269d3e4ccb4c50b750f6e2c98bb538452a562c...658111fa0d4978c05750044200f088054b8389aa

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.85@sha256:958dd5ab6cc99faaab589146f6f168ed89e91c329257de05ec2f6f89abab8334` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.5-develop.85@sha256:cd165dab35e57912ee5e896fb560c716d13ddbc49022cfe2a055c1d3ffc49384` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.5-develop.85@sha256:d48e84d4d027652689d989c3257affdd3fd839fee0ac8ba40d09da763a69c22f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.85@sha256:ec888dab30029f695d58f62e7ba7e1a23f450147d342933f9f6173f2751a68fa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.5-develop.85@sha256:ec888dab30029f695d58f62e7ba7e1a23f450147d342933f9f6173f2751a68fa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.5-develop.85@sha256:89d2f344a88321d2470cbbde4a8fa3269bbd4dcf038146976d65ea38b0f85a2a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.85@sha256:c443715bc0131786d63f734dee2e74975ab0fb7283980c911c44fb413d718c5c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.5-develop.85.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.4-develop.84

<!-- source-commit: 65269d3e4ccb4c50b750f6e2c98bb538452a562c version: 1.0.4-develop.84 -->
Published 2026-12-15. Archive SHA-256 `382f4f5c155b18564e3903f2c67e4b0d75f7b596f7989d9c81d7f6e6c4a2e8dc`.

- Change: Keep one head row when the farmer's details change after the members were saved (#451)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@65269d3e4ccb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/65269d3e4ccb4c50b750f6e2c98bb538452a562c)
- Changes since 1.0.4-develop.83: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0b0787be0f3d2d799416bfdb366d5d77dd317062...65269d3e4ccb4c50b750f6e2c98bb538452a562c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.84@sha256:168a91427d3500325eedc3f6fa93bdbc93c8105406e15bbb3aa665abc65c71c5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.4-develop.84@sha256:faa6645569e064bdb925eb60a717b4d06209aaaaf259c8a8e911e89121419fc9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.4-develop.84@sha256:26f266946044f857c73c89eeb2e222849d27622cd718f1f3687a84b51596547b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.84@sha256:3f6e0a38d455c409a9aa2466f23cadb4270196e1c966e1efefed4e478448c5f7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.84@sha256:3f6e0a38d455c409a9aa2466f23cadb4270196e1c966e1efefed4e478448c5f7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.4-develop.84@sha256:8ed122f42ced63b2d20e9e6ffd0d43be96ce4e297c733c7905adff5879eee5ff` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.84@sha256:d8a246a00956285ac916bc57a8e6750c717bcb39c11fa60cde7b3211b0ca8887` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.4-develop.84.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.4-develop.83

<!-- source-commit: 0b0787be0f3d2d799416bfdb366d5d77dd317062 version: 1.0.4-develop.83 -->
Published 2026-12-15. Archive SHA-256 `4770953bbf03f7d8011b9afee902b9846944cedd3268afbedf16a12a1432941d`.

- Change: Merge pull request #456 from asmitonweb/farmer-profile-topic-setting
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0b0787be0f3d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0b0787be0f3d2d799416bfdb366d5d77dd317062)
- Changes since 1.0.4-develop.82: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/2b85ef827defe491074b6f84bd80b19e2a166844...0b0787be0f3d2d799416bfdb366d5d77dd317062

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.83@sha256:a78cf3e56d03687383cc3e5952219a9858a2d67bdd846be95b4c7282a4bb7e8e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.4-develop.83@sha256:ab01d61b8f223bed347817a10853a5ecceb7eba702c68b390e031b3143d35569` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.4-develop.83@sha256:239848a5c7b6cf990fdc6e93dc08c8fa4bb8943c2a7b960ad0bf0e73e483d971` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.83@sha256:f3e9329345fc17eaea8387b11bc7465541f9f24468d6034be0f2bc4662ef6634` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.83@sha256:f3e9329345fc17eaea8387b11bc7465541f9f24468d6034be0f2bc4662ef6634` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.4-develop.83@sha256:2c68d98ce55aae8ced303ca4fb824f7602d0fed1b27ded60ed5599a047aa9c21` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.83@sha256:008bd151edafeff390a8c5c879ab7a8aff4770ce80a1c75682442d6445eb66e7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.4-develop.83.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.4-develop.82

<!-- source-commit: 2b85ef827defe491074b6f84bd80b19e2a166844 version: 1.0.4-develop.82 -->
Published 2026-12-15. Archive SHA-256 `7990bf9e49850a32245017a63b283d3d8a6e0e6760811889e7d27afe90e86a63`.

- Change: Land kebele name: Master Data returns the level in lower case (#455)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@2b85ef827def](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/2b85ef827defe491074b6f84bd80b19e2a166844)
- Changes since 1.0.4-develop.81: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/9e8eab9fb1b0abbb3404bac90aafb238a23eef22...2b85ef827defe491074b6f84bd80b19e2a166844

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.82@sha256:a174a2a9aab4ee6d49ef3d06a5d11639ab7eed45ee296b94dae8baab5c9514a9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.4-develop.82@sha256:9e8c8af8c3ccc42830f5f5169808fc36625fc19179998258ee4793673bc64721` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.4-develop.82@sha256:ddc766efdfb1b4406de1eafd083d9c3e71cd98fd160e9bdac28b6bef7fdf99d3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.82@sha256:75cd21442e9ab17e2d743e0e57daed81ba9d4522143d2ee31714a8bc27075a0c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.82@sha256:75cd21442e9ab17e2d743e0e57daed81ba9d4522143d2ee31714a8bc27075a0c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.4-develop.82@sha256:c0dd0f4af1008e47c2f572443ad8d48f8db5acd824acfd348a98834a6fe8c309` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.82@sha256:7954ecfdca2dc82fb91778fec814f0d20ccd3db4655c0fe59f8bdd8e8ee1822a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.4-develop.82.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.4-develop.81

<!-- source-commit: 9e8eab9fb1b0abbb3404bac90aafb238a23eef22 version: 1.0.4-develop.81 -->
Published 2026-12-15. Archive SHA-256 `95bc4ff65e7421d3b46d535488e3c9bb12ac54d97f6e924fad2d6df8179c84ea`.

- Change: Refuse digits and symbols in the cooperative and union names (#452)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@9e8eab9fb1b0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/9e8eab9fb1b0abbb3404bac90aafb238a23eef22)
- Changes since 1.0.4-develop.80: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/acfadd34214f25a77756d04617572fe7a420b66f...9e8eab9fb1b0abbb3404bac90aafb238a23eef22

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.81@sha256:002586ab9e04474acebbf281f88cf32b7062d6c90e200de6c157d72deb19eb04` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.4-develop.81@sha256:ed9858149a5fe6cdd8836c29999e46003fb6a6f7ed4be725c8366f534e456daa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.4-develop.81@sha256:16d81d0f938b1edc2bd8ef3a5dd7a083a62479e5496f20a2827a848d6af6e075` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.81@sha256:a29f375f8eaa128727d8255eb9bc464fecbfc846767a23de160a468fc50218c9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.81@sha256:a29f375f8eaa128727d8255eb9bc464fecbfc846767a23de160a468fc50218c9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.4-develop.81@sha256:d7c4f120e083e0d54b72dcfac7bae8f71ed60d1428251f703de9d96c9b7e6325` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.81@sha256:eb323eb0c77c13f707eae55e5e6ab590ee3b30ca22a8683cbfec9b3d0cf3ed6e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.4-develop.81.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.4-develop.80

<!-- source-commit: acfadd34214f25a77756d04617572fe7a420b66f version: 1.0.4-develop.80 -->
Published 2026-12-15. Archive SHA-256 `31e8a82f6c958d45c268fbb06e06c1ed9f0b091b0a3a59df6c95c8987e5994ab`.

- Change: chore: bump release version to 1.0.4
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@acfadd34214f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/acfadd34214f25a77756d04617572fe7a420b66f)
- Changes since 1.0.3-develop.79: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/356956ceeffd48edfe41141b22e4b9b28bf56489...acfadd34214f25a77756d04617572fe7a420b66f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.80@sha256:2f81da9d342ec03d4e2fc61843b40e31eed1fe800aea712dc9e2231e72305818` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.4-develop.80@sha256:5997e1b671c4ed0d5bdbe321a8a736573d1ddb9e5d73f3f40e29d16f08e283db` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.4-develop.80@sha256:4bb9d55cd3fa8d8016a07a12ebe1501b312b132538141016c855436b01d2cedc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.80@sha256:879d60c88815a177accd930b67131c9c427e51cad2b3e8d727d15b10c4e39a9a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.4-develop.80@sha256:879d60c88815a177accd930b67131c9c427e51cad2b3e8d727d15b10c4e39a9a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.4-develop.80@sha256:1cf7062fc2a1d43f357804528da3bb5c5c3b95cc1c2e0d9bcb0cbec28ee14742` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.80@sha256:d60037313099d82927fb27b00d35e04bdc8f67c265199b13d2cb5f693ba1ed5c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.4-develop.80.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.3-develop.79

<!-- source-commit: 356956ceeffd48edfe41141b22e4b9b28bf56489 version: 1.0.3-develop.79 -->
Published 2026-12-15. Archive SHA-256 `3547c967826cde8d7f2e52191f2b15f95fea8289576e41f51c5c3a87a3b3aba2`.

- Change: chore: bump release version to 1.0.3
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@356956ceeffd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/356956ceeffd48edfe41141b22e4b9b28bf56489)
- Changes since 1.0.2-develop.78: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d8bb45a82f567e365cfae4bd3c30f798f2bd69a9...356956ceeffd48edfe41141b22e4b9b28bf56489

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.79@sha256:5ce4f01398c0df55fd163389f1d237e44d0308942a2d87bfadd8edd8de556617` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.3-develop.79@sha256:7c8852ebf8cfef8812eb854c36cdcdc52fb32925b50c9c7a194878f9354b71a1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.3-develop.79@sha256:ea0205bdd5c946fc4856799df7b6874b4037c77e7cf6e86ab1735852706b6dc9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.3-develop.79@sha256:12d98ce3890a1d4040d95da13254866f2227651775aabe9517bcb9d0c9d309b2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.3-develop.79@sha256:12d98ce3890a1d4040d95da13254866f2227651775aabe9517bcb9d0c9d309b2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.3-develop.79@sha256:4214ad726639b68524a27462d663034df292a2631ae1f75a1a4b3d4dcea5c556` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.79@sha256:755b86bf5357f485f485f9e6833ce78240e72774afc6580099ec316886c4de91` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.3-develop.79.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.78

<!-- source-commit: d8bb45a82f567e365cfae4bd3c30f798f2bd69a9 version: 1.0.2-develop.78 -->
Published 2026-12-14. Archive SHA-256 `5409c2435efe143d2c4a7dc3a78371f630e248f9e8b493d43c2f41f6ab7201ef`.

- Change: Intake save: staff cannot set a record's source (#447)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d8bb45a82f56](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d8bb45a82f567e365cfae4bd3c30f798f2bd69a9)
- Changes since 1.0.2-develop.77: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fd8b8b5ff0d33a10675268043660a54222077c2c...d8bb45a82f567e365cfae4bd3c30f798f2bd69a9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.78@sha256:f901be8556012fc774e7cf755e40e7b877c91353c07a8dbbc1f12ad64dbdf7c9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.78@sha256:55ddedd437b778df95474d3c9ae522d0c6aa1f0d7dc47c1b95576a41a6329783` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.78@sha256:2e839c6e8be40ef3008016c6cdb2dc3f989fe7c1851e5cbc98e3029c59096467` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.78@sha256:db3fe71f4c8ad1ff5ff7d9033b1be976edf3ef283b7ee2be82788236b4e0894e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.78@sha256:db3fe71f4c8ad1ff5ff7d9033b1be976edf3ef283b7ee2be82788236b4e0894e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.78@sha256:ebe27d2f26d2e9046a2ef3bcc3c46e449712c60d78ae6bf80a21623e10d1ac82` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.78@sha256:1d576d629b7d35ca6e326f6468e26b581a8ef9f8f2c87d9d45be7ca830abeb4c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.78.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.77

<!-- source-commit: fd8b8b5ff0d33a10675268043660a54222077c2c version: 1.0.2-develop.77 -->
Published 2026-12-14. Archive SHA-256 `b1e3cdb394ecc55782165caf79eeba0791ba6f85427a66b4e6420de60154a81a`.

- Change: Refuse bulk upload files that are not an xlsx or csv, or are too large (#385)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fd8b8b5ff0d3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fd8b8b5ff0d33a10675268043660a54222077c2c)
- Changes since 1.0.2-develop.74: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ba2eee3e7310fa8e2a7334fa1d011b4f121f01de...fd8b8b5ff0d33a10675268043660a54222077c2c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.77@sha256:5864c40734c28dc36c3c018b49ca6184b90aefa4c07afce53fbcb9ca43d3e5dd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.77@sha256:121a8ba30b288dc1f9ed4fc3c5b74faf83f48caf62c4d86cba2aed64ccac38d5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.77@sha256:c49c8cd9326611253718e59214354e0310faf58a375d18eed6d142c4ba0bd77f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.77@sha256:6f3e44b61ff70695a5d43627017594d3ce82b5ae8a145467a9e7ae565ee0d228` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.77@sha256:6f3e44b61ff70695a5d43627017594d3ce82b5ae8a145467a9e7ae565ee0d228` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.77@sha256:f31ee159c86b1451b380c99048e002e4bc0b49aefb85b0a3d1f4f74dadfed182` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.77@sha256:554751e1092dbe3630430fb79ccab4222df192488b3b2c5792e07d6a32a1c446` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.77.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.74

<!-- source-commit: ba2eee3e7310fa8e2a7334fa1d011b4f121f01de version: 1.0.2-develop.74 -->
Published 2026-12-14. Archive SHA-256 `6d1d41242d64ffec4df6a85fac8dc75b4d411631d88582f07bafca4e41652d04`.

- Change: Merge pull request #444 from N5IZ/feat/imported-records-intake
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ba2eee3e7310](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ba2eee3e7310fa8e2a7334fa1d011b4f121f01de)
- Changes since 1.0.2-develop.71: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0f900010ee1aa2387ea7f363722af2693414a7e1...ba2eee3e7310fa8e2a7334fa1d011b4f121f01de

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.74@sha256:cdb90cd1a448090f9bbf94ea3feda2b875e155c864b03e2194e33046f3aa9021` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.74@sha256:21e13a6a181820c1fa299d3146b47282f07a4cf09e7a751eaeb2637b186362cf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.74@sha256:d3356fbb6ba8bb9e9e418eabb71d3e2ae38a00064ef12f1dbafb66301f28f019` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.74@sha256:0f08c2f9bea74bf64dc73d90ff03a1d5aac2601aea96e42795c3a77e6e1f7ccb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.74@sha256:0f08c2f9bea74bf64dc73d90ff03a1d5aac2601aea96e42795c3a77e6e1f7ccb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.74@sha256:2a73ece5e0b3a4fca2fae2d717dd16e1a8e8947510df9ead6c070b611642aa12` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.74@sha256:69c9160139bcfc879bfae99503c189851045ddf30515eacd75c0c72f18096b1c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.74.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.71

<!-- source-commit: 0f900010ee1aa2387ea7f363722af2693414a7e1 version: 1.0.2-develop.71 -->
Published 2026-12-14. Archive SHA-256 `f5b588948dbacf6fd54836c0cd26083a0ed6a6dce700df327220df49414c9945`.

- Change: Merge pull request #443 from EyuaelB/fix/land-sizes-float
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0f900010ee1a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0f900010ee1aa2387ea7f363722af2693414a7e1)
- Changes since 1.0.2-develop.70: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8b1cb459f68105d2819dbbefd199d7500258b3b7...0f900010ee1aa2387ea7f363722af2693414a7e1

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.71@sha256:45133986d4a5d9e7d8eda286dfdcf96118d6124500729f865b7e61a2a646cc27` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.71@sha256:d42ed34ae958ad994b82394711ac8878c0f93ffeadc9b274927bc6980ec55adb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.71@sha256:ae9ab56ba86582e67c217262d8298222315b9b1e341202c31b6d752e6b0f835c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.71@sha256:cc738421a2a7277e0a6ffbb4abb20825952c6e1818cd5589733704648c64b8f8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.71@sha256:cc738421a2a7277e0a6ffbb4abb20825952c6e1818cd5589733704648c64b8f8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.71@sha256:1af5f91d1b3d518bfefbd7e34d2e247d8b5a886991660f6446807d3f4c9dfe53` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.71@sha256:69495eb7762604506b42cf927393bd42ef45a16a166323ce8344f0c56c0272ff` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.71.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.70

<!-- source-commit: 8b1cb459f68105d2819dbbefd199d7500258b3b7 version: 1.0.2-develop.70 -->
Published 2026-12-14. Archive SHA-256 `50f1c547c95d4f7d42d5c546cd50b723ea39f5ed9b5f1c64f3e0085012dfdbbf`.

- Change: Merge pull request #442 from Amen-Zelealem/feat/pula-dci-intake
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8b1cb459f681](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8b1cb459f68105d2819dbbefd199d7500258b3b7)
- Changes since 1.0.2-develop.67: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e985205067b47aeaf6af7c09c22af01203a96f26...8b1cb459f68105d2819dbbefd199d7500258b3b7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.70@sha256:aca1945a98727ab5c93a42ce0a516ce9d19900f091c3212f21f348cd8bd10130` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.70@sha256:179cef91631b66413cbe4b9e91f48674fd6e4d1e47c98f1e284a6eda4a568bab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.70@sha256:df8704a893c370958ac784f28fbabd71992662872c81958ce9cae136ef6e1ed6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.70@sha256:a80ef4173c8f8ac8978504436a8988af4daa46967aff403586f030c9dbb5f89a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.70@sha256:a80ef4173c8f8ac8978504436a8988af4daa46967aff403586f030c9dbb5f89a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.70@sha256:0ba7c05264c7704ddeb92fd36b7edad1d94435782ef2cdbbc87bf08cef65395e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.70@sha256:be0f6d34d0ed99910d396a181ec95c0693cb6944d03e26ac73ef28cfc1e7794a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.70.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.67

<!-- source-commit: e985205067b47aeaf6af7c09c22af01203a96f26 version: 1.0.2-develop.67 -->
Published 2026-12-14. Archive SHA-256 `a5a62916899f6b8e1dd230bd7f3b4fd1722b769d3f5ac2ef4038244a2cdaa371`.

- Change: Read location names with the deployed Master Data client and rebuild the served response (#440)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e985205067b4](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e985205067b47aeaf6af7c09c22af01203a96f26)
- Changes since 1.0.2-develop.66: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0480f167ec07a3e9a39aaaf0be10530e8c4829d6...e985205067b47aeaf6af7c09c22af01203a96f26

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.67@sha256:2732b0a8ce1286a5fb0f227b4456fabac7c72ce2eff8089a06bf9e267f6faac1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.67@sha256:f1157fffc63a6e2c2deb9a9fc048a91d2daca5a1d4815634b36090d0163f3161` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.67@sha256:5e4eb5fc705d04b1d071386cf5933a89b9e2ee754d7b7ec5fd361159032b5bfe` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.67@sha256:7f1e0d03206b6373163d89d6f54591f9100b5c526b75464e85f5ae4e77a7976f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.67@sha256:7f1e0d03206b6373163d89d6f54591f9100b5c526b75464e85f5ae4e77a7976f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.67@sha256:4dbf3ebe57878a3e82dff212e130dbe145747e522d7190da34e0b30d46da17b3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.67@sha256:daa7c2e0ba29860e45bbf1014c6b9c4858771f1de6bd17a2753b6b9c114289c3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.67.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.66

<!-- source-commit: 0480f167ec07a3e9a39aaaf0be10530e8c4829d6 version: 1.0.2-develop.66 -->
Published 2026-12-14. Archive SHA-256 `ba44bddf763fbcb8cbda9b47ee5f62bdfbe056e6df4009e25d07abfa3f435ed3`.

- Change: Carry the reference format through the deploy preparation (#439)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0480f167ec07](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0480f167ec07a3e9a39aaaf0be10530e8c4829d6)
- Changes since 1.0.2-develop.65: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/48e52475bb62cc1ea24f149d58adb9b1cc215175...0480f167ec07a3e9a39aaaf0be10530e8c4829d6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.66@sha256:6bfa3c47cc3e4580deea5d47b609a0bd562e75c972b8de61f053fc955512dbae` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.66@sha256:3e2946caace8f9533039578b77e93fca481744a71d235b55047c3e0cb1f9a44e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.66@sha256:3f3e97305c24e20762c5fee016b662c6034ba79f3ad4e2f93d87c38a05c47f1d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.66@sha256:d33a41e36f6424ecf25ea9feb07f77af5faa9e0db97e8ece666ea6e6edb7a575` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.66@sha256:d33a41e36f6424ecf25ea9feb07f77af5faa9e0db97e8ece666ea6e6edb7a575` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.66@sha256:fe80684bebcabe85c86ffa3407af1c244ac57fa0150461139370b101af18957c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.66@sha256:d8bbcf46e3b98768b38edf2be19fa4e6586feba27939fc2faed81cbffa04e213` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.66.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.65

<!-- source-commit: 48e52475bb62cc1ea24f149d58adb9b1cc215175 version: 1.0.2-develop.65 -->
Published 2026-12-14. Archive SHA-256 `ff7eea813b8a69f74f6a50314d2c004f88274381c7235bc808c9faa499aa6da7`.

- Change: Approvals as in OpenG2P's reference setup: named users plus admin, two stages (#438)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@48e52475bb62](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/48e52475bb62cc1ea24f149d58adb9b1cc215175)
- Changes since 1.0.2-develop.64: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/facbb50c00419f163bfa9b00e78cccf935662e20...48e52475bb62cc1ea24f149d58adb9b1cc215175

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.65@sha256:22cf93408d59ca563af063e42f08b133e10f673c17e4d4ea5f180206623e8dde` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.65@sha256:f4d8787f2efb03e932946e0d08bca636cb19607be0f4614744faa7e477201483` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.65@sha256:d795f098510d173655ffffa6829fd7ea7959394bfe13b6d484f9a2a1dda80b4c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.65@sha256:62cd4ab0e61b7f1e3dc33deea0f45f872f9341764cc43b6835609cecec9d24c3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.65@sha256:62cd4ab0e61b7f1e3dc33deea0f45f872f9341764cc43b6835609cecec9d24c3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.65@sha256:f031c58d2bcd5e75bfb03eb8d33295e330b8f72c5914295cb894493b6a7738b5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.65@sha256:7aba90253cbda467004c20928e2fe8f764958bc141e009191e6093549323b8e7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.65.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.64

<!-- source-commit: facbb50c00419f163bfa9b00e78cccf935662e20 version: 1.0.2-develop.64 -->
Published 2026-12-14. Archive SHA-256 `35039af657d1ebe9583cc6297661fbfec7cb7d0d1b0b48d6d9360b6cd3dc9180`.

- Change: Refuse an additional-farmer instance id at any level of payload wrapping (#437)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@facbb50c0041](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/facbb50c00419f163bfa9b00e78cccf935662e20)
- Changes since 1.0.2-develop.63: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/78e668bc97263a9b904ff656c5cb253ae38cda76...facbb50c00419f163bfa9b00e78cccf935662e20

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.64@sha256:e9bfa2e7ae3621ae39087ce86a3841c7514787b9dc1ee59f853508e99cd52bed` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.64@sha256:8f2292d35c31d7051b2784e021684df4ae1dd58d9c2d6c4de4146bb512e8669e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.64@sha256:6580de1c1d37fe913752567b4a05ddabb36db36af916664d6bc9394c020e567b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.64@sha256:465bf7a1ae3335c77ae0897e993e9101c73a975fdaeac79b2d4075d93f39b158` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.64@sha256:465bf7a1ae3335c77ae0897e993e9101c73a975fdaeac79b2d4075d93f39b158` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.64@sha256:38c9ceeb1d263b53befa62b10a732171dece1914eb40beaf233ed089a03e31e5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.64@sha256:db2b88a082c27af111d27c6a4819d171be4118813f8e4915c81204aa20c48349` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.64.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.63

<!-- source-commit: 78e668bc97263a9b904ff656c5cb253ae38cda76 version: 1.0.2-develop.63 -->
Published 2026-12-14. Archive SHA-256 `96f67086e54d08a5a4658fa05f575d4098efb47822ae70e1dc3bff971d431bc1`.

- Change: Close the remaining Gen1 parity gaps in ODK intake (#436)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@78e668bc9726](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/78e668bc97263a9b904ff656c5cb253ae38cda76)
- Changes since 1.0.2-develop.62: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b23f98d54fb3d45f922a600f29b0e10a64978fd6...78e668bc97263a9b904ff656c5cb253ae38cda76

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.63@sha256:957c1eec128a8e90d02643f06c157996c83a1efff076d9faa543bef4397e64f8` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.63@sha256:28ab4bcd1068164ba03a8663c3f132be1e2b23f8574d450fd1bc8322e69cc99b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.63@sha256:a465fce019470d75edacc469b1eca7be8f2d3e4841ec8c4cb564058cfc20d538` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.63@sha256:585c15611907de6b93dba3415e6694307c5cb931b9a2773e4d79ce603c9b1525` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.63@sha256:585c15611907de6b93dba3415e6694307c5cb931b9a2773e4d79ce603c9b1525` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.63@sha256:8274c235d662642e34b04e37d4b1d6a8bd77c223240a944958abc5335bf9fd20` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.63@sha256:f07d0b6b474f0640f3c34bf726d0033ae822159b279b40c8bbaf6d68e82fa501` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.63.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.62

<!-- source-commit: b23f98d54fb3d45f922a600f29b0e10a64978fd6 version: 1.0.2-develop.62 -->
Published 2026-12-14. Archive SHA-256 `b1b21483ef179798523be4f901d369cc3b0142c26aab87747eb7b51e57bd64d4`.

- Change: fix(sample-data): crop, livestock and farm-input rows belong to the farmer (#435)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b23f98d54fb3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b23f98d54fb3d45f922a600f29b0e10a64978fd6)
- Changes since 1.0.2-develop.61: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f0bf7a11a47b3201391c34f375d5c8f13c1deb50...b23f98d54fb3d45f922a600f29b0e10a64978fd6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.62@sha256:52f6edf26674b3e2a8792f886a8c94d30aef79721bedd13c01027f8c7555f80f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.62@sha256:9f52b663d9c300b070f662d578dbdcf0f573dd77524e59233c653960fccecb86` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.62@sha256:ddf01e04492ad48dbc00e2e5de0503c0d75d8f1b904e5886b270b74e8d684d1c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.62@sha256:2421dfebd0ab4900e81e972c137fe23d9a85c75b2406391eb54cd590fb0b464b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.62@sha256:2421dfebd0ab4900e81e972c137fe23d9a85c75b2406391eb54cd590fb0b464b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.62@sha256:3c1ac15bfd0b56d9fba07be1423db1a6065904e4c1f433fec0a81c9afac01cd7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.62@sha256:55501c180bcb3c5b84d0a74f582d2b195ede2c46f01ee3df8869aacc3a30ddc5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.62.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.61

<!-- source-commit: f0bf7a11a47b3201391c34f375d5c8f13c1deb50 version: 1.0.2-develop.61 -->
Published 2026-12-14. Archive SHA-256 `b1fc54cfbe62cf40fa58384a1c8561522b9161a550801780827eb40bead138c5`.

- Change: Start the staging version bump again (#434)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f0bf7a11a47b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f0bf7a11a47b3201391c34f375d5c8f13c1deb50)
- Changes since 1.0.2-develop.60: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/65ebdd8a2e710b0ac6c89d8ac7bbc5a654abe1ad...f0bf7a11a47b3201391c34f375d5c8f13c1deb50

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.61@sha256:d22617128c7a54b94a600ffa1eb60c61584baad634777a433f93f5e20864685b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.61@sha256:65075315b7eb3220fef3e1d442247fd544af132771ef294f4d834d0f4ff22a56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.61@sha256:0f7ac58dfe73ca5937ff9766d49ffa94a54109f97019c14d7dced9f0b2304422` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.61@sha256:bd5a3b201b7c7a1efd1e105c3720655a4f7556b27d964a8dd99d193d2167d116` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.61@sha256:bd5a3b201b7c7a1efd1e105c3720655a4f7556b27d964a8dd99d193d2167d116` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.61@sha256:f67fa83d7bd0fa45801b048942c2f602f9728051ad193095d8d82109f5c99a38` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.61@sha256:16d8422c0062e40ac451827b685cad5a1e4f4066349d1609d180b267655645d8` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.61.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.60

<!-- source-commit: 65ebdd8a2e710b0ac6c89d8ac7bbc5a654abe1ad version: 1.0.2-develop.60 -->
Published 2026-12-14. Archive SHA-256 `71cb6bf8d16132482f9f76a8fb48e2ab338d73b1d53d12a97fa4bc2242cd406d`.

- Change: Take the Gen1 form's location codes as sent (#433)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@65ebdd8a2e71](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/65ebdd8a2e710b0ac6c89d8ac7bbc5a654abe1ad)
- Changes since 1.0.2-develop.59: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/596c55dfce910baa8b84a0fffe5013fe6d56be2b...65ebdd8a2e710b0ac6c89d8ac7bbc5a654abe1ad

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.60@sha256:b7202eb15c025def5c7bfbc788c2d4569c42eae0ca75cbb058dbe972ca30770d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.60@sha256:fd6174a3c6455c0443117dda241939a6cd6688b5f989a683cc23407a5911b90d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.60@sha256:1923483c9b0b0ef7efdb2c4c8db44b7ab5336dccef266ed396b9d47f5e88d160` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.60@sha256:b184812c3b22f756584dd6af18f74dfa775536728dce415a4691048e41588a80` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.60@sha256:b184812c3b22f756584dd6af18f74dfa775536728dce415a4691048e41588a80` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.60@sha256:a045a0f68a8f1d51effe4f9cc90edcab7e36ec7ea16c85d68af069ce5f0b61ca` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.60@sha256:4af9d7e0656a4dade623eec4f20e66c0ab0abac7f1578c6fdcb9d44b9c192944` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.60.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.59

<!-- source-commit: 596c55dfce910baa8b84a0fffe5013fe6d56be2b version: 1.0.2-develop.59 -->
Published 2026-12-14. Archive SHA-256 `d2f289978948438abbd62472100bd5470f5855305fbcff2c4c246af7af091b14`.

- Change: fix(sample-data): a farmer loaded under the old 12-digit number is the same person (#430)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@596c55dfce91](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/596c55dfce910baa8b84a0fffe5013fe6d56be2b)
- Changes since 1.0.2-develop.58: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/794e5540d6cc0bc1eb65786025f4a73b1fb0b774...596c55dfce910baa8b84a0fffe5013fe6d56be2b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.59@sha256:27e15931841bd1cb9e29397511a0381cbffcf2a5fd6e214bfc52e8b8ef3eef8f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.59@sha256:87f6fdc8a90ec7c7e503e05d94a63de4a7758e006119151b6efc68b3df0489bb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.59@sha256:1923a82436ad56515d1632f6f98455e641523169bd715b3571b59c7896ce5813` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.59@sha256:4cd1464d10b46531e7a078914f1896dd9a3f8b351327d6e693462a3478d361be` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.59@sha256:4cd1464d10b46531e7a078914f1896dd9a3f8b351327d6e693462a3478d361be` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.59@sha256:dbc739b4d5b5ae6570f6610134a6604859ca3317caedca113093b8de39387ecb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.59@sha256:5d54530d34105fe0a16f245d79bad72e7644bdd112fba56e087259f1fcc7f2dc` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.59.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.58

<!-- source-commit: 794e5540d6cc0bc1eb65786025f4a73b1fb0b774 version: 1.0.2-develop.58 -->
Published 2026-12-14. Archive SHA-256 `a5b9a75cbd800e12b79b3e474b50aff7abb98d67b47619e0ea62e0c908a3e5b1`.

- Change: Use OpenG2P's seed layout: definitions as rows, data migrations in the app, checks in CI (#424)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@794e5540d6cc](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/794e5540d6cc0bc1eb65786025f4a73b1fb0b774)
- Changes since 1.0.2-develop.57: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/dc6da74c624ee71f2347826acc49c2cc11e9ecd2...794e5540d6cc0bc1eb65786025f4a73b1fb0b774

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.58@sha256:733615305c47252ea49b466aee7ec320a1d4be1bcddbad4173f7ce5a5fe709ba` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.58@sha256:bba8204fc456d2e0f69a1dc597a72f03ba971f066357fda05291bb83757f7ee0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.58@sha256:5e70feefca48ae3c0f62d20e1f98eb00f9646492f0a30ff9088b2bc92b9b7510` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.58@sha256:54857cd2f560c74463af60dc58aa8a2f6cceff2099fc11a081b734f9c42d09ca` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.58@sha256:54857cd2f560c74463af60dc58aa8a2f6cceff2099fc11a081b734f9c42d09ca` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.58@sha256:890dae3a92a758791878db85d2a1ef47c23011cc2666bb1de46e57055e187d7c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.58@sha256:15e1fc2b69da25c3cde3f2779e3dfc13ccb71b47b04df5d1ec702dcd5f76c300` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.58.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.57

<!-- source-commit: dc6da74c624ee71f2347826acc49c2cc11e9ecd2 version: 1.0.2-develop.57 -->
Published 2026-12-13. Archive SHA-256 `b40c81e11b00a89c8dab59472ff0131d3ac1c38acf50498f6c83d2936120d161`.

- Change: Let staff portal roles approve through the workflow engine (#384)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@dc6da74c624e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/dc6da74c624ee71f2347826acc49c2cc11e9ecd2)
- Changes since 1.0.2-develop.56: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3bfd7638b4e97b5f59a3e4124461982b4abf33c1...dc6da74c624ee71f2347826acc49c2cc11e9ecd2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.57@sha256:c69a5493bd37ea7cc1621d7bd9c8186d72ee8e7a2ca60bfa447e17af539ddb35` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.57@sha256:c1efcbe964b2a8e2289c0e3e9cda22da951015e8317133ec8c0097e15c093f01` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.57@sha256:bcdfaa42e6778beb3800d78599ba182fa0acbcd08030f77e8e40998a9eb2afc6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.57@sha256:2eb430205bb6d8f4270259e5ab2c2ee70d879fa0ba9870c44f6b757eb5464ed6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.57@sha256:2eb430205bb6d8f4270259e5ab2c2ee70d879fa0ba9870c44f6b757eb5464ed6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.57@sha256:0099b40cedf29ba760d7e62cee1194f610593d735c4e2292959028a610e35986` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.57@sha256:c149e61e8af8a8d5942c6a17aa58c12a4876b4a33a71ab915b92357b5b1db389` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.57.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.56

<!-- source-commit: 3bfd7638b4e97b5f59a3e4124461982b4abf33c1 version: 1.0.2-develop.56 -->
Published 2026-12-13. Archive SHA-256 `0aead0be1de141f9e4c3b6e83fc43a962ebf3ba9471fd0db141a60244fdc3de7`.

- Change: Merge pull request #425 from asmitonweb/fix/gen1-odk-gaps
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3bfd7638b4e9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3bfd7638b4e97b5f59a3e4124461982b4abf33c1)
- Changes since 1.0.2-develop.54: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fac846fdc721e508e9180fa705268eb0822cb48e...3bfd7638b4e97b5f59a3e4124461982b4abf33c1

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.56@sha256:036e809ef49af596100d78c600283525c115c7775cb61944ff8f6c0f18bdfe70` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.56@sha256:80288297e7e0d7690646f6f44e8124878cade6197515f8e64f894ca4d8edde40` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.56@sha256:2b1bbb4b298d58fddc762cab2ce29d8c217c52a5b0ff4c31730b1b34625ea184` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.56@sha256:1cb95283fa0c84aedbc8d7c37553efa9c9c3f0d4970d8fdcfbf41ed9a2b99060` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.56@sha256:1cb95283fa0c84aedbc8d7c37553efa9c9c3f0d4970d8fdcfbf41ed9a2b99060` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.56@sha256:11f85091b8f33ce166ed429029f8f338590bd3b705830b42d0df111167e3fa4a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.56@sha256:3106100798fa05cabdcfed55a24e010db07007a637e0e61666d76478657d8c03` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.56.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.54

<!-- source-commit: fac846fdc721e508e9180fa705268eb0822cb48e version: 1.0.2-develop.54 -->
Published 2026-12-13. Archive SHA-256 `cd376d6c1df385a9e4332acaabbeaea3afae7ab4b87599691b28144b8dc5b666`.

- Change: Test this repository's registry chart templates here (#423)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fac846fdc721](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fac846fdc721e508e9180fa705268eb0822cb48e)
- Changes since 1.0.2-develop.53: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1c17656b08b23e310950e7e951d14a2208b7ba4a...fac846fdc721e508e9180fa705268eb0822cb48e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.54@sha256:f651ed2bfa38d7411a4d8108f512e444193252ada7ace6df52bd26a289dac633` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.54@sha256:e552a5a94570b6deaa8c75d9213ba9758401cbed5787473b3eda049104de9fa1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.54@sha256:c67fec1b631b4ac269427754aaf421429d37e95341f503180a7f6fe8955c6850` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.54@sha256:ae8452ffa1633f7a9d76b79f93d8cb0e3516064935e46f8dbc5dd3b55d8207ab` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.54@sha256:ae8452ffa1633f7a9d76b79f93d8cb0e3516064935e46f8dbc5dd3b55d8207ab` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.54@sha256:24c2696a5afa7c602f768d3661bd6d25c51bb4a53414b2fedf45bacce15cdaad` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.54@sha256:4cbcbd2317bed8b983154fd4cf00af21e091904d51ecd553245d06d370c209eb` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.54.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.53

<!-- source-commit: 1c17656b08b23e310950e7e951d14a2208b7ba4a version: 1.0.2-develop.53 -->
Published 2026-12-13. Archive SHA-256 `cbe22e64d3b565f6f8c6e069ed0aab9f0e7251631d2c78d8138b880aad561aba`.

- Change: Merge pull request #420 from Amen-Zelealem/feat/nidp-fayda-check
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1c17656b08b2](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1c17656b08b23e310950e7e951d14a2208b7ba4a)
- Changes since 1.0.2-develop.52: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/03170b9c40ec50a40f623fb38cc91e10a8692c92...1c17656b08b23e310950e7e951d14a2208b7ba4a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.53@sha256:497654c749b417615542a7e41a5b7223c674951dbf558dc310257e534763d899` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.53@sha256:de8bc0a31f186a579e2d1a55769a1e60a090c7bc326bc00775a438ed838ada45` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.53@sha256:d03cc61483514273642ecaf79ef379fa02c30d41d0b7da1352534de604970760` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.53@sha256:72d797f2c51bc757a6e9320489bbb4e4e9a99f1f7b1c5d243b195e7db3fdd83a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.53@sha256:72d797f2c51bc757a6e9320489bbb4e4e9a99f1f7b1c5d243b195e7db3fdd83a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.53@sha256:dc9d1ed5c5805fc0f830e09f9acc2fc9e025b681f0779864888db3b8155f5101` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.53@sha256:d86656e091547618e70a792b321d12d3840d2e28b747f492639a26e68daac336` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.53.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.52

<!-- source-commit: 03170b9c40ec50a40f623fb38cc91e10a8692c92 version: 1.0.2-develop.52 -->
Published 2026-12-13. Archive SHA-256 `5c66e94704ed4f54037ee6ba2e31c1407beb10e1522663c902a55bef4831a71a`.

- Change: G2R-829: upload the farmer photo under a name the document store accepts (#427)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@03170b9c40ec](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/03170b9c40ec50a40f623fb38cc91e10a8692c92)
- Changes since 1.0.2-develop.51: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/dade52c348925696d02483d52b188eb841301c3d...03170b9c40ec50a40f623fb38cc91e10a8692c92

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.52@sha256:54f23b4fd05285a970fcae101327c191679cf7bcabadc4aac662e02b460ab1b1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.52@sha256:7a13027686505eb85be93f28241459be791cc2e75884c7bf39c3afb2dcefbe3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.52@sha256:ad2e4207330527d1d6cc2e281ba22f6789d335d274c42d7657fb358bdc963ce7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.52@sha256:97069a7470bf8c89ac315542a4b74ce4ccd835b9acc0ae473e512aeaa42601f4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.52@sha256:97069a7470bf8c89ac315542a4b74ce4ccd835b9acc0ae473e512aeaa42601f4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.52@sha256:a996bc44fd0f80f1d81744d39bf5b6fdae079ec79e9f8b8a68f3042c24d9e26c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.52@sha256:a99a740aee39b3966a86eb4fde3725b2b3dbafeb8f0a01266b41295e5380a9e9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.52.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.51

<!-- source-commit: dade52c348925696d02483d52b188eb841301c3d version: 1.0.2-develop.51 -->
Published 2026-12-13. Archive SHA-256 `57ef137976195525c58badaf1c06bb0a958a6f70ed641cfdf69561624bcf5e48`.

- Change: Merge pull request #416 from Amen-Zelealem/feat/land-validate-button
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@dade52c34892](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/dade52c348925696d02483d52b188eb841301c3d)
- Changes since 1.0.2-develop.50: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6ed295d4fc0c9525faaf900de43c6a7c7af481ef...dade52c348925696d02483d52b188eb841301c3d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.51@sha256:c3b6df740a698a56bf2cf3b4376bf0e8cca0cbc070f524fc0685f00cb9e99e00` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.51@sha256:4e9e0afddeaeef61cd1f25e53f50561ef3ce7b1d398c2d4c71202db839f4c515` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.51@sha256:fdf02ad420aa32db9104314e576b9fe8e6e46f06778d9db4712326891e1ed85b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.51@sha256:4131a85c450d23278fb38d8c4a0ef82864756ce7886ea44752acd9e13215f218` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.51@sha256:4131a85c450d23278fb38d8c4a0ef82864756ce7886ea44752acd9e13215f218` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.51@sha256:36b5c140625a61125938c2c183cfd54264e44ea4a252c9ded595d3b8564bfb3c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.51@sha256:d64729bdf9b9697c812fde8fd5f3cc4ff5e73fa94648fb069fb7035cd97dd9f7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.51.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.50

<!-- source-commit: 6ed295d4fc0c9525faaf900de43c6a7c7af481ef version: 1.0.2-develop.50 -->
Published 2026-12-13. Archive SHA-256 `4428ac7109263dbf615e50cb1231edea84f97f2a2765939151262cfc26a10a25`.

- Change: Merge pull request #414 from Amen-Zelealem/feat/nrlais-direct-land-lookup
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6ed295d4fc0c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6ed295d4fc0c9525faaf900de43c6a7c7af481ef)
- Changes since 1.0.2-develop.49: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/95a2da3fd7c290c5f41c65fefdf9b04faec59c90...6ed295d4fc0c9525faaf900de43c6a7c7af481ef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.50@sha256:3eee2ac8a6e0977952b884c74d329ef329463b75ca043ba3464683dd6a83bbed` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.50@sha256:23b350205078a9dc8241272afe1fa3a4b22ef113e88c82e904d3177f232add6e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.50@sha256:84e310e5e9b715b9ea735cfe773df95e1c18d76b903c578f60b6a6e29d27131a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.50@sha256:3643bfeb6687a7fe1493b8754559d0046db6d374772425961548f762381be5ff` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.50@sha256:3643bfeb6687a7fe1493b8754559d0046db6d374772425961548f762381be5ff` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.50@sha256:e12ff415aa0867928d089579d2f324853da93f85a8a603d9cd9321ecbf22d90e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.50@sha256:52d059e59c8189a9cee0a60eeb73522130fe240183c16809207eb1b9153aa0cb` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.50.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.49

<!-- source-commit: 95a2da3fd7c290c5f41c65fefdf9b04faec59c90 version: 1.0.2-develop.49 -->
Published 2026-12-13. Archive SHA-256 `89497bce6d93956a52e34cb84dbade04f650d2eb17c45ccbb31bf19e60d65ce6`.

- Change: Merge pull request #426 from simretyibeltal-commits/feat/prod-deploy
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@95a2da3fd7c2](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/95a2da3fd7c290c5f41c65fefdf9b04faec59c90)
- Changes since 1.0.2-develop.48: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3b3bf62c741eaa53bf7cff27c996cfaad393feba...95a2da3fd7c290c5f41c65fefdf9b04faec59c90

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.49@sha256:6e348ee0c3560116616730dce77c2c502c8117bd411935956bf6a348e69bf69b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.49@sha256:01cf7d2db1eeefb56f9966bc2e0c32fd4e49409411b0bf7c4d4eedba15c93826` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.49@sha256:4700b71fea73056a4770264e373b287efe39805b59500724621a2ad26cb2d186` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.49@sha256:90d370432efb10bd2a7d0369ec6f826e2e8b5a307b09267c6029817ab2de5def` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.49@sha256:90d370432efb10bd2a7d0369ec6f826e2e8b5a307b09267c6029817ab2de5def` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.49@sha256:aeb085605839e7f3b026cf6d99916c260c3278268488f3c7c084640f4f36b117` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.49@sha256:05edee0adf1f862eb99d4e6b4a6044ebefcf9eb2dd6aec9e34f99a5a298958e7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.49.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.48

<!-- source-commit: 3b3bf62c741eaa53bf7cff27c996cfaad393feba version: 1.0.2-develop.48 -->
Published 2026-12-13. Archive SHA-256 `2fda48642aef234eba2ea8eff5c58c0b232f50e1d5146af503e67d43f78a256b`.

- Change: Names in Amharic take Ethiopic (Ge'ez) letters only (G2R-625) (#401)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3b3bf62c741e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3b3bf62c741eaa53bf7cff27c996cfaad393feba)
- Changes since 1.0.2-develop.47: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/46aa181ee14fa6b906aa7a63237810dd771aadcd...3b3bf62c741eaa53bf7cff27c996cfaad393feba

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.48@sha256:2d15005ee70388ed0cd6f53196e47a56f9fdf6497fe220f71ec89756291b8255` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.48@sha256:f2755406bc6abf200901dc4bf12da45be5aedbf14682f0306b697210ce7ae551` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.48@sha256:9479f4b95cc6c1f95fe980f701a7b347ac88f774b63d5e638816797bdde32750` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.48@sha256:d0ab0342787066cbd13aa2fa7cc932e2c6f923fcd9563163a0bcad141cdc6a0d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.48@sha256:d0ab0342787066cbd13aa2fa7cc932e2c6f923fcd9563163a0bcad141cdc6a0d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.48@sha256:17ac2389fa4c1b89babf75f4ada3dbf24b7335b3cf7f1bdf8539c29f2c38726b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.48@sha256:43ac7c42feccf21dc228a8cd8ea99f4a2df8749697dfcc5ae279be7c04869f6c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.48.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.47

<!-- source-commit: 46aa181ee14fa6b906aa7a63237810dd771aadcd version: 1.0.2-develop.47 -->
Published 2026-12-13. Archive SHA-256 `7a86b0c434279952110b63585ef33b6f0235066ea9b9ba86f3c110fcdc7e0246`.

- Change: feat: preview a land's certificate from the Lands table (#415)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@46aa181ee14f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/46aa181ee14fa6b906aa7a63237810dd771aadcd)
- Changes since 1.0.2-develop.46: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b9435d05ae5f9e9f9e8753032dd515a6832d7a18...46aa181ee14fa6b906aa7a63237810dd771aadcd

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.47@sha256:b457353f739fe8669e4b982d33f7035b15f4d68ed1527cfceae8d87eb573174a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.47@sha256:80fd0583cd900c86240bdaf09c39f34275f157c79625f6dc97868ce5e1a27f39` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.47@sha256:fac9ab370163df7659b2e15c9c47e1cc9895fdfcc1d6904368bde7ce6ce0a3d0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.47@sha256:e8db20cfc717ddf8df8690d71111ca43362a8193fdade823ef827e9020162618` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.47@sha256:e8db20cfc717ddf8df8690d71111ca43362a8193fdade823ef827e9020162618` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.47@sha256:d24e34b563e9749f7b50b0bac5347d2e2033b7242fa8975ec2660cd0835b177b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.47@sha256:ee75197acaa058ec159e1ad01ffeee559bccae80e6eeecb19ac13f9c0cc967c3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.47.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.46

<!-- source-commit: b9435d05ae5f9e9f9e8753032dd515a6832d7a18 version: 1.0.2-develop.46 -->
Published 2026-12-13. Archive SHA-256 `e7f964ddefd14649517f867eb4bdce373e39ec5420612d2175ba0d626d266056`.

- Change: Fix the household members table on the farmer form (#422)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b9435d05ae5f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b9435d05ae5f9e9f9e8753032dd515a6832d7a18)
- Changes since 1.0.2-develop.45: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7cb1d3d4059e524c9b928ab8a887981dc18d2af9...b9435d05ae5f9e9f9e8753032dd515a6832d7a18

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.46@sha256:e148982b749ea39947731fbde795bfa5b0506a1ee81c5bb4632fc5074ffdc8ca` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.46@sha256:a995a456fa1da72620d1575cc682acf5887260dd56bc7e8228b011ee4ec59322` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.46@sha256:397ed03b0bf2a7ff6daf004372507ae1971a6f3810fad5f0f7745391911b0b17` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.46@sha256:51d927573df9e34d2b95ec2519e28b4be0a332df4f983c21e02e5cca286c273a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.46@sha256:51d927573df9e34d2b95ec2519e28b4be0a332df4f983c21e02e5cca286c273a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.46@sha256:898a105fc3ead1b8f5cfa75048ba6a49412574acb41fbabaf2dbab170e11a916` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.46@sha256:45a7ae43347f389f71350cf3617795d9d3ccffa738e4b4c3327f9918ee4ca931` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.46.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.45

<!-- source-commit: 7cb1d3d4059e524c9b928ab8a887981dc18d2af9 version: 1.0.2-develop.45 -->
Published 2026-12-12. Archive SHA-256 `0245ac3a01d51716756bf3dbb9d0afa7ba90bc914d00b84a56379885814c1fe2`.

- Change: Merge pull request #413 from anteneh1621/feat/migration-intake-form
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7cb1d3d4059e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7cb1d3d4059e524c9b928ab8a887981dc18d2af9)
- Changes since 1.0.2-develop.44: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d8e6187784b137c24763959b843248f99103d26a...7cb1d3d4059e524c9b928ab8a887981dc18d2af9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.45@sha256:145152c3a514cd5fd643a49e1d0ab8cbdefa68763b44e78054dee4c587e2b5b4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.45@sha256:085dbc91f445ed69c97b2fb6a52dab375cda969799d3164b02c678b5122e17e1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.45@sha256:1af0bcdacbcae2263e479f2416c45f50b2dcbc4b7c46a058a886fd56e2efb4a8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.45@sha256:7580e81a0c436e0e9379cbe8e25c617fcf0531bc70dc34e1334e6682dd544859` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.45@sha256:7580e81a0c436e0e9379cbe8e25c617fcf0531bc70dc34e1334e6682dd544859` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.45@sha256:6202dae412617ccbb356ab5b020047be16922093f428894f067ef7c05654c0a6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.45@sha256:561527776977b0a8f427248b4eadc78dd441e6e7ba03807c7390beaea19b310a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.45.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.44

<!-- source-commit: d8e6187784b137c24763959b843248f99103d26a version: 1.0.2-develop.44 -->
Published 2026-12-12. Archive SHA-256 `c65518757d68cdc3e3252f0833b7826d5a8e6e47237d5c14caac368250921c98`.

- Change: Merge pull request #419 from simretyibeltal-commits/develop
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d8e6187784b1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d8e6187784b137c24763959b843248f99103d26a)
- Changes since 1.0.2-develop.43: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e85b38ee40f7cf667690f358d6d5996e6ca971d8...d8e6187784b137c24763959b843248f99103d26a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.44@sha256:a599c8c3c79942b8c048c3090a29a298e7a78ce19e03623e2133f6a97c835dc3` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.44@sha256:d3773f90b7bff6fdcbc7af9baa7778089089f64a4e511bd716102b387888e14f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.44@sha256:8b8a464f8e9f20bc76dd08a7426ae4a502b09d89d143d88a0120ee37e6ea3cd8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.44@sha256:c01ae2b968739f9d4d54cd0b8717afd056b7cb82d62669c39523a604b1579ff3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.44@sha256:c01ae2b968739f9d4d54cd0b8717afd056b7cb82d62669c39523a604b1579ff3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.44@sha256:6fe9d60a2352358a911d816776794812c3f3b1c8039310fa1d5b8fda2f5b4c98` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.44@sha256:2a28ece949acfd247c83e81d2f6d00d6a03a88ba6b28964884865c13864dcb99` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.44.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.43

<!-- source-commit: e85b38ee40f7cf667690f358d6d5996e6ca971d8 version: 1.0.2-develop.43 -->
Published 2026-12-12. Archive SHA-256 `fac547e588f3d75bb525be48d27e5644a6c0bd37420fcf2f8996b9ba24edafce`.

- Change: Merge pull request #406: Make required fields and the household match Gen1
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e85b38ee40f7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e85b38ee40f7cf667690f358d6d5996e6ca971d8)
- Changes since 1.0.2-develop.42: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7ea5583e822037013a8f31bca1a70b516151abbf...e85b38ee40f7cf667690f358d6d5996e6ca971d8

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.43@sha256:61ea52ef1f2e6c82e7bfad88b1d0048357f85d051db7c4ee4eed42eddc505859` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.43@sha256:292e7df1e5c61069973fdd74fcda8831149f987cb5963df2c19ca0459fa94c19` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.43@sha256:e2f941138b3451243bbcc45f798e8d4dbefec5cea75d4f2df3efde93599f86fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.43@sha256:072023c1b9990fc5c54c77359b86c163fce97b9a91dfeff732e3c1bcb8d22501` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.43@sha256:072023c1b9990fc5c54c77359b86c163fce97b9a91dfeff732e3c1bcb8d22501` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.43@sha256:6136e53afbee834f4ea8e62dcb3dea18120ebc1533af533c269e370ea50537aa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.43@sha256:3de2caaa4d6d8e5138d024568691524625bdb30c449cd94be9558bdb069b26d1` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.43.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.42

<!-- source-commit: 7ea5583e822037013a8f31bca1a70b516151abbf version: 1.0.2-develop.42 -->
Published 2026-12-12. Archive SHA-256 `9a76bda033c1026ce7034882bdf089d14afee76af74f1318611bb61462285531`.

- Change: Merge pull request #411 from anteneh1621/fix/partner-fin-search
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7ea5583e8220](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7ea5583e822037013a8f31bca1a70b516151abbf)
- Changes since 1.0.2-develop.41: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1d4051e7f240cd5b3ef5f63058486ceeae67f44f...7ea5583e822037013a8f31bca1a70b516151abbf

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.42@sha256:01b8c41af49ad88b5a7223e1c7e893fd2b67da8a5cbe4690e0593543009fa939` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.42@sha256:16225f48689eb9516054e0076b793b4ac360601e8b2403f4c46ac739e659fbe9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.42@sha256:dabc936df0e79198ebc9cc383afe4276e5ba9955f761b4b88ced14e32f270c9f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.42@sha256:5e0406d87893d9baf0ac08a103acfc46a667c72612beb628ff5def1ecfb9d00c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.42@sha256:5e0406d87893d9baf0ac08a103acfc46a667c72612beb628ff5def1ecfb9d00c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.42@sha256:fe112a3433000e949330787ae80e0ce2e5cfa2dbca4ac6c4f7b193a64f7823d3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.42@sha256:ef1b6c8afe5baa290d2bf54e5c672d6aeea6200a3aaa1cb0f669520bb19464de` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.42.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.41

<!-- source-commit: 1d4051e7f240cd5b3ef5f63058486ceeae67f44f version: 1.0.2-develop.41 -->
Published 2026-12-12. Archive SHA-256 `ce52a98092f76bed9b5cce9b2b5b56457d807bda8875c7f50ee8fdb5601fd364`.

- Change: Merge pull request #411 from anteneh1621/fix/partner-fin-search
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1d4051e7f240](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1d4051e7f240cd5b3ef5f63058486ceeae67f44f)
- Changes since 1.0.2-develop.36: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ae804ab36fb36e6afe3df9c3039cf59555134abc...1d4051e7f240cd5b3ef5f63058486ceeae67f44f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.41@sha256:0dd21c04724e6232d20da7fc8623b9faf97ec8d66ce02585f61aef22bb7aed15` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.41@sha256:2aee939b4198db57692c5048788ba68420a3694227aab9ac5e3aca7428cd26ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.41@sha256:c64d2ae1ca686bd82f9f6d3cf5402375704bc09e950fcce0c93cc7237368f20b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.41@sha256:0cf22bb65c89b24d3de81d90aeb9a9c6bb3dda28c5c1db56422f72ca52cd00c6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.41@sha256:0cf22bb65c89b24d3de81d90aeb9a9c6bb3dda28c5c1db56422f72ca52cd00c6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.41@sha256:4a3573d70d37e799b83d8aaf85f8b61295e4a7451cf2ff77395bf8a243fa7008` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.41@sha256:c177044fec03834602897f1baadd03c644059eda0af504d6ab6b017884bd0353` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.41.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.36

<!-- source-commit: ae804ab36fb36e6afe3df9c3039cf59555134abc version: 1.0.2-develop.36 -->
Published 2026-12-11. Archive SHA-256 `9ea3eea9e18c7e5b67b422da3182da0ac8cafbc0a58bfa92c2db845d8e2d8cab`.

- Change: Merge pull request #407 from anteneh1621/docs/webintake-backup
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ae804ab36fb3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ae804ab36fb36e6afe3df9c3039cf59555134abc)
- Changes since 1.0.2-develop.35: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/66f47b2f19f889ecad3495bb801049a1158a331e...ae804ab36fb36e6afe3df9c3039cf59555134abc

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.36@sha256:b2f5fdb25b403aad24312a589402188f67f1e5a149598129ce4ca9e6e7876310` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.36@sha256:d4f873db94c6646b4f24d74e134a2747879dd6654aec3e04dedf3b5968644920` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.36@sha256:6fae209e8a53b4af2f3435c666dc505869f06c8fa41095bab2bcc7c1864cf6b1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.36@sha256:91b5e7850ef033fb8729db9fd443a33c83a9a53476796f18bd42fcec88de0b72` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.36@sha256:91b5e7850ef033fb8729db9fd443a33c83a9a53476796f18bd42fcec88de0b72` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.36@sha256:5d377d1258ab78c171e6fb4018ecea29094792c92ee918b2592bc2d5e2fbfa2c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.36@sha256:69204fc6a664a5caa42c31f7e6426916b3f61416e82ec6ef038aedfa2505317c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.36.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.35

<!-- source-commit: 66f47b2f19f889ecad3495bb801049a1158a331e version: 1.0.2-develop.35 -->
Published 2026-12-11. Archive SHA-256 `c53e191a6fa0eeda60c2d4cd0b93a4363b6a7d587c372ce3d0b60829bb4171c6`.

- Change: Merge pull request #398 from asmitonweb/feat/crop-search-response-topic
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@66f47b2f19f8](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/66f47b2f19f889ecad3495bb801049a1158a331e)
- Changes since 1.0.2-develop.34: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3241376549979c8c6010218211bda6fa751aa985...66f47b2f19f889ecad3495bb801049a1158a331e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.35@sha256:f18a038b91a9d9747ca98e46577403e7f044c7762183644a77cfd2265e2ada0e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.35@sha256:d90d334b33307c48b52f040bb031979163e7505c9883ca7cd05f90cc01baf221` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.35@sha256:105bd5473e9d4e7508ed6f5e82d0019d6a45b1185e389c203675028d80bf717a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.35@sha256:567d24327aae8903019c4bbf932bad6e2bd7561139b1a8b1ae60b9a397846baa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.35@sha256:567d24327aae8903019c4bbf932bad6e2bd7561139b1a8b1ae60b9a397846baa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.35@sha256:8ed12b4ac82f48253962b92a7d60c1bce9e4ac07b68ada5ca59ce48e182178be` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.35@sha256:101c31d9ab504b90b374d10d481e20f1916e853eeffb67645cd6f5f6da64f5c3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.35.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.34

<!-- source-commit: 3241376549979c8c6010218211bda6fa751aa985 version: 1.0.2-develop.34 -->
Published 2026-12-11. Archive SHA-256 `c21a9245699d66b34b14e5b81a8a593fd0c230d8ff1faa9aedb84314bc71804d`.

- Change: Merge pull request #405 from Amen-Zelealem/refactor/pula-nrlais-into-enricher-services
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@324137654997](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3241376549979c8c6010218211bda6fa751aa985)
- Changes since 1.0.2-develop.33: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f200879eff61a5925a068ef2dc596261ca5e187a...3241376549979c8c6010218211bda6fa751aa985

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.34@sha256:f375809cfe96d9969fb61dd1c2710c9495489dba9922531dc219e3f0e4af682c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.34@sha256:b27f43a862b7e470db19d6a603bc592c49d8002f1d6aceb960f503c270522b90` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.34@sha256:36d4ca4f2a82dde8e9eabeb71d01fb9d83225e9161b8d4db17df7813fc2556dd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.34@sha256:db89aab6400da351b31611b4b17ac62f8518ba00cdd0a8212e7a572d81b0e193` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.34@sha256:db89aab6400da351b31611b4b17ac62f8518ba00cdd0a8212e7a572d81b0e193` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.34@sha256:ed609bece4a9aca7bbb6c7ef9788fde02cd189d014cc3a57e41487d4b782958b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.34@sha256:6af324a7fd29528f2fe949361e666603976163495bd4aebcd37621e51b63ca49` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.34.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.33

<!-- source-commit: f200879eff61a5925a068ef2dc596261ca5e187a version: 1.0.2-develop.33 -->
Published 2026-12-11. Archive SHA-256 `9a08eab7cd1bf8e6ada3b6f4ed26198e1e8c9d0121bfda5328d868f835b1f132`.

- Change: Merge pull request #404 from anteneh1621/fix/foundation_id_status_fix
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f200879eff61](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f200879eff61a5925a068ef2dc596261ca5e187a)
- Changes since 1.0.2-develop.32: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0843d17faccdaa60e3585104059a6eeefeddbeab...f200879eff61a5925a068ef2dc596261ca5e187a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.33@sha256:0c3a2891d3518334e99b92fc99653e52befba47fc1bdd50734698e6eb9f3ce92` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.33@sha256:d839e71aeefd526d9d1a9fe885c2d092c03aa11a48cb3a5185a2a293df0deaa7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.33@sha256:8ca0ed51f15465659408160f148ceb3e249b58dbad97338148d78ef01d7e139d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.33@sha256:8810ba6cac6fc6bf938d5d02e4f0ad505cab63eb100720ec8b8e7ea0ded607ad` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.33@sha256:8810ba6cac6fc6bf938d5d02e4f0ad505cab63eb100720ec8b8e7ea0ded607ad` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.33@sha256:3d3b0fb2be57fea6d2724f0965fbd78073b28e72462a17fa4e6a9c79379d8d02` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.33@sha256:82d3617c09510a7b4a5924c20aaaf5c983b2c320b7e2c9f5e4be0885cdf8160a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.33.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.32

<!-- source-commit: 0843d17faccdaa60e3585104059a6eeefeddbeab version: 1.0.2-develop.32 -->
Published 2026-12-11. Archive SHA-256 `d91373a6449b9999e97954deddb7e50f25e508abf981b9b04db32140e420ee95`.

- Change: Merge pull request #403 from Amen-Zelealem/fix/optional-farmer-form-fields
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0843d17faccd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0843d17faccdaa60e3585104059a6eeefeddbeab)
- Changes since 1.0.2-develop.28: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b396094d76013be82d4e71046c9b23f544982e35...0843d17faccdaa60e3585104059a6eeefeddbeab

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.32@sha256:08f8ff670ab7bcb689bc6c98484e96c2800019b0a6ca8cc4dc849985b37ae042` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.32@sha256:d46d24405fafabaeb9a917976d57821555b4ebecac261aaa042f10be8704e5a5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.32@sha256:b4e7b90a07292b5cd1a2d03c90b131e49774b33abbd5e96ca17f4bbc382a204c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.32@sha256:e65c6ea6f3c3732e8e76b6335e50cd6480245c85d98f795fa644313f2bc6bcf4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.32@sha256:e65c6ea6f3c3732e8e76b6335e50cd6480245c85d98f795fa644313f2bc6bcf4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.32@sha256:d3b4b60e0e558359d88fd04cab03e38f199271fc692d90be775fad70c82287b0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.32@sha256:1721f8c35a39c0709213f68bfb8c9775bd26e291d55db334b652cf4328511d39` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.32.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.28

<!-- source-commit: b396094d76013be82d4e71046c9b23f544982e35 version: 1.0.2-develop.28 -->
Published 2026-12-10. Archive SHA-256 `aa8d4bcfa1b392bdc4685efa00b66a9938b46bc8f802b81a3be9158614b3a84a`.

- Change: Accept any current_land_use on a Land (#397)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b396094d7601](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b396094d76013be82d4e71046c9b23f544982e35)
- Changes since 1.0.2-develop.26: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a4216d3cd6ac54928f930dfc48d12ffd3973a234...b396094d76013be82d4e71046c9b23f544982e35

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.28@sha256:02753dd008dad9160f710405f3e4ee3d2f97fd2e414f66b637dba2ce21d10eb9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.28@sha256:18ad090975dda203459064cf14be3e493b07e3cbd10e2ec237847022c0bfc2ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.28@sha256:31c723d264c41fd95d4e90dee4e572df1c2aff2b5b4c94ddfeff0cdf734d33fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.28@sha256:e8c93cee37f083f34646187b7df1c9dd60d27c077480562657a3ffd8375af521` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.28@sha256:e8c93cee37f083f34646187b7df1c9dd60d27c077480562657a3ffd8375af521` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.28@sha256:069e8c455a8042c7e9281037a4051ee814b98df9fc33304d2091a737d721b8dc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.28@sha256:230cb478152de395a911714f83e8e239a6ea0072b08c11c67103ee83a7131fe4` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.28.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.26

<!-- source-commit: a4216d3cd6ac54928f930dfc48d12ffd3973a234 version: 1.0.2-develop.26 -->
Published 2026-12-10. Archive SHA-256 `93c4417a6115bfdfca7db92947d982c18751d1bd629498efcf7241e2303f45d3`.

- Change: feat(connector): ingest the Gen1 farmer_profile form (ODK project 7) in New Dev (#399)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a4216d3cd6ac](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a4216d3cd6ac54928f930dfc48d12ffd3973a234)
- Changes since 1.0.2-develop.25: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bbdc27dc60dbc37c85724b8ba6c1b6be6fd77ef9...a4216d3cd6ac54928f930dfc48d12ffd3973a234

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.26@sha256:f13f7d3944b5748cecdfa1df4ab0943a7dd79d82de884e0a5ae36022723ba596` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.26@sha256:99b5069e7113b298f339e83b003c7857f30f7b8b620f6c0cba51cf351b5cf3aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.26@sha256:d4182a26b1e30151de977c447c147d73d6c46400df99f378d316d9a21a885ccf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.26@sha256:b1703742ed415ca73d73d222baf800b028567f0c74259469cbcd0977803ea799` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.26@sha256:b1703742ed415ca73d73d222baf800b028567f0c74259469cbcd0977803ea799` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.26@sha256:ed08765221d817938798896389467b4bcc1a2888abe2b404a683a5164b3e3553` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.26@sha256:41a08171cd848388a719abc12e61825d514c62b2eda667fbb675a852c8280b34` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.26.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.25

<!-- source-commit: bbdc27dc60dbc37c85724b8ba6c1b6be6fd77ef9 version: 1.0.2-develop.25 -->
Published 2026-12-09. Archive SHA-256 `a43f89ed844358c77a014abd2ee79b1c466d0d735dccb1dca7bfbf63b56dd40d`.

- Change: fix(geography): Farmer on the Gen1 geography of openg2p-data #97 (#395)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bbdc27dc60db](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bbdc27dc60dbc37c85724b8ba6c1b6be6fd77ef9)
- Changes since 1.0.2-develop.24: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/cd0e71a7911de3786d446f99f2b7b4180cb13a3e...bbdc27dc60dbc37c85724b8ba6c1b6be6fd77ef9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.25@sha256:d87b3423af87d4569bb7968322176592d33938a447a80603eefbe83347314215` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.25@sha256:6dcec52964e493bef14d0237bbf47dea73da121b8db6dac206f9b73da241a701` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.25@sha256:05fbc6230f8df3c3ce5999c5abed1885fd594ac5a23f54b0f5bd8779ad2a5ef0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.25@sha256:68ad471f0533c83b5b58bfc21dd5e400de4ecea6b4041074ab246debddab7a07` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.25@sha256:68ad471f0533c83b5b58bfc21dd5e400de4ecea6b4041074ab246debddab7a07` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.25@sha256:43dce0e0732888d24db26c20fb9112fc984b689bb395669926189e1259d7f4e6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.25@sha256:77b8a01365a80cd60bca37e9f8e949d2e014e392b200723e570a51a0ae623b53` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.25.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.24

<!-- source-commit: cd0e71a7911de3786d446f99f2b7b4180cb13a3e version: 1.0.2-develop.24 -->
Published 2026-12-08. Archive SHA-256 `a26ed6a0fbecb214e95d92e826ec0d078c1c55f072e5a9e1ecd43545a10bca0e`.

- Change: Remove the unused registry-connector image folder and tidy project metadata (#392)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@cd0e71a7911d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/cd0e71a7911de3786d446f99f2b7b4180cb13a3e)
- Changes since 1.0.2-develop.23: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/78d7760a5fa40428034808731d76c532e4bae9bd...cd0e71a7911de3786d446f99f2b7b4180cb13a3e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.24@sha256:fb00e23a8683bb449f212a24ad84aa8cb72f4d060db6afa52146827849e04ead` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.24@sha256:86e32955790cd9f0f113cbd8e639b651abd916218db5a53706e2ce9be4d4a826` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.24@sha256:fcb364be11cfab0e4e0d9444000163c283111dffa79cb590398ab56daa3aff80` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.24@sha256:ff5926a3b3f1d543e32d48a22fcbc0db6c59c78ffec4cd03b35a5a12fcc89033` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.24@sha256:ff5926a3b3f1d543e32d48a22fcbc0db6c59c78ffec4cd03b35a5a12fcc89033` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.24@sha256:260d37d06c6482eadd46c543b747d80c09ab7feb1ab6a2d0c3611fb14b0d7327` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.24@sha256:7f446a55fa9efa821fec87b9dc0d78f88bc106ef5054ab41ed295cb10b20e46d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.24.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.23

<!-- source-commit: 78d7760a5fa40428034808731d76c532e4bae9bd version: 1.0.2-develop.23 -->
Published 2026-12-08. Archive SHA-256 `7dadcd2394c83875ec7023c86e9e318b8fe4bbc401581efe46333c94db90e97e`.

- Change: Support multiple diseases in Farmer migration target records (#394)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@78d7760a5fa4](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/78d7760a5fa40428034808731d76c532e4bae9bd)
- Changes since 1.0.2-develop.22: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/002562f96f6d9439603c6dcfa3bc88fa8f0ffcef...78d7760a5fa40428034808731d76c532e4bae9bd

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.23@sha256:950919ffc7e050b0e2837e4b3d3d76412dfb514792167e81947efcef4aa1cb16` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.23@sha256:dd71324718dbdeefec0c739ac90d68e9a94603a0b4de4917f66cbdddc3d33b4e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.23@sha256:a32765f79dd18ecd5251a0c19010967b81a3d9eafd38f079a1b487ee23dcf66d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.23@sha256:fc9598e2b8459f11eb1c76706351b26d297626d641c453623a95fe8310d6a2c6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.23@sha256:fc9598e2b8459f11eb1c76706351b26d297626d641c453623a95fe8310d6a2c6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.23@sha256:b996e3361c5becf1271fdba358e522809da51abe396055de25a114fad14067fe` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.23@sha256:d2728ef8032dd38b5caae4ba455f086457738cf2f4043c626495b6f73878c5b9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.23.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.22

<!-- source-commit: 002562f96f6d9439603c6dcfa3bc88fa8f0ffcef version: 1.0.2-develop.22 -->
Published 2026-12-08. Archive SHA-256 `d8fe1acd6046bdffbd3442576746d80b578da9d503c354d4df3bc57f549030d6`.

- Change: Add a PSUT field to the Farmer register (#391)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@002562f96f6d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/002562f96f6d9439603c6dcfa3bc88fa8f0ffcef)
- Changes since 1.0.2-develop.21: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d9e23614ccf00ae4002dd940f9be3c54d4164211...002562f96f6d9439603c6dcfa3bc88fa8f0ffcef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.22@sha256:6296c60cece726a7402cf8bad0143996b5e4fd565fddbe9b0f0f6feb45b89a74` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.22@sha256:f213bfeb377ab1d5edae8fb3fe4e35aba00cafee4d28ee1916b98801dad58453` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.22@sha256:2990eb1fef44245cb8561c2d9aea0ce60d812eabb73bc87af35d44eae98ad80d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.22@sha256:5e2749389573273f0c31241feb890712145f0512e47dcf264dc983b6d65ad9c5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.22@sha256:5e2749389573273f0c31241feb890712145f0512e47dcf264dc983b6d65ad9c5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.22@sha256:b5bb2203f70a8ee05603e1645384c9c85a5ce188d3ef949448e6c05c37c3196f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.22@sha256:7311f92ba388a443474f516e961fe778a4ced5c5a064355cf84ab75b74595698` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.22.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.21

<!-- source-commit: d9e23614ccf00ae4002dd940f9be3c54d4164211 version: 1.0.2-develop.21 -->
Published 2026-12-08. Archive SHA-256 `493ef95b65bc3fa74b31cff1d19ae3fa1a58a1d231cbb77694205f138c1086fa`.

- Change: Deploy: pin the partner API's DCI search settings so the new partner API pod starts (#390)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d9e23614ccf0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d9e23614ccf00ae4002dd940f9be3c54d4164211)
- Changes since 1.0.2-develop.17: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/985ae48e1db83e24b2f9b9c8ba1350399f08b346...d9e23614ccf00ae4002dd940f9be3c54d4164211

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.21@sha256:ad60fa6b5518eddee500b44eae73ec7458537cfa848874a081c9744d199d18bd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.21@sha256:49808ec6c029d2f30f0fa6c33c1e0d79f512bd19369869a56810677df27ef0c6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.21@sha256:77db5bd1698bece9aafb0aa5a38b23b8f8c427b806e1da5958beeb00caa5d151` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.21@sha256:4ce078d99a8587f061931879ae070ad2fd1b970042e61c6eb1b1480e0650cd7e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.21@sha256:4ce078d99a8587f061931879ae070ad2fd1b970042e61c6eb1b1480e0650cd7e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.21@sha256:a05b20d34654150d5a0932b2cc1b97e6da9a65bb63161073c3e0e82ec47eac22` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.21@sha256:743fa8b16514584f70799ac6c8c06237681a41d07cd67004ff66faefb34a94e5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.21.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.17

<!-- source-commit: 985ae48e1db83e24b2f9b9c8ba1350399f08b346 version: 1.0.2-develop.17 -->
Published 2026-12-06. Archive SHA-256 `3f296ce5eb9bb3f0f1088cc594dbdad13ed6f4833d7f04d4a5363c2ed102a509`.

- Change: Merge pull request #383 from asmitonweb/dci-omit-unknown-geo
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@985ae48e1db8](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/985ae48e1db83e24b2f9b9c8ba1350399f08b346)
- Changes since 1.0.2-develop.16: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3b47c5f90f4af60a8ca2a6f96cc42004b2184e08...985ae48e1db83e24b2f9b9c8ba1350399f08b346

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.17@sha256:96fd193d434020c59a6037743710bbcd5f5839fd006d2b1689a0fac7a0f2f40c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.17@sha256:d827a5a638f0a03a2b34a9607cbb2b050ebeabe98f714da7473ba9e67f5dce31` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.17@sha256:c15a73fc169eb8360e28f2be790a7a7ac3602faf2acdbc6fd89ceefd8d7a4d88` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.17@sha256:2ec7e60cab49e363cd763ea845114718112dc4b3b26c050b8955da9c20e2be76` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.17@sha256:2ec7e60cab49e363cd763ea845114718112dc4b3b26c050b8955da9c20e2be76` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.17@sha256:59a7773e4b17cf036815b8610e270190659d2dbac4c12f0fd77ec1842b9016b8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.17@sha256:ee76cfc150a55dedb2f6dc3ad1ee823632751ecfb8ef22b99c31130d611d6a39` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.17.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.16

<!-- source-commit: 3b47c5f90f4af60a8ca2a6f96cc42004b2184e08 version: 1.0.2-develop.16 -->
Published 2026-12-06. Archive SHA-256 `9fb5a0ab9e61fc2843a37a062c57161a13318cf4331c3cf64bbbf834a3e45f75`.

- Change: Merge pull request #382 from asmitonweb/dashboard-reviewed-master-data
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3b47c5f90f4a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3b47c5f90f4af60a8ca2a6f96cc42004b2184e08)
- Changes since 1.0.2-develop.15: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ea852e4bfccfb30587bf6b21cef90e7ca7351f83...3b47c5f90f4af60a8ca2a6f96cc42004b2184e08

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.16@sha256:a1ead413c0e319a38a8206b13c2e16f0f2d60a5a4dfec12c3a3618093331e93a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.16@sha256:89d8c4ecc52b2c7446adb16571405681c48f76f96365d21640c9ef90a3e52862` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.16@sha256:00c72ecad124a87ac2ae07e7c784a4837ad58629f1a6cb24fb55caf26b0e51d5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.16@sha256:a5774419822d5665e9e73467919d865bf5a0925aece4333c711c25e2a79a8282` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.16@sha256:a5774419822d5665e9e73467919d865bf5a0925aece4333c711c25e2a79a8282` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.16@sha256:598458695c60cd91f3bc0daf844dbac832609b048eb8707a8902641156013264` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.16@sha256:afb4b84ff8ef5b8248f3c66c24c1bf454fa5de7f5269054861e165c322b4ad02` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.16.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.15

<!-- source-commit: ea852e4bfccfb30587bf6b21cef90e7ca7351f83 version: 1.0.2-develop.15 -->
Published 2026-12-06. Archive SHA-256 `f6d52e433ad0e5bd8db76905895fafda8954c9e4fc20291cf94c9a3af7a33009`.

- Change: Merge pull request #381 from asmitonweb/dashboard-master-data-url
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ea852e4bfccf](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ea852e4bfccfb30587bf6b21cef90e7ca7351f83)
- Changes since 1.0.2-develop.14: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a333fa06157e75e5a143eca9adfd072b002b27d4...ea852e4bfccfb30587bf6b21cef90e7ca7351f83

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.15@sha256:7c1ec63bb3b2edd27de094e18298e7e0346b02dca4cc3340bb4e75c19d8231ab` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.15@sha256:c2280fa219ffd5847e5b6f0df07d37b61afd80969b6cf39819ceb53e1f4ec7ad` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.15@sha256:9518442472689e675675c384b995922769f7bea486baaf864496e5fe948fdd73` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.15@sha256:bb7bc219022526c0177ac2d0253ab9fdf3b237a53bf9e94d0b10f543bf407917` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.15@sha256:bb7bc219022526c0177ac2d0253ab9fdf3b237a53bf9e94d0b10f543bf407917` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.15@sha256:92406cac3732a6b3c63a4992c8228d31d18be5334490cc00aed5d84841d064f8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.15@sha256:213d2f3fd424d459d9dba03d329f5476e25c23b365a78609cd05eb279f55494e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.15.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.14

<!-- source-commit: a333fa06157e75e5a143eca9adfd072b002b27d4 version: 1.0.2-develop.14 -->
Published 2026-12-06. Archive SHA-256 `c3d9b8e02ae91bd417b588198d8ec1a2ba4530163fca6f8fea1bfd91d07094ad`.

- Change: Merge pull request #380 from asmitonweb/registrant-otp
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a333fa06157e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a333fa06157e75e5a143eca9adfd072b002b27d4)
- Changes since 1.0.2-develop.13: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c7056fc0af26d226bfd2a34be943ef2887edad78...a333fa06157e75e5a143eca9adfd072b002b27d4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.14@sha256:6f3099f135c6b06d2835718ab7f592591f2297e1f01a4cfc6e0b6d81853b2fe9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.14@sha256:bda159d70a3ba3d11ba06fafa3ed05820c9ab126fff9131d9466336991d05df0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.14@sha256:df4a327a48e0c5efa86c26dc859e56e9cea24872f3217b865ca013cffb5f2273` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.14@sha256:2283337589eed18900de3e75d92eaa7c69f27d2e169aaf91c6f24b0b02413c2e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.14@sha256:2283337589eed18900de3e75d92eaa7c69f27d2e169aaf91c6f24b0b02413c2e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.14@sha256:8c95cd310c5234b062ade96bda40a60284c5484fa47f1cf1ff3052a8e8de4ce8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.14@sha256:92209dc836a27933ff4a1ff03ef8ec563abf8857adb9832afcd1c571a4ed4aa3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.14.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.13

<!-- source-commit: c7056fc0af26d226bfd2a34be943ef2887edad78 version: 1.0.2-develop.13 -->
Published 2026-12-06. Archive SHA-256 `43694eb77480a02c2ef0171b60cc124556d6071feaeb90cb19435c4cce7279d0`.

- Change: Merge pull request #379 from asmitonweb/fix/household-head-is-farmer
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c7056fc0af26](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c7056fc0af26d226bfd2a34be943ef2887edad78)
- Changes since 1.0.2-develop.12: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/726e865390b8e9c00c35f103646f28097a579ccb...c7056fc0af26d226bfd2a34be943ef2887edad78

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.13@sha256:758cfb02099d391ed104347c3e732643465c45b584fe68abed4d1b7bfbbe55de` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.13@sha256:2d4eec33e0469acd47d826ed3ed1600fe12e5a743fc3293c4c7896e6de21d484` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.13@sha256:9b49d0f4df28aa617da08cb14d6d30df7a1b60e2ea62cdf1e969c3c89ed61eb4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.13@sha256:419c83cf1e670d6eef75f260c9e899b032704d0c6233b51eda1a2c9136e8a4e0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.13@sha256:419c83cf1e670d6eef75f260c9e899b032704d0c6233b51eda1a2c9136e8a4e0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.13@sha256:fb7943a916833b493443cab7f042b915c040862cb2e87ce11dce6704bf52fd4d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.13@sha256:8bad3e69992804d70332c0c9cf55ce94d6931258c81dd9d1cc9369c0ed2ad03a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.13.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.12

<!-- source-commit: 726e865390b8e9c00c35f103646f28097a579ccb version: 1.0.2-develop.12 -->
Published 2026-12-06. Archive SHA-256 `0b8c834dc167727a4d78cb1a6cebb12d423abf2c53645faa74aa6a65e39fc659`.

- Change: Merge pull request #377 from asmitonweb/docs/delivery-standard
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@726e865390b8](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/726e865390b8e9c00c35f103646f28097a579ccb)
- Changes since 1.0.2-develop.11: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/cd51a862434b35dd2a64e3a1913a814b31a05351...726e865390b8e9c00c35f103646f28097a579ccb

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.12@sha256:58ade90e979bfa3812bf615b2c6cfd78f04e3617a8e8fa8907ca2901a682fe21` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.12@sha256:63533f06352b6b4bc66d9a486578d1531c61b36ced743f27b26b21260a544492` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.12@sha256:88a84ebc79a784c0fc6da10ad4f441bd0d7b3db10c376e84ec55de4561876946` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.12@sha256:aee0f6088c53dcc31c2110c7a76b91ec614a49dcb4de950d377eddb5615bb9aa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.12@sha256:aee0f6088c53dcc31c2110c7a76b91ec614a49dcb4de950d377eddb5615bb9aa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.12@sha256:7e1ba0cf7f45b0208d291a9b6c0039b97c94134b60909a87448f133246448bc0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.12@sha256:e1cbdca49418288a0ae9787bedc97bfc8c7c34f8793135bacdf801ee07388890` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.12.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.11

<!-- source-commit: cd51a862434b35dd2a64e3a1913a814b31a05351 version: 1.0.2-develop.11 -->
Published 2026-12-06. Archive SHA-256 `10d628fa2026a566cffeddeab0601292d21169975f5a2f159f4f06cf0f06e224`.

- Change: Merge pull request #376 from asmitonweb/fix/age-from-birth-date
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@cd51a862434b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/cd51a862434b35dd2a64e3a1913a814b31a05351)
- Changes since 1.0.2-develop.10: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/be9901ad1128addad1099efc6309a5ec9230c420...cd51a862434b35dd2a64e3a1913a814b31a05351

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.11@sha256:a75f3e58ccef3110a9183a5e489d78fe6b6b1d205f04d4c3be1a85f8c9fcd26e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.11@sha256:a5567a33a476f4a2b7d64b05da389ea51336617968c1de951a8c66bf2ce0ddec` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.11@sha256:a92dffac7f92bcb88fa7804c240e7cbacd9ff65d09dbf037bb150bb3b56334d8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.11@sha256:c5e273cd4d57dd53d4a16be16fd8d2959c4a36dd0c60e6e24f7ba4acbf106802` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.11@sha256:c5e273cd4d57dd53d4a16be16fd8d2959c4a36dd0c60e6e24f7ba4acbf106802` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.11@sha256:d5d38eb060d5da13bb605ffc358f3a973855b127bdd44e377f93408df204fe9a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.11@sha256:2bca778146616841f4bec16d318cd745a0dbd6ae1fabcd633b7b7c889a3698ff` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.11.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.10

<!-- source-commit: be9901ad1128addad1099efc6309a5ec9230c420 version: 1.0.2-develop.10 -->
Published 2026-12-02. Archive SHA-256 `e5ff570f39cabf9582daf2eb2d11d7af29c17717a0bc781b915c1c8da13b2c2a`.

- Change: Roll up crops, livestock and farm inputs by farmer in the reporting views (#374)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@be9901ad1128](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/be9901ad1128addad1099efc6309a5ec9230c420)
- Changes since 1.0.2-develop.9: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1fc072879ad27e265382f392fbd0fdb9b3781441...be9901ad1128addad1099efc6309a5ec9230c420

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.10@sha256:7bfedf88738adb674dbec3785e55fd3285be03da8858874cd1c1fec18cdb0a72` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.10@sha256:6c9cb151bc2983c4bfdcfbd0ce2fb15aa05e908e203ced7b218a3e185ba2a534` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.10@sha256:ccc679c4ec2f414d881c80dc1aed4b0d95d53d81ec20a88e1f62c4e8a4449550` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.10@sha256:38d07909513d982c19d2696c4a7301e4be6352f26ce0d5b439c29f0a11be0579` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.10@sha256:38d07909513d982c19d2696c4a7301e4be6352f26ce0d5b439c29f0a11be0579` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.10@sha256:8714dce9d5a339f8f6f87490a16f2e88139d8dbfc362037b620a9ff5b02c85d7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.10@sha256:dc0d859ffd3d4302b2fbfc7d3cc13e7f0e97c8cfbf3224114f512bee04739c28` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.10.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.9

<!-- source-commit: 1fc072879ad27e265382f392fbd0fdb9b3781441 version: 1.0.2-develop.9 -->
Published 2026-12-02. Archive SHA-256 `e0f69a0d5aeab6e7733619f749bb4c4ac230c1c87e5ec52c49bee8da9deda5b4`.

- Change: Farmer IDs are FR- and 10 digits (#363)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1fc072879ad2](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1fc072879ad27e265382f392fbd0fdb9b3781441)
- Changes since 1.0.2-develop.8: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a...1fc072879ad27e265382f392fbd0fdb9b3781441

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.9@sha256:ca6d76fe83b1756a462dd15ef49909536b6316fd3adbd65e36493a7ac0096b71` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.9@sha256:04e284e45882b22aefae1e898b42d8c86b0f534eb3d0138b06206be748bfce56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.9@sha256:3d1f2e9e72a2fb759a8334c758eae6ac6929f8583321c3e1afccf1abb60fe2cb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.9@sha256:134e8fbdd399fced8529bf1efa640f44593d34212a1976ed9aedec07bdc5f4d8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.9@sha256:134e8fbdd399fced8529bf1efa640f44593d34212a1976ed9aedec07bdc5f4d8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.9@sha256:6ccfcf8835b2a153fdd40ba1a9fa4306b8e1fbe511e6eb74263c246176764440` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.9@sha256:4f3911ff9439bea996cf8077616ec58184fdee22546ad0583292ee2e3944c48c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.9.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.2-develop.8

<!-- source-commit: a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a version: 1.0.2-develop.8 -->
Published 2026-11-30. Archive SHA-256 `b2b8c57294ac4dcedd9f87e211b76389c68bb7a6dc3952b512339e7491596e03`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a5eb792a5adf](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a)
- Changes since 1.0.1-develop.7: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1528b329901f291bf689a25c10879802b33cdfab...a5eb792a5adfcdb3839d41e29d7ba79bb5c59f8a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.8@sha256:870455812aac227dac074b9240a9e910d0b3f58bc3b6a9975fd3c2070f8fa0e8` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.2-develop.8@sha256:97daa9f85d3d9a50fb3bd973a400349f73e777a7dcaa2217bf35ad33c1d31d2b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.2-develop.8@sha256:06b9abc3eea9246f87d16720f353233312f6f5da994e907c62ffe207c5cf720e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.8@sha256:15f6f67556eefab77842d0c3801c8957052d5ed44c1e78d188cae9b1e3fcb730` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.2-develop.8@sha256:15f6f67556eefab77842d0c3801c8957052d5ed44c1e78d188cae9b1e3fcb730` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.2-develop.8@sha256:0569409f3a7c017996370d08285100ced78a34c58efba651551c56e9ef298d83` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.8@sha256:b6f9d81b91ea31fdcadb6c0e4ddf075589b95562dcf6ad816b69b68aa49f313b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.2-develop.8.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.1-develop.7

<!-- source-commit: 1528b329901f291bf689a25c10879802b33cdfab version: 1.0.1-develop.7 -->
Published 2026-11-30. Archive SHA-256 `18d455434790046d25cc8353a738aa1a50071edf86ca2dd03f3ef9499b24a94c`.

- Change: feat: check the household head against the farmer's answer; farmer tables as dialogs (#360)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1528b329901f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1528b329901f291bf689a25c10879802b33cdfab)
- Changes since 1.0.1-develop.6: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d8494929d038180166e627ff937a205c57cae5e7...1528b329901f291bf689a25c10879802b33cdfab

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.7@sha256:45bef1f4bb69874279ce4ea4aa9dc4a6cd603719484e4eafe62c06b79aa6db43` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.1-develop.7@sha256:b28bcca1e253cd3061b3f28bc67b7751b290f9f328007201bc38f9d2a6f6f338` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.1-develop.7@sha256:50395b60f4e0ffb06531bcf77c29d7cb584588fd0d831bb59a9620b99a02e342` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.7@sha256:a7a8ae10f004c856e0a4d0cd1212ac2cb7d758cdf315fd82e4cb9e269ed75537` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.7@sha256:a7a8ae10f004c856e0a4d0cd1212ac2cb7d758cdf315fd82e4cb9e269ed75537` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.1-develop.7@sha256:fc6756f8f1a671e8ec479fd88cf9bccf91c7605aa67bfa0500bc309db67f74db` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.7@sha256:a3260218c347b74ecc5b9d75189903942cf28d4f64602222251d403319f376f5` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.1-develop.7.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.1-develop.6

<!-- source-commit: d8494929d038180166e627ff937a205c57cae5e7 version: 1.0.1-develop.6 -->
Published 2026-11-30. Archive SHA-256 `97252ed60951d7e08b6e00024ed64bfffc6c6c188c29ef92447cd34ffde65c81`.

- Change: ci: advance develop version after staging promotion (#366)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d8494929d038](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d8494929d038180166e627ff937a205c57cae5e7)
- Changes since 1.0.1-develop.4: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/84fc6bb2a12a2127543d832897f7f77b99888898...d8494929d038180166e627ff937a205c57cae5e7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.6@sha256:c496ebaffe978cea5626501b0ddcd4a1964744c4562f9912519e6ed45c894574` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.1-develop.6@sha256:c5ecc79f26cab6a91b6540f10312f520647d492fbb7536874e4f082dd1661b19` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.1-develop.6@sha256:a697965ff5a501e017f1eec2f66e85943856685e54f131e31667deeadd21a02b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.6@sha256:2d6139369acd9c978a888daab854fb2f5793aa4665d50c781b73778283710abf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.6@sha256:2d6139369acd9c978a888daab854fb2f5793aa4665d50c781b73778283710abf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.1-develop.6@sha256:2fdec198758fb7b0820799f30016a9095e91a998d5ed763b5a852655ec9975b3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.6@sha256:390ddaff9abe65747e4542cf66bb1eeb7fd0965ee93b2f52956472baeb3fd0f4` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.1-develop.6.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.1-develop.4

<!-- source-commit: 84fc6bb2a12a2127543d832897f7f77b99888898 version: 1.0.1-develop.4 -->
Published 2026-11-30. Archive SHA-256 `dee6b241890e9137f07ef5232601fee0dc97cdefc6f9b9c5c6f010e796a044d8`.

- Change: fix(dci): serialize farmer measurements as JSON numbers (#362)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@84fc6bb2a12a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/84fc6bb2a12a2127543d832897f7f77b99888898)
- Changes since 1.0.1-develop.3: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/36b86369438acaf6f6bfe232d9d50099484db615...84fc6bb2a12a2127543d832897f7f77b99888898

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.4@sha256:cc7583e8deb6962f36d3f643c65d7fedba995c6a3884a6b663082d19889fd810` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.1-develop.4@sha256:16e27afc75d75be6d76477daee693bd62e3584025c44ac8943e6867e46fa81a0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.1-develop.4@sha256:b234e8ca10ed950189b3a212e6cb03183e93801f29568d93c3d6d64e13f2c482` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.4@sha256:fae60dd64e2031418ef788697bca7aa5b098a039ad1e6633d2e3f08fbeab0b0c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.4@sha256:fae60dd64e2031418ef788697bca7aa5b098a039ad1e6633d2e3f08fbeab0b0c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.1-develop.4@sha256:d30d0f69e814b236695e902d41f6a9b05352faa781d755049f95fa549a006c31` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.4@sha256:a621a09a2bd873b2ab5769ff344d5dc2cbebc24fcd7ecf338123f45ed51fe97b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.1-develop.4.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.1-develop.3

<!-- source-commit: 36b86369438acaf6f6bfe232d9d50099484db615 version: 1.0.1-develop.3 -->
Published 2026-11-29. Archive SHA-256 `822213b77a8a10bb8774228ba832569b8b4731bb13f5967cca3a52cb8b8e2216`.

- Change: fix(ci): allow the native worker probe in the job's new folder (#356)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@36b86369438a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/36b86369438acaf6f6bfe232d9d50099484db615)
- Changes since 1.0.0-develop.231: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6c254db5ce0e5619bca78e7c200fe6c602c62d49...36b86369438acaf6f6bfe232d9d50099484db615

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.3@sha256:38f99e8c4eb57d49d058655dc9b162009d36f1e7c027321274944274be2a462e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.1-develop.3@sha256:b057958a87a18aa14261af0e5d8ff7eb810c45f4987a6d4b495c8f73cf8541ea` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.1-develop.3@sha256:2b172b0d8fd84dee03c7e4aac4c265155d0b06eebfce3c7c4ad584472864ed62` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.3@sha256:189a879964af16248e1957b1d5cbf6947cad49ecd514ffe4ffd1d02a5f01263c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.1-develop.3@sha256:189a879964af16248e1957b1d5cbf6947cad49ecd514ffe4ffd1d02a5f01263c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.1-develop.3@sha256:2d22016b3c95d6a4a35b065e21afacb9c2adeab11ad02a0187260e689082e5a0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.3@sha256:2cc2310d157cd9d603afb76b97d88865de3b72751b91b7bb71e290a65863de08` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.1-develop.3.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.231

<!-- source-commit: 6c254db5ce0e5619bca78e7c200fe6c602c62d49 version: 1.0.0-develop.231 -->
Published 2026-11-25. Archive SHA-256 `4cd31d68cd4b0488e0b3c2b267c47196c8080c977795c6acd97872e44163c34a`.

- Change: Staging: take the object-store host from oan-helm's farmer values (#353)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6c254db5ce0e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6c254db5ce0e5619bca78e7c200fe6c602c62d49)
- Changes since 1.0.0-develop.230: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c3862b1317102f18a8f9e8dd2cf93293c80fd2a3...6c254db5ce0e5619bca78e7c200fe6c602c62d49

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.231@sha256:afc6544351ae06ae61db482a14cecb13c094888d31f26236f1a0eac18fe992a4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.231@sha256:cbaefb0f0bf6485d1e22c76854c5e1dc80ccfe48e1178d14e2ce6c14034ecdff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.231@sha256:bb75e809f8c9483a2c6b8f6f712f006a84119ebc2a7113bf5196bf6c0dd7826f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.231@sha256:41db977620b8ed33a25e917301dae31e94090abe8d112a2f409592caab3e5021` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.231@sha256:41db977620b8ed33a25e917301dae31e94090abe8d112a2f409592caab3e5021` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.231@sha256:eed402f620b218f90a1a5394ed9f76491d91bfe771302d53386664f5925148b1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.231@sha256:2300176b31a48bf504748174e792483f930320b76ca9e4ece65369537e6e8dba` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.231.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.230

<!-- source-commit: c3862b1317102f18a8f9e8dd2cf93293c80fd2a3 version: 1.0.0-develop.230 -->
Published 2026-11-25. Archive SHA-256 `84e67e6c397a1b55f5f3c1457facc5d394aa1d07e9b47e128421af98eeec9c44`.

- Change: Merge pull request #351 from asmitonweb/ci/farmer-staging-scm-poll
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c3862b131710](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c3862b1317102f18a8f9e8dd2cf93293c80fd2a3)
- Changes since 1.0.0-develop.229: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f...c3862b1317102f18a8f9e8dd2cf93293c80fd2a3

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.230@sha256:ddb3433fca64e815a3a8b48b7dbe6fc82f5991a9ead02b5c8b87369cd7b949e9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.230@sha256:468ff8d8fea92fa6b4e7932252832cf0f9d169ed5f444f55455c0054300a8390` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.230@sha256:63c402acfa51ca3d0ef1ef55335291db7c48f87ee04645a3fb349f21c5a822ec` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.230@sha256:1f9d415ee02b01d8b1fd44526c21f51c2a213b6c633ad684b150b078a1ed460f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.230@sha256:1f9d415ee02b01d8b1fd44526c21f51c2a213b6c633ad684b150b078a1ed460f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.230@sha256:5f1f92fab30a339358518027bf6ae93c1b72e77c1c6bc4ea2654492c27ff3e40` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.230@sha256:083ba48c8af8ac354d50d21d9ade3c0f648d03f809c3470d0e115b93bec0d5f2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.230.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.229

<!-- source-commit: 0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f version: 1.0.0-develop.229 -->
Published 2026-11-25. Archive SHA-256 `f2a07e267436d4a6262fcb1eb4aa97233a04e051032c44cd50a99235c4a5ccf0`.

- Change: fix: weight household address, not size, for duplicate detection (#349)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0136c449a9d3](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f)
- Changes since 1.0.0-develop.228: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/46e57cd0cf672e8f3b0b5b85a23a94d35f649fb4...0136c449a9d3ea1a3d9f001c4e9d4f8917bf317f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.229@sha256:4a2118e5f2f5f6596cb0ef4ac8eac49c7aed836af38a0eac3a1363bcd7a424bd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.229@sha256:57e1d897c304d5a92e9cdac84eaa820b4dae304daf60900e0ef128252cae6472` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.229@sha256:7241c4bec1a24c6e0aaf840d584d1b2efc2fcc30edbab7f77ed5f60cfad18ad8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.229@sha256:f8ee0e18032c2629303ae2f9690b873fd2d31dd915a208c6f58e1eeba20e1157` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.229@sha256:f8ee0e18032c2629303ae2f9690b873fd2d31dd915a208c6f58e1eeba20e1157` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.229@sha256:d2f9ff12606df3e44bb707ae5a0338675517a815ee1641e11418074023795f46` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.229@sha256:62b312071aef2cee72d231d39d4f1c89c88563ec0a58aa5c2e819077d79ccc35` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.229.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.228

<!-- source-commit: 46e57cd0cf672e8f3b0b5b85a23a94d35f649fb4 version: 1.0.0-develop.228 -->
Published 2026-11-25. Archive SHA-256 `2658c58541f0741ca23146a5c68c0af153287c39dd52b6b9556fa47c26bd31b2`.

- Change: fix: trim surrounding whitespace from Fayda IDs (#348)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@46e57cd0cf67](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/46e57cd0cf672e8f3b0b5b85a23a94d35f649fb4)
- Changes since 1.0.0-develop.227: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7bda4f0ae2cd8b76226392edbd8e8d6dde20ef12...46e57cd0cf672e8f3b0b5b85a23a94d35f649fb4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.228@sha256:27e2d73dd182531fd4ecc1e1b47275586fb1e4d8c4c5df1968007647886227af` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.228@sha256:e52510163a448d8a567d2160f614b152e111786438c376b68c7cc441f4cc4e7a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.228@sha256:b4d4aee233883863e5077efe4eeb687bd4f8445df34bcd65283a8fa22a025e7b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.228@sha256:0523672a5dc34f914b77d2e314271be8c35d5b849b7c9c8e25b4c47f2a1109f0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.228@sha256:0523672a5dc34f914b77d2e314271be8c35d5b849b7c9c8e25b4c47f2a1109f0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.228@sha256:0041cf56ed3191d1b3c92db487659694fe068fd23f0685325faf147240b154ed` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.228@sha256:53bdeca0bd0999f76ff49cc356b6393acef1a0c1789708a52e888bc205344ee0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.228.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.227

<!-- source-commit: 7bda4f0ae2cd8b76226392edbd8e8d6dde20ef12 version: 1.0.0-develop.227 -->
Published 2026-11-23. Archive SHA-256 `e15c32a733b2029a05c81de1d4387eaeb29ddb0918b395a72ed04158884f4c8e`.

- Change: Merge pull request #347 from simretyibeltal-commits/ci/rp-commit-retry
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7bda4f0ae2cd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7bda4f0ae2cd8b76226392edbd8e8d6dde20ef12)
- Changes since 1.0.0-develop.226: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0473d2b791138eb7b1f265dd26d8e48688fef6d3...7bda4f0ae2cd8b76226392edbd8e8d6dde20ef12

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.227@sha256:ae06b3ca11b85937636e5324b977a7e40904b4548242c3e37c8ae8cce6d12bea` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.227@sha256:adca326e5b15ba97619b28264618dbec5098c7a219fb5e285d7acc2991350bc7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.227@sha256:d82c7c50bf15be8977c3aa20ca0a27739923f37b39ca4bd6125b99bf18f19e30` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.227@sha256:5a33eb60dc88e2bfe48dec2b94ecf697be2b6289328bb447959c34d631a1fb57` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.227@sha256:5a33eb60dc88e2bfe48dec2b94ecf697be2b6289328bb447959c34d631a1fb57` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.227@sha256:e2814caacd674a0c5743ad08d61df6548eeae04b95bf6366033a3aff21e5d038` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.227@sha256:8799319913f82f3bc60c4e66faeebc1dfcd1a70ce772a9794b2bde0e0a39d82b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.227.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.226

<!-- source-commit: 0473d2b791138eb7b1f265dd26d8e48688fef6d3 version: 1.0.0-develop.226 -->
Published 2026-11-23. Archive SHA-256 `093e4e23ee621ceff5f443de5a3e376e65ae0f84823c213ed48e59bba7192a30`.

- Change: Merge pull request #346 from simretyibeltal-commits/docs/deployment-release-changelog
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0473d2b79113](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0473d2b791138eb7b1f265dd26d8e48688fef6d3)
- Changes since 1.0.0-develop.224: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/69312021cf4084f335f00d3c4229d5a351f18ab3...0473d2b791138eb7b1f265dd26d8e48688fef6d3

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.226@sha256:8fba739766ea77ba9d48de5f50c364d698528c015bfcaa0f43289ca3091be941` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.226@sha256:6bdfb16a8cea56ccf38b2639d45344c83844dd96fdf1c3014669669ac70d0b3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.226@sha256:4477297be6e01b805c2edec92a89330794e0849a27a231398cc914f6c080adc8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.226@sha256:4ee09e8019d3a90de05b5d1627fdcfca6060a065d76fbb432022efff5f5641c8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.226@sha256:4ee09e8019d3a90de05b5d1627fdcfca6060a065d76fbb432022efff5f5641c8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.226@sha256:69cd81cd7bf73841af610088a25527fd37f29ba985fc0cf1d42208973e3f3836` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.226@sha256:a2936244a0562ba97cbb56e3590e9143b5c5765cfbad824e38ee2aeea87be3b9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.226.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.224

<!-- source-commit: 69312021cf4084f335f00d3c4229d5a351f18ab3 version: 1.0.0-develop.224 -->
Published 2026-11-23. Archive SHA-256 `5f92c779a6111e9a9e1aeeb8711465bc4cd6d23c07135009b3de07d8169cf21f`.

- Change: Merge pull request #344 from simretyibeltal-commits/test/search-text-and-awe-policy
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@69312021cf40](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/69312021cf4084f335f00d3c4229d5a351f18ab3)
- Changes since 1.0.0-develop.223: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8ac3e8fc9074ceff5f158edacbf16e451cf2c626...69312021cf4084f335f00d3c4229d5a351f18ab3

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.224@sha256:790e4b77d705cdfb4bbe438818d603ed13d847b0dcd1006a3fc35676d5a8f343` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.224@sha256:4cc741a247369bd812e058a15c77d9c93d68dc8993d60d5989f0b82b5285eb2e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.224@sha256:0a1e681aa9d5fa2f79649cf51e4b56bde91971d2adf374b51a5a3d9c8a67370d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.224@sha256:73b41751b5051009cf5988825d9bd6a33754b3992794eb67c038c87e46d1d0f2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.224@sha256:73b41751b5051009cf5988825d9bd6a33754b3992794eb67c038c87e46d1d0f2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.224@sha256:911929239d58582e378713258b99aa04d07aaa5b1b412dee2ba57db0bf12a5be` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.224@sha256:80ed57f2ce26d81d569fab2a900d1fd96ea8bc415989d3df2e308cf99d148eb0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.224.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.223

<!-- source-commit: 8ac3e8fc9074ceff5f158edacbf16e451cf2c626 version: 1.0.0-develop.223 -->
Published 2026-11-23. Archive SHA-256 `74cef701d89b86d523e8631057f9abd549ebfd814460933285175d170f6c5567`.

- Change: Merge pull request #343 from simretyibeltal-commits/test/seed-and-consent
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8ac3e8fc9074](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8ac3e8fc9074ceff5f158edacbf16e451cf2c626)
- Changes since 1.0.0-develop.222: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/dabb3e2aad65ba694bd1cf9a16137d3cd30033c7...8ac3e8fc9074ceff5f158edacbf16e451cf2c626

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.223@sha256:f4247007ed2fca208b1680d846dff81d2afa3f2e9e06c74ad9be60ea254fe318` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.223@sha256:9fa31ef32bf3807bd06056d05d6308951d3093a7f6fa9469457bd0adb73f4f0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.223@sha256:71542f60ef70193b67af5cba894d681b64340dc7284f9fc62e088de640ad4598` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.223@sha256:955e8aef3bb41d645a74b70d7546390f703ce3ea1a3e06abbfff2e4e831f0b60` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.223@sha256:955e8aef3bb41d645a74b70d7546390f703ce3ea1a3e06abbfff2e4e831f0b60` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.223@sha256:13568f004d10f0069940ac51b93301c95134a65f4a6a9b2bd378ca17a6b63174` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.223@sha256:0e7d982c9facceea981ebb3b79160c59935425ab8db9de4e3e45b638ad48d242` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.223.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.222

<!-- source-commit: dabb3e2aad65ba694bd1cf9a16137d3cd30033c7 version: 1.0.0-develop.222 -->
Published 2026-11-23. Archive SHA-256 `24d62fe37f8344f282a0730254dca43739b62183f3150dab3033b72488f1e75a`.

- Change: Merge pull request #342 from simretyibeltal-commits/test/metadata-consistency
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@dabb3e2aad65](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/dabb3e2aad65ba694bd1cf9a16137d3cd30033c7)
- Changes since 1.0.0-develop.221: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/560efa1f7902398f6678a766f0cec0915fff9629...dabb3e2aad65ba694bd1cf9a16137d3cd30033c7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.222@sha256:9e542bdeeebc7f6b7d4885c1b3aaf59e4e9f5e2fb12785a97c43b3e48bdd8325` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.222@sha256:1e9614aa05344531a3210783ffdad1d9ddbdf1d9e383a6b229eee228758a1d14` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.222@sha256:6840481c8069edd0f771626e67760939759a23d574e4785bc532b55cb3b88c6f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.222@sha256:0fee86218f6b4af9d09e33a8d84937c815481294f9b1bb617b73aa383a72efd8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.222@sha256:0fee86218f6b4af9d09e33a8d84937c815481294f9b1bb617b73aa383a72efd8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.222@sha256:c084e2c845ef487f39e2e9305f6792e989ac897037442a6bbca8c2734f468c6d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.222@sha256:2cd3b8425a8915ee760012671a89f693ce3525860db51b10909aaa5d0e998ee6` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.222.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.221

<!-- source-commit: 560efa1f7902398f6678a766f0cec0915fff9629 version: 1.0.0-develop.221 -->
Published 2026-11-21. Archive SHA-256 `908d8f54174434860228fb52f14cd875dfb1515f496de0d255a87a7a3ef0685f`.

- Change: fix(deploy): pin the Garage host over saved per-workload MinIO endpoints (#341)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@560efa1f7902](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/560efa1f7902398f6678a766f0cec0915fff9629)
- Changes since 1.0.0-develop.219: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f0fa3b6f3512576afe7c812a28d33964b5d8eb91...560efa1f7902398f6678a766f0cec0915fff9629

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.221@sha256:978767481d201bcf36e66b52e14c39616ab7ca1789ae60c3981cbd99f2b38b28` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.221@sha256:fb16c01c816b3bfcade4dc4ed657a552713208cf5ffe83277580e4c1c855f496` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.221@sha256:1aa5833b5ec2630a955141fb7db816a566802fb5419e61acaec9e4de37f9bd33` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.221@sha256:14737641ff11d16af607ce779327339bf2646bdeb3a7f596413e8feecf61eadf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.221@sha256:14737641ff11d16af607ce779327339bf2646bdeb3a7f596413e8feecf61eadf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.221@sha256:843132681fb022196b0ac502f84fae1a8eeefdd4f323ff353ae5dcc84c190627` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.221@sha256:4460785c66aa39bf47e16bc634b17a09889002bb52b3210c1d3362dcc0ba3035` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.221.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.219

<!-- source-commit: f0fa3b6f3512576afe7c812a28d33964b5d8eb91 version: 1.0.0-develop.219 -->
Published 2026-11-20. Archive SHA-256 `410e081577df6f7fdf71e202395d61d0c3d125d1fc37192b3f62b6ad88a368ec`.

- Change: feat: expose farmer lands in DCI search response and reference scope (#339)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f0fa3b6f3512](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f0fa3b6f3512576afe7c812a28d33964b5d8eb91)
- Changes since 1.0.0-develop.218: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/5fe1f67867b9e2571268206f40324b58f7190a4a...f0fa3b6f3512576afe7c812a28d33964b5d8eb91

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.219@sha256:d0f598c0208514ebb15b372c0d28ab6b8d9b47239df24c281cf8872b87b107d7` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.219@sha256:734f9b239bf0784983a0c6ac6366cccdcfcaddc3d7a4b7f09c85a8bf33a89011` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.219@sha256:3ac7753b6fe4c23ed587a81fd78b2771e5d694ba4af7c022adaeb9f00417739b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.219@sha256:7285557512cd4e3c1c652ed4670398e3c7d6c12e734a065d46e5f28dd025fecf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.219@sha256:7285557512cd4e3c1c652ed4670398e3c7d6c12e734a065d46e5f28dd025fecf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.219@sha256:31d86776a06a36c85072f2f39b75b51bc104588386ebe90210d9ffac63b54f29` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.219@sha256:39af1cd393a010df384319c5818b95f77e216a60f30abc63e64123404a85887a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.219.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.218

<!-- source-commit: 5fe1f67867b9e2571268206f40324b58f7190a4a version: 1.0.0-develop.218 -->
Published 2026-11-20. Archive SHA-256 `e23b95f0d68e30c96b7766d9b97fd8198773fb04174d220d3fb5a0e7fa1e46db`.

- Change: Head of household in the members tables reads Yes or No (#338)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@5fe1f67867b9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/5fe1f67867b9e2571268206f40324b58f7190a4a)
- Changes since 1.0.0-develop.217: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/27f43ca20c3ed8223f6580073c1983d8a47d3072...5fe1f67867b9e2571268206f40324b58f7190a4a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.218@sha256:440bfd6373d4c3f190f260f501fc44c6218ecde43e6d56a8d38c08f91e62bb58` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.218@sha256:916776a19e9b3f9d75fe198483f2c2fff67433a9048d9f9f43c429adc743f7e6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.218@sha256:31eab156ccfc0163730b69364ac8634806966ad897cc4894fe5148eeb0a2bdeb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.218@sha256:977bed2191f69670ffd6d3a5faecd1de5eee1930bab6d83d7ccd8f32faa4589f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.218@sha256:977bed2191f69670ffd6d3a5faecd1de5eee1930bab6d83d7ccd8f32faa4589f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.218@sha256:2959bf326a521dfa98bdd61b15791ed230488397d4be994502f5d47a3b3e2986` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.218@sha256:7062a31e0b662472ad9fc795f58eb8442004eade02de2591e2173f2988b2c157` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.218.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.217

<!-- source-commit: 27f43ca20c3ed8223f6580073c1983d8a47d3072 version: 1.0.0-develop.217 -->
Published 2026-11-20. Archive SHA-256 `b42ff205b070110713c02dbedcf8a2cbe2a849ffa49280085b5ffbcdb5682526`.

- Change: Farmer dashboard reads Master Data for the map and location filters (#337)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@27f43ca20c3e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/27f43ca20c3ed8223f6580073c1983d8a47d3072)
- Changes since 1.0.0-develop.216: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b4f51e0d07566aa978deb6f2946e630e8c16f256...27f43ca20c3ed8223f6580073c1983d8a47d3072

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.217@sha256:350c716c85bcc02eba2a8b8e37195c84614bdecae215dc9a0a1b14749e5726a6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.217@sha256:c157508cf0790c66e8057478ff569ec0595c55df2b94657b59ee2d8a1020bc6a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.217@sha256:94faf8868bf59f5bb9c48bd768b99ce3b4b305679efe6775559b39c33ce5c7cc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.217@sha256:3450f5882ce6c47648517a53531a004378756535309ccfa6876855c70bf41df8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.217@sha256:3450f5882ce6c47648517a53531a004378756535309ccfa6876855c70bf41df8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.217@sha256:a7dc1d59f587227c559688b2326125a2fc7fbcdb3c16f2a6036ea619f629eea2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.217@sha256:43ce266d2efa143def75e8223b61cf9ea54db690c01485d06d9589c0b3a72db8` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.217.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.216

<!-- source-commit: b4f51e0d07566aa978deb6f2946e630e8c16f256 version: 1.0.0-develop.216 -->
Published 2026-11-19. Archive SHA-256 `34e403c45a7330662f62eab8f3c26f595b4f5689034b04e7a9efe6dda6950b40`.

- Change: db-seed: openg2p-data at 97e142e, where every sample person has a source of income (#336)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b4f51e0d0756](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b4f51e0d07566aa978deb6f2946e630e8c16f256)
- Changes since 1.0.0-develop.215: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/afd12b7928bc6d62b52640a439ef164cb169706f...b4f51e0d07566aa978deb6f2946e630e8c16f256

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.216@sha256:a69b444f22e041e1a0a6564b81c33815ed325189130c3c8266de5db3f597cc13` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.216@sha256:74466b1d7280a9f1becf6c70c950a960117e8ce2c9f9e4d7ed524df0e7c7c312` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.216@sha256:18dbdaa090d4552d80f1f23ba0f584429dbecbaa298445f3c2fa945f46076760` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.216@sha256:64d5c7439218b8a6e3d752a537d372c8b3709868b9bda33426141bf6d0eaedd3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.216@sha256:64d5c7439218b8a6e3d752a537d372c8b3709868b9bda33426141bf6d0eaedd3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.216@sha256:27b6afbe94dae2f53eb4578969cac73353b899a0c28dbe3773f216c5349ec687` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.216@sha256:2e4ae0c45678e827cfc78b64697ad44dfcd622f254cab88e35a0c2c333e4e73a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.216.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.215

<!-- source-commit: afd12b7928bc6d62b52640a439ef164cb169706f version: 1.0.0-develop.215 -->
Published 2026-11-19. Archive SHA-256 `90188a453dbe7a4a81e8acbc89f1ef32ef7ba54b1542f559449a8c61c4a58438`.

- Change: Connector: the coordinator is the one builder of the connector images (#335)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@afd12b7928bc](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/afd12b7928bc6d62b52640a439ef164cb169706f)
- Changes since 1.0.0-develop.214: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fffaef50f19a12312c43aee33769c0877db3ac01...afd12b7928bc6d62b52640a439ef164cb169706f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.215@sha256:ce4e258c3a3699cd4687c5e6dcbe7e300c0234e6a487fcd320d45ed9748b43d4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.215@sha256:2be7d72e93065f25378925bd270d0c97a25876f1dcb08c2c354c8d7b795d911b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.215@sha256:b6bcee50a068dbcaaa797ca50e7e8ff723cb85a474064511304009450a2aa422` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.215@sha256:3c4e28580f24176b1df44e229710c8761ac530184b442f18948399e707b72b95` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.215@sha256:3c4e28580f24176b1df44e229710c8761ac530184b442f18948399e707b72b95` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.215@sha256:abee9ca188a84df91e00182d6e9af6d17455a5bc6f830ecb759c8b7986f09139` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.215@sha256:863bd9705292ca416e88f96f22c9d90be8e465fb90b3c2980f9f1aaa2ac55dd2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.215.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.214

<!-- source-commit: fffaef50f19a12312c43aee33769c0877db3ac01 version: 1.0.0-develop.214 -->
Published 2026-11-19. Archive SHA-256 `8b398197931453bb3dc94098cbf9e68038faa644b9e9677afc108d6f99dfc493`.

- Change: Refusals: one message is never counted as two problems (#333)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fffaef50f19a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fffaef50f19a12312c43aee33769c0877db3ac01)
- Changes since 1.0.0-develop.213: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/34c1bb3d5539fa293a5838816be67e2690160541...fffaef50f19a12312c43aee33769c0877db3ac01

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.214@sha256:ae64079fb146cfe4ed0f5de6d627d7b5a6d5dcbdabc097b325e91dfab7872004` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.214@sha256:64caff51f330bffad79f07ff76388d5ded8efd9bb4521e67870e9b8fdd9b7728` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.214@sha256:3a5ea888ad7d9fdc861ffff39db5cfa923cda24d0ee351c9273267c5fb3ba047` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.214@sha256:2a5d853a43cad4affa0441792611d15bdf5e6044c74cad4180cbd3a7a7c10604` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.214@sha256:2a5d853a43cad4affa0441792611d15bdf5e6044c74cad4180cbd3a7a7c10604` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.214@sha256:5d17046298fb59ca494a0dad532ed730a52beac9435c2cb33707500e122d7446` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.214@sha256:da63ea947098be2676ae76453e968ef04e8e66a9673beca0792caf35261a5d7d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.214.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 1.0.0-develop.213

<!-- source-commit: 34c1bb3d5539fa293a5838816be67e2690160541 version: 1.0.0-develop.213 -->
Published 2026-11-19. Archive SHA-256 `c2a32bf2705d66fc3bdbd1691f060281de9c4fae965fd01893781a2cd342105f`.

- Change: Name and version Farmer images from init.yaml (#332)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@34c1bb3d5539](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/34c1bb3d5539fa293a5838816be67e2690160541)
- Changes since 0.0.0-develop.893: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/313e412af8904de870fb08ac19a63cafe805d2b7...34c1bb3d5539fa293a5838816be67e2690160541

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.213@sha256:04ca47c5ee3713bdf2e0b7bbd39acf5b5e86bfb097d140d1a2c0ae82d235ec27` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.0-develop.213@sha256:d6eab72c90345e7274954b408cc5e5dc8e19343bbc54e84e62d460ef6111814c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.0-develop.213@sha256:51a574bea317cec7a861a28170839e9c1151042fd7fa904747ce4031a0c9f618` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.213@sha256:cba351b6e07c2263e03950d137421f9e53e5f38546e20b0aec3f15791dccd3e8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.0-develop.213@sha256:cba351b6e07c2263e03950d137421f9e53e5f38546e20b0aec3f15791dccd3e8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.0-develop.213@sha256:4512cc09b61e32fc6a3b93b9bdc0308d1b13fa389c0b21a6630b8979f7f68f49` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.213@sha256:572bb4113af9b5388f32ae2578280e886940fa430082d5e37dcef3152fd2cf08` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-1.0.0-develop.213.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.893

<!-- source-commit: 313e412af8904de870fb08ac19a63cafe805d2b7 version: 0.0.0-develop.893 -->
Published 2026-11-19. Archive SHA-256 `4dc80bab2d89d44f5247638b9692087af18bdbaf2a22c091287d39490f664d85`.

- Change: Connector: read a release's pre-rename values under their oan names (#330)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@313e412af890](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/313e412af8904de870fb08ac19a63cafe805d2b7)
- Changes since 0.0.0-develop.892: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/26693c00b5837b8de4f7e94bbaa39e4a962f2de5...313e412af8904de870fb08ac19a63cafe805d2b7

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:313e412af890@sha256:22b44cc45b15648e126426c66b39c62b6e1467d44b370ffe4bb1299f2353fafd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:313e412af890@sha256:6455679d44454e965620162b11925b36f0b94f64f9fa0d141be176a9846ffc84` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:313e412af890@sha256:7d9517b97a436dc09aea0a56199c48811a5c285c0aa08d1adab40b0bc587b754` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:313e412af890@sha256:6c10465bc14d12f1439ec25becee5d9b0c5691f996347451516bb0f437e3800b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:313e412af890@sha256:6c10465bc14d12f1439ec25becee5d9b0c5691f996347451516bb0f437e3800b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:313e412af890@sha256:254a747267fd877af02bc71540c6041594577288f0aa3f172b958631ab644f32` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:313e412af890@sha256:5e41b34cd5cddcf6469faf384f7d340e3e44f3d182e003da66ec3804dae1f19c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.893.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.892

<!-- source-commit: 26693c00b5837b8de4f7e94bbaa39e4a962f2de5 version: 0.0.0-develop.892 -->
Published 2026-11-19. Archive SHA-256 `6777c44ab534cbefdf3ee691240e0cbe2e7d18b4dae24c54cb84a1ea0b904df3`.

- Change: Farmer list: the last name header reads Grandfather's name (#328)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@26693c00b583](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/26693c00b5837b8de4f7e94bbaa39e4a962f2de5)
- Changes since 0.0.0-develop.891: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7e720e8b8486b820d368018bab097097e059e0e0...26693c00b5837b8de4f7e94bbaa39e4a962f2de5

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:26693c00b583@sha256:0c84a5bffe2bef8dd09140b7be93cc436be952cbda0217fe3dfaecd7e47d8649` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:26693c00b583@sha256:c7afaec8a28e6c185f51ab8bb7fd8ec8d2eac4e0ed08edb6020bc8e1bc1957ed` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:26693c00b583@sha256:0a265a2cbb4863ba468986d2c4291459f79ce0623682cd6960f0d7f5ca91ace1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:26693c00b583@sha256:8e577ffc7db70861b4dd8b19aabd3952f1e26f333008986be78d6f808e41f62d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:26693c00b583@sha256:8e577ffc7db70861b4dd8b19aabd3952f1e26f333008986be78d6f808e41f62d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:26693c00b583@sha256:15ab6d601d4cae8f4323d42aa13916cdb1b2fa51d8fddda8820dd32e3c32bbc2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:26693c00b583@sha256:db2652327e5531d1dd31b5b6486d86c300de898ed9c730257e420970f4656080` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.892.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.891

<!-- source-commit: 7e720e8b8486b820d368018bab097097e059e0e0 version: 0.0.0-develop.891 -->
Published 2026-11-19. Archive SHA-256 `6a46de607168682a0e5e0afae8c194b08743c52789be70ecb0348b12616ea07e`.

- Change: Deploy only commits whose GitHub checks are all green (#304)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7e720e8b8486](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7e720e8b8486b820d368018bab097097e059e0e0)
- Changes since 0.0.0-develop.890: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c734815f8be803cff4c07bcc1fc8ec808716717f...7e720e8b8486b820d368018bab097097e059e0e0

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:7e720e8b8486@sha256:7d234be011075ceced69038c436ec81537b64321d541c6dd2e65bb9633ed3bdf` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:7e720e8b8486@sha256:342a6273a219a3d6edbf2a95d4759b5473e06f669f3dc208691ccd4575289778` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:7e720e8b8486@sha256:187d9cbb9dc5b1c3ba5329fe36068da02ff80bb193c5a7e5fe6a78627186028f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:7e720e8b8486@sha256:4fbd75786a15a3f4c7454dbbda55fd49c09f10add7d904eb4abe179e74ce906b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:7e720e8b8486@sha256:4fbd75786a15a3f4c7454dbbda55fd49c09f10add7d904eb4abe179e74ce906b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:7e720e8b8486@sha256:0ac6649cbae66bcb7911e4e15cf9a6e325404c57db546f51a0827570435cc0d2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:7e720e8b8486@sha256:68a23745786c2fb6ff3446bc68cd6352d442d9ad94bf20c0edeb84267930a662` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.891.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.890

<!-- source-commit: c734815f8be803cff4c07bcc1fc8ec808716717f version: 0.0.0-develop.890 -->
Published 2026-11-19. Archive SHA-256 `edca3b3c608c094c4fb0fbeffdf8ddd061831e3a5640d78526832ef201264c15`.

- Change: Helm failure diagnostics: give Helm's error line with secrets masked (#327)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c734815f8be8](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c734815f8be803cff4c07bcc1fc8ec808716717f)
- Changes since 0.0.0-develop.888: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/29f98c110066b5259897d5d6d53d2994ff555733...c734815f8be803cff4c07bcc1fc8ec808716717f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:c734815f8be8@sha256:54b2cc4fb35d0bf9cf62b8069419b6d41f5ea08992910296b83438d29e999b56` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:c734815f8be8@sha256:6e8bfd9d9baff4e539fc74aecd846fb6c1c3e034b7c17cbf0c51940f715bba76` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:c734815f8be8@sha256:ae0b86721e6adfc80e1e62a1eb02c680c0824c8498df390801eab5280009f330` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:c734815f8be8@sha256:c00922da57a3bb0b1bee93705a06e4ab3229c48904898604d3fdcd0d603578c7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:c734815f8be8@sha256:c00922da57a3bb0b1bee93705a06e4ab3229c48904898604d3fdcd0d603578c7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:c734815f8be8@sha256:48694c86a08bfa2f8412fe8c56d6a6208865a9b69951626c60e3830c787354a6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:c734815f8be8@sha256:9ae3a5df9fa464cdfdacce3ea9a4668eba088a7206a3ad54400a427122b696c3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.890.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.888

<!-- source-commit: 29f98c110066b5259897d5d6d53d2994ff555733 version: 0.0.0-develop.888 -->
Published 2026-11-19. Archive SHA-256 `4aa3dfca0b9a3fd6ec1e27e1b13499155e0b75267d925aa3376c9e561f4f22ce`.

- Change: feat: align intake photo (4:5, 100 KB) and document attachment (2 MB) limits with Fayda/MOSIP standards (#325)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@29f98c110066](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/29f98c110066b5259897d5d6d53d2994ff555733)
- Changes since 0.0.0-develop.887: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/9ebea1a833c05da90ed6fee3099df915d766ff9c...29f98c110066b5259897d5d6d53d2994ff555733

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:29f98c110066@sha256:9e563ebe1e2378d9f0c3ae72a0e39d9ac681a30d809edeb118d4f87221cab7cd` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:29f98c110066@sha256:831f476135e68f3214d179b34a94539ea5ce6e0bb2ab194fb380e762c8f8d23e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:29f98c110066@sha256:f1d52def52e986f62a830e498996e653767d3405dc4284dbfc8a37103613a818` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:29f98c110066@sha256:ee62b17a39b94106654c13d67edd6903abe4a0b38f127a43db8fe0299f80ece0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:29f98c110066@sha256:ee62b17a39b94106654c13d67edd6903abe4a0b38f127a43db8fe0299f80ece0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:29f98c110066@sha256:68af87c063ac63756f6f89b70ee777063e315b5022eb3556a0822772daa551ca` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:29f98c110066@sha256:46158a4140b01b8609508ebf4090944ed4e88cd3aa50a7d362a56566d3bc6879` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.888.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.887

<!-- source-commit: 9ebea1a833c05da90ed6fee3099df915d766ff9c version: 0.0.0-develop.887 -->
Published 2026-11-19. Archive SHA-256 `bb037bec1bbceee6f55df240493094661124a32785892365c818363b140a5b44`.

- Change: Same mandatory answers on the web intake and the ODK form (#323)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@9ebea1a833c0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/9ebea1a833c05da90ed6fee3099df915d766ff9c)
- Changes since 0.0.0-develop.885: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/689fb98dbb70e73b40e89c374ec2b88d0e3fb4cc...9ebea1a833c05da90ed6fee3099df915d766ff9c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:9ebea1a833c0@sha256:9a88a91c07daa58b93d7de893cf3a4a12e436d2da47949c29b3b8589c7696d07` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:9ebea1a833c0@sha256:352e04f8b53c28dab11f2a1d9540647b622d8132dd7a29189d976c5b35c9dabb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:9ebea1a833c0@sha256:b8cd98c91673d7b8d7fad6b88d45dbd030869161365ca5cc953a6f27f29aa5f6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:9ebea1a833c0@sha256:e5179eb1777ae1bd40ea0e56a1d9fa0ec4634189c9978c639d357202c45df97c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:9ebea1a833c0@sha256:e5179eb1777ae1bd40ea0e56a1d9fa0ec4634189c9978c639d357202c45df97c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:9ebea1a833c0@sha256:96848fc799511d7b7e3060dddd0cbefea92b070409e0eb33af6eeea1d785d2da` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:9ebea1a833c0@sha256:104be2997a9e776ab4fe62c2b0bc244ef11c7a7c688ba8420890228a5f2d654f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.887.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.885

<!-- source-commit: 689fb98dbb70e73b40e89c374ec2b88d0e3fb4cc version: 0.0.0-develop.885 -->
Published 2026-11-17. Archive SHA-256 `759e36ca712e5f52cb57ae32dec27eff0cc1705a7295d1722ed1e77508ea60ca`.

- Change: Staff UI build: read the notification client from the last commit that holds it (#322)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@689fb98dbb70](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/689fb98dbb70e73b40e89c374ec2b88d0e3fb4cc)
- Changes since 0.0.0-develop.876: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/42fea6f75a754161aefbd866846bd939c1d6ee9a...689fb98dbb70e73b40e89c374ec2b88d0e3fb4cc

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:689fb98dbb70@sha256:fe2cd30063ce76371fbcfd98714e9b9b99e03f20292675efcfe51afb07d9b12d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:689fb98dbb70@sha256:7a05a70ed77f243ece7f1bc7263a1dae6d7210324cbf6f50414634f8c076c81b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:689fb98dbb70@sha256:3580642e3db6b9e9e941103b38e84b25caa8a532d8573be5d1740efbb76b3165` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:689fb98dbb70@sha256:d33daaef03bc4f7bff44691d088c78c61e79aea7217622fd09cabeb02145074b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:689fb98dbb70@sha256:d33daaef03bc4f7bff44691d088c78c61e79aea7217622fd09cabeb02145074b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:689fb98dbb70@sha256:ea9bd36c1597a3e9b73f29d7c572b2158deb454841ae43a7f7e390559810a63e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:689fb98dbb70@sha256:6d0b9705f4dcd92149eee3006044a5566e66d174e179dbfe2126ace5a9a06eb2` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.885.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.876

<!-- source-commit: 42fea6f75a754161aefbd866846bd939c1d6ee9a version: 0.0.0-develop.876 -->
Published 2026-11-17. Archive SHA-256 `9d41e2489168d1e3c5edfa4348b7edcaad24b7265f83a2abd1b1d7f164351a80`.

- Change: New Dev dashboards: the sample approvers get Dashboard Viewer (#308)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@42fea6f75a75](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/42fea6f75a754161aefbd866846bd939c1d6ee9a)
- Changes since 0.0.0-develop.873: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b8ddaf93422e72f13bb6a913e3897fddbd2c87ad...42fea6f75a754161aefbd866846bd939c1d6ee9a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:42fea6f75a75@sha256:7e819fbb848de2f3451e595ddd05885261a06e66c1157d677281602e3cd92568` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:42fea6f75a75@sha256:e87dd42109a7f89749c4cd206ca2dbe6f6fdbeb2b1640b9585968c2c32d66885` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:42fea6f75a75@sha256:67886594bf24d1b7eccf521f7e9d8549f5849d28370858a4aa8c4cf70337ba83` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:42fea6f75a75@sha256:ecd134c91dd70a849a8c61d37c7f7ff0e11c37d323988a4b84fa541fdb596a01` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:42fea6f75a75@sha256:ecd134c91dd70a849a8c61d37c7f7ff0e11c37d323988a4b84fa541fdb596a01` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:42fea6f75a75@sha256:a0c95cda276d24c37f7f70f4537fe37663ac477ea9919ede53ad3e27efb5919f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:42fea6f75a75@sha256:f9db8ab81b33f9937341e246fae02376d064027d9c050ad1edf97f2fdb65f990` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.876.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.873

<!-- source-commit: b8ddaf93422e72f13bb6a913e3897fddbd2c87ad version: 0.0.0-develop.873 -->
Published 2026-11-16. Archive SHA-256 `34e45f9c60cd331666949cb9484bde8788a70d97aabc8940b2303f36aed36a74`.

- Change: Connector definitions hook pulls with the connector API's pull secrets (#310)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b8ddaf93422e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b8ddaf93422e72f13bb6a913e3897fddbd2c87ad)
- Changes since 0.0.0-develop.872: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/13c95fa361c1019919f7edcfeae6ba72d56c94d4...b8ddaf93422e72f13bb6a913e3897fddbd2c87ad

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:b8ddaf93422e@sha256:e5d3922d457c27080b6677531eca7a00663ca6e8bf71e275db46362aa3c41862` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:b8ddaf93422e@sha256:2742fbf0ef14881f5c77b698536c91c0de045f3eea7408749dd84d75659cef56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:b8ddaf93422e@sha256:0de7dca3e28d509e80aeaf0031dea2bb26df8fa070f6bed593b441b558e755b9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:b8ddaf93422e@sha256:70bc138df695c5b306d185d4de4546790b50bb70f0e533fc2074413c89384fc5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:b8ddaf93422e@sha256:70bc138df695c5b306d185d4de4546790b50bb70f0e533fc2074413c89384fc5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:b8ddaf93422e@sha256:cc9de6ac7853c58414a11e17e882a7fad6d7c71469cad20674b1052cdc17705c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:b8ddaf93422e@sha256:3e33a373a98a03ef07992eab0e00465fab40b9157c8a1d958ef3cb8e7b514a5e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.873.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.872

<!-- source-commit: 13c95fa361c1019919f7edcfeae6ba72d56c94d4 version: 0.0.0-develop.872 -->
Published 2026-11-16. Archive SHA-256 `a0ec44b423d48fa762b7a0d5b029da8a82fa8236d0e0ae9add19f2bd7289e7d4`.

- Change: One Postman collection for the three registries, passing on New Dev (#307)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@13c95fa361c1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/13c95fa361c1019919f7edcfeae6ba72d56c94d4)
- Changes since 0.0.0-develop.869: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f2297fd6446b3f1c00e991639a43fc95c80a2d71...13c95fa361c1019919f7edcfeae6ba72d56c94d4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:13c95fa361c1@sha256:13de7b56dcfa1b360a64a483a5074c70e62ac7b2f94d60ae91ec4e0f5bf3211e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:13c95fa361c1@sha256:3df12c170f9013b73ae959184ed71f99e95620b736b2f6b97b7c12dbeb8cbd2d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:13c95fa361c1@sha256:cddff5930ff86f7bdee22a896f09c82517a13d29f3ea7b94aeff8f50f3b5365a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:13c95fa361c1@sha256:a03f2b59e383c1378dc42eb770d761ed587f182d7e18bcda04a9ddd03a0dd3b2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:13c95fa361c1@sha256:a03f2b59e383c1378dc42eb770d761ed587f182d7e18bcda04a9ddd03a0dd3b2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:13c95fa361c1@sha256:8b186179c886de1cf94f562b76683e652659f0ea41cef2be089ae985dff15933` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:13c95fa361c1@sha256:f1f4a551e63c746bf8315d6e7fdc670f84e7478f42b3f6a6a9361ab629f55493` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.872.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.869

<!-- source-commit: f2297fd6446b3f1c00e991639a43fc95c80a2d71 version: 0.0.0-develop.869 -->
Published 2026-11-16. Archive SHA-256 `2cd53977cb1373dff3a9637b3cd65d92fb9ab83e8332d632a87d5dd26238c608`.

- Change: Yes/No questions keep the answer No; Farming Type only for farmers (#302)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f2297fd6446b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f2297fd6446b3f1c00e991639a43fc95c80a2d71)
- Changes since 0.0.0-develop.867: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ecfb755bc0eb1da209cb001635defa28964a25ef...f2297fd6446b3f1c00e991639a43fc95c80a2d71

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:f2297fd6446b@sha256:ed1a505914ed742fe68165fdfe7a8cbe180ff297f9b0bde04ece422a01d1fec5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:f2297fd6446b@sha256:31b6b8831e999b08a9ac83cd3d549b43924c6f4de00c9dbb6e1df99ee5a466d3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:f2297fd6446b@sha256:df3f87e31d08374d7bd5e5de4da878bcc180fdcf06a88e310c1c44f3116360e7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:f2297fd6446b@sha256:03456b417a8dc15d2da4a99489c6ba8ed9382cee92a4fe28784d28a856a68e2e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:f2297fd6446b@sha256:03456b417a8dc15d2da4a99489c6ba8ed9382cee92a4fe28784d28a856a68e2e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:f2297fd6446b@sha256:37bdfa024cc36a66e20fef03fde13060a6d752c6857a4da3b17034c2560bb8b1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:f2297fd6446b@sha256:6ce20c59695dfc314b82cd810b1e9c11a6a2cacee4cb71c4a311cb947f05580d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.869.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.867

<!-- source-commit: ecfb755bc0eb1da209cb001635defa28964a25ef version: 0.0.0-develop.867 -->
Published 2026-11-16. Archive SHA-256 `6e1e7810b7771b4387f57fb7cad0fd490ddac55f5c4d13d4fd460f1ffa5cf8bf`.

- Change: Staging operator actions never install a chart older than the running release (#301)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ecfb755bc0eb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ecfb755bc0eb1da209cb001635defa28964a25ef)
- Changes since 0.0.0-develop.865: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4db9d979983b739639ece05110ec940c34253fe6...ecfb755bc0eb1da209cb001635defa28964a25ef

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:ecfb755bc0eb@sha256:ac8a35e5ec116fb3449a01c767d72cbc4bccaeea6522b78b684e0519736e8e27` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:ecfb755bc0eb@sha256:32106d1a9bcbb5788b27f87adf12d54278e3e8a3b8043f2dc84f79beaaf74a1e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:ecfb755bc0eb@sha256:a47419d108c7c03b4ca2629ef645de4d213dedb0982ed25484af6f94b1a84a76` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:ecfb755bc0eb@sha256:30948c76a666d7438f3ccfb4d094e3728c59907ddfedba6e3092631b6bc1a298` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:ecfb755bc0eb@sha256:30948c76a666d7438f3ccfb4d094e3728c59907ddfedba6e3092631b6bc1a298` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:ecfb755bc0eb@sha256:d38d9dbd446e5cd8b71cd0a0c5274ad4a0a0f5388952912e4449066de5cc769c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:ecfb755bc0eb@sha256:2bcbf7877aa12255c66cd706b3c3a8c888e53bb7734803ead04a6db7a09846ed` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.867.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.865

<!-- source-commit: 4db9d979983b739639ece05110ec940c34253fe6 version: 0.0.0-develop.865 -->
Published 2026-11-13. Archive SHA-256 `f046c4e0aa895837694f35052d96b692647114683853f50709636b66971455b0`.

- Change: Reporting views read multi-select columns safely (#297)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4db9d979983b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4db9d979983b739639ece05110ec940c34253fe6)
- Changes since 0.0.0-develop.864: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d1dbe1899224b31e9f973e3737a5484916fb6080...4db9d979983b739639ece05110ec940c34253fe6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:4db9d979983b@sha256:0081da0a23c6730ddb721a739e72271312c161b15756b78b8026d8785698fa17` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:4db9d979983b@sha256:018551b498200ef157ae16dc12d34da95521ea7d821cb5860ebb71d35fa5a53a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:4db9d979983b@sha256:77af81779049f74827eb6785e78d64d48e94f193dad0fdefad3bc5609b5bd473` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:4db9d979983b@sha256:8aa1aed11fcbb7bc7d62343e00ec2c760b3ebeb729531dbe03a22a71b9ec6558` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:4db9d979983b@sha256:8aa1aed11fcbb7bc7d62343e00ec2c760b3ebeb729531dbe03a22a71b9ec6558` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:4db9d979983b@sha256:42ed369c0ee9db33389429635513a0a88c72fc3ac27d139c5ad9aa9f26921da5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:4db9d979983b@sha256:b6ce940d6c2ebc8e44ea3d902b7f9fb353f936888088e21668c332cc3359d8f0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.865.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.864

<!-- source-commit: d1dbe1899224b31e9f973e3737a5484916fb6080 version: 0.0.0-develop.864 -->
Published 2026-11-13. Archive SHA-256 `24063e8f7478996b3e54e08d7a8fad409004db807f34b01249baa52924f293a4`.

- Change: Farmer save: a multi-select answer must be a list (#295)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d1dbe1899224](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d1dbe1899224b31e9f973e3737a5484916fb6080)
- Changes since 0.0.0-develop.862: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/956f88c36283f890f06e9f9c4f5eac64f6217051...d1dbe1899224b31e9f973e3737a5484916fb6080

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:d1dbe1899224@sha256:c72bec26fbd38f4f5823954ca5a89da25fa3be38ea8b6cde404e6e67a33027d6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:d1dbe1899224@sha256:f81699025360619480f54bea37fa3dae3edf450befc52027b4c999560015111e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:d1dbe1899224@sha256:790ba582a3dedfdb81ff64265887c934f062f6b8b7750e6e66c6833e9d0ad9a8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:d1dbe1899224@sha256:8fbd0fc86f4d3520f4476398f39338f708e2778f662851a0c3447dea950b11df` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:d1dbe1899224@sha256:8fbd0fc86f4d3520f4476398f39338f708e2778f662851a0c3447dea950b11df` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:d1dbe1899224@sha256:1ff02d7791237ddfe957c0c7f176e25d728d6cf4ab24ea6862b5a14a2f8a8037` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:d1dbe1899224@sha256:99d7194de21b78b38e0dba74eba097a5efb583355231c8494d3e9066355251c1` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.864.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.862

<!-- source-commit: 956f88c36283f890f06e9f9c4f5eac64f6217051 version: 0.0.0-develop.862 -->
Published 2026-11-13. Archive SHA-256 `74952e0533baee869d54d2bd117ac1ca807f0714ac90780179da956694ac2191`.

- Change: Farmer import: template workbook from the schema, code checks and production guide (#293)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@956f88c36283](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/956f88c36283f890f06e9f9c4f5eac64f6217051)
- Changes since 0.0.0-develop.861: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/8e9928e0a3b9d9c44059861468e9d6473e125fa5...956f88c36283f890f06e9f9c4f5eac64f6217051

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:956f88c36283@sha256:e8a59d7c68cb349f5477ee85c44c4590b960bc8d44ff728b8591ae57a29b318b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:956f88c36283@sha256:bdc3c06b78f5f60570adb0ec62ed8ba4a3c8d915e2ab6cd879d68f19544c33e0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:956f88c36283@sha256:f8dcd6369477bac97906e7cc31671eb377df6efe7814daf43443bedda9abaf4e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:956f88c36283@sha256:557bde5f4d2102de9a3ee4e0ad2d47d8ab90061399c35e489905de05e1db0a06` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:956f88c36283@sha256:557bde5f4d2102de9a3ee4e0ad2d47d8ab90061399c35e489905de05e1db0a06` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:956f88c36283@sha256:2f2c7b0791948eb72b2e148e28cffb205017a764a55a27f7bd17c7e36bc540ed` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:956f88c36283@sha256:0f95ac8babd1a91abe3f27944fb65f5a55d8ba89e347131ae8522e40fb21c883` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.862.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.861

<!-- source-commit: 8e9928e0a3b9d9c44059861468e9d6473e125fa5 version: 0.0.0-develop.861 -->
Published 2026-11-12. Archive SHA-256 `ca4f9de7c6a10f20a25cf677b6df3deb9ba0838a39f1edb1ff88eaf5b0d19a5a`.

- Change: ci(deploy): refactor bump_pin main to remove redundant return 0 (S3516) (#276)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@8e9928e0a3b9](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/8e9928e0a3b9d9c44059861468e9d6473e125fa5)
- Changes since 0.0.0-develop.857: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9...8e9928e0a3b9d9c44059861468e9d6473e125fa5

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:8e9928e0a3b9@sha256:925bfa55af3447ebf4bd6d64377cafe4694fe98e827eede9bb098bf15f2dd822` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:8e9928e0a3b9@sha256:debc6b8c3a6c000c5c30a9e156ddc42ee229df06470417edfb9de2e09e761e55` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:8e9928e0a3b9@sha256:90944dd527e701d23e14b3652d86691371685cb5d9f8afcd55ec7f8f5cc60ae8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:8e9928e0a3b9@sha256:0f05fb71d5cce7c526d4ba422450395962623cb51ac7300c61209ba67a4cac79` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:8e9928e0a3b9@sha256:0f05fb71d5cce7c526d4ba422450395962623cb51ac7300c61209ba67a4cac79` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:8e9928e0a3b9@sha256:114bc14382076976103bf251685864768039886c077983dacd6be8f4e0c6eddc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:8e9928e0a3b9@sha256:087d20fe6668618ed699af466dab25055b1c0fd6629d36378382b3941d70d47d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.861.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.857

<!-- source-commit: f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9 version: 0.0.0-develop.857 -->
Published 2026-11-12. Archive SHA-256 `02700d381007132caf70746039c6295aa883fc71ff934e1a973b8ef6842f051c`.

- Change: Deploy: the ECR refresher is a reviewed new resource (#290)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@f34933b40049](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9)
- Changes since 0.0.0-develop.855: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4aaf98f142e58dda613328f90de7448fdfb16b0d...f34933b40049e06ca30d53bdfbb0b9c4ce42b9b9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:f34933b40049@sha256:fb4bf97e57e553d6b5e30f2f87d1e3d01344c638fd911f72d6695438b7b4f870` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:f34933b40049@sha256:e6fa00695738eb72cafbd1b6a70b318145699110141b94478dc74581795ae026` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:f34933b40049@sha256:7fba8f00a56375a1036cceaab0fac0f41eb3de5884e80820f5be766757996d77` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:f34933b40049@sha256:cc9e4f29b1eaa7cbbdec896af3f48edf29fd1e5a9fa095e22cfc4dcbd3c8aea2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:f34933b40049@sha256:cc9e4f29b1eaa7cbbdec896af3f48edf29fd1e5a9fa095e22cfc4dcbd3c8aea2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:f34933b40049@sha256:aa2430d0a9010e81a38b54340d969d4553ef9650c32bc4518ebc6b996a5e769c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:f34933b40049@sha256:130ff37d7c8b773542fb99941f8998a626de260aeec6cbea4d82ed4c77cfe26f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.857.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.855

<!-- source-commit: 4aaf98f142e58dda613328f90de7448fdfb16b0d version: 0.0.0-develop.855 -->
Published 2026-11-12. Archive SHA-256 `ed686a0919e3542d0da370f55af8d2b2a7a71a879b0402cc1964b2627f0b9653`.

- Change: Chart: the release keeps its own ECR pull secret, refreshed by a CronJob (#288)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4aaf98f142e5](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4aaf98f142e58dda613328f90de7448fdfb16b0d)
- Changes since 0.0.0-develop.854: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a...4aaf98f142e58dda613328f90de7448fdfb16b0d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:4aaf98f142e5@sha256:abb28c484c2a5ee9a20f3af52f284bf6c4cf64ff5953245cc89ac32c95c54261` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:4aaf98f142e5@sha256:78a0b836239d8c12ed4ed1d30fa45919381efb0c635b05a0ea8c594f0de389b9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:4aaf98f142e5@sha256:1565115ec4da5b09821b585eb5f9a32cc394575db0fa278bdc964ea3a1417abd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:4aaf98f142e5@sha256:21a39f2e27ba8d03168bccf4b53a9c82c87aec3e0ed1926476f414f89b7c275a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:4aaf98f142e5@sha256:21a39f2e27ba8d03168bccf4b53a9c82c87aec3e0ed1926476f414f89b7c275a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:4aaf98f142e5@sha256:452df00678f479aaf8e112fca21d8f02929a29c3e05162daa1c364b42230a728` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:4aaf98f142e5@sha256:c5f2fc16c25938c549e6b60fdfa9fec4f69756def5344df741f2028137046b32` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.855.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.854

<!-- source-commit: e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a version: 0.0.0-develop.854 -->
Published 2026-11-12. Archive SHA-256 `7cf18f929382d8b60983b5e49d8f0ca5251def7ec22a395ccee13fbf716dbdb0`.

- Change: Staging: the promotion delivers the Farmer dashboard UI from oan-helm (#286)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e7b12a88065c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a)
- Changes since 0.0.0-develop.853: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/1e21bd9c1c57cc22fff206d2aed7019a7d8389a2...e7b12a88065c60c17a9dfbf5b50b1f1d5792c05a

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:e7b12a88065c@sha256:3192c067c474e9b43ba229b3e105758050b2930e69ee061129026fe0b9d4a4fe` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:e7b12a88065c@sha256:f1b289926341a682a97cc8b67370a066dfd2a5df984e95f2720875a73815366f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:e7b12a88065c@sha256:a314e93f2583b2b29518a4c8d3d3fcb227da5543fee639d0684dcdae79efe00f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:e7b12a88065c@sha256:4e8bc804691f4d6d2c22a0c753a9f2f0836ac0569db35fdc919690a93b3bd0b8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:e7b12a88065c@sha256:4e8bc804691f4d6d2c22a0c753a9f2f0836ac0569db35fdc919690a93b3bd0b8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:e7b12a88065c@sha256:281cd76bbbe0c704494214a4bc94730683e16595a7abe99fc958822bcf865e16` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:e7b12a88065c@sha256:df846582bb6dce97835a0149d89476d2ab8bd1dd35c8a5070f2337891f0e5134` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.854.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.853

<!-- source-commit: 1e21bd9c1c57cc22fff206d2aed7019a7d8389a2 version: 0.0.0-develop.853 -->
Published 2026-11-12. Archive SHA-256 `d5a5ece43ca51f18c6c7040efa0cba8473afa924dffb466664c719c0f743c235`.

- Change: New Dev deploy check: allow the sample loader there (#284)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@1e21bd9c1c57](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/1e21bd9c1c57cc22fff206d2aed7019a7d8389a2)
- Changes since 0.0.0-develop.851: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/bca255b3564f13f42eb4a58682b74441c43d82cd...1e21bd9c1c57cc22fff206d2aed7019a7d8389a2

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:1e21bd9c1c57@sha256:1b051eef395c2a895f717f82bd32fc9c9c852025dc7f512541de75cad7985195` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:1e21bd9c1c57@sha256:8feaf32b918d10e1a700e1eaf86ab6a3ab82739108188be3fa2203f65c89c87a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:1e21bd9c1c57@sha256:3ec720ec75b983c17a48f37e27c01a47255967d7d1387e3aa2790a533b106b55` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1e21bd9c1c57@sha256:b0d59f39ef6474e5c6987b0f09ee415e50b500800943d828e3493e02513d61af` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:1e21bd9c1c57@sha256:b0d59f39ef6474e5c6987b0f09ee415e50b500800943d828e3493e02513d61af` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:1e21bd9c1c57@sha256:815963508372966d7a5cefd534ec353491566e9785863712f0405bb12bf8ce41` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:1e21bd9c1c57@sha256:b7401c033d227e825c02064a70c8651a3a60cd2b5881065ffe669fc9fe8e1cd0` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.853.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.851

<!-- source-commit: bca255b3564f13f42eb4a58682b74441c43d82cd version: 0.0.0-develop.851 -->
Published 2026-11-12. Archive SHA-256 `8829c2e400790935578dbcd855c5b1ed1054ee64e504e77ed82a284e1dd638d5`.

- Change: Staging: unpause the Farmer ODK connector definition (#281)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@bca255b3564f](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/bca255b3564f13f42eb4a58682b74441c43d82cd)
- Changes since 0.0.0-develop.850: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/35c4c97bf1d708989adf68eee8b8c598a86c2112...bca255b3564f13f42eb4a58682b74441c43d82cd

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:bca255b3564f@sha256:358319cc27140cea051bc6790a1df384ef2a8073b936e0f4a0a6ea6555fdf2c1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:bca255b3564f@sha256:048f7e5d4d1eb84d1512660b3b931befb29b89bc22fa262c55216186b164e586` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:bca255b3564f@sha256:2997ed814ad42e6116e723c9fa32625d566a14f6437fcfe0a5fe4405b05335da` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:bca255b3564f@sha256:b36cfe372d23a5df9e011b3f87bb9a41e4de6a5c474b6ff7d30ec4f374a9bcc5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:bca255b3564f@sha256:b36cfe372d23a5df9e011b3f87bb9a41e4de6a5c474b6ff7d30ec4f374a9bcc5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:bca255b3564f@sha256:140d019a077a9b4ba3fb9d5da13dcd032843a7c9bbd958d417c8a6ef4821ba8a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:bca255b3564f@sha256:0e43d4f329ba948d4e8ff060b505b6c67175e7fa8bea38387065571af979b376` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.851.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.850

<!-- source-commit: 35c4c97bf1d708989adf68eee8b8c598a86c2112 version: 0.0.0-develop.850 -->
Published 2026-11-12. Archive SHA-256 `5b811f8e9c3ee7418186c2b2f08b2140c0f3a06f090a1977d98addd1a415cbe9`.

- Change: Staging promotion upgrades the Farmer connector to oan-helm's staging values (#279)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@35c4c97bf1d7](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/35c4c97bf1d708989adf68eee8b8c598a86c2112)
- Changes since 0.0.0-develop.849: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/e959ce748a0673cbf66878bfe36fd0e681a398ac...35c4c97bf1d708989adf68eee8b8c598a86c2112

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:35c4c97bf1d7@sha256:5e5a0ca4b9deeca3f1c58c93f7acf7b4c8efea4e863a95ab56790c5609a605c5` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:35c4c97bf1d7@sha256:c91570766c811357f536f2d799b05825d13b48ffcb8880edf6b57f992f341f92` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:35c4c97bf1d7@sha256:71db82071059ed52c2eefd61530b979375e3a690320df4335054cde72b32b41a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:35c4c97bf1d7@sha256:7ac442424c6e2a95de1f8991650ef73adc78fd6c623aa1c6e2fd6d2a8388db6b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:35c4c97bf1d7@sha256:7ac442424c6e2a95de1f8991650ef73adc78fd6c623aa1c6e2fd6d2a8388db6b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:35c4c97bf1d7@sha256:b924af00e2bcf53b8deeb0c9f7c97934364f1a298efc517e419d9cc8d0175733` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:35c4c97bf1d7@sha256:bfac253bddb0779469e71dbda593163ae350701689854fbcc33968483c24969a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.850.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.849

<!-- source-commit: e959ce748a0673cbf66878bfe36fd0e681a398ac version: 0.0.0-develop.849 -->
Published 2026-11-12. Archive SHA-256 `57dba3914c4f1e88f196bd21e9fe241bfa96868735f3483175ff075fb778e614`.

- Change: Give the sample approvers their declared password after every deploy (#277)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@e959ce748a06](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/e959ce748a0673cbf66878bfe36fd0e681a398ac)
- Changes since 0.0.0-develop.848: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d1b420dc667b17d74ea588d0e225fc7eac0757e8...e959ce748a0673cbf66878bfe36fd0e681a398ac

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:e959ce748a06@sha256:dee9fdf9bc6bcd6eb7a55ab3a078a2eaea0cb6d9cb5530635bbb4c5b0359ac06` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:e959ce748a06@sha256:b535802c6374fa417aae4df1fb2076bb68a2447bd218c60bae6e92522a8cacd7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:e959ce748a06@sha256:a4b2b51735145a1397b581f20df39fde0c8a1e32237e66937fb5ffee76adfdbd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:e959ce748a06@sha256:fadb802f0594c3af478154dc74f816a90846877aca958150b01fcf7aec741f52` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:e959ce748a06@sha256:fadb802f0594c3af478154dc74f816a90846877aca958150b01fcf7aec741f52` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:e959ce748a06@sha256:2e04dba6ee25b3d200cf417867726560ed4995a03008db8aeab6a8ab45f2bf89` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:e959ce748a06@sha256:0cd52268042b451d3985468262501855245dfc87d77e12c2b64cded60c4f2345` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.849.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.848

<!-- source-commit: d1b420dc667b17d74ea588d0e225fc7eac0757e8 version: 0.0.0-develop.848 -->
Published 2026-11-12. Archive SHA-256 `e770541558cb1c71928975633139706cd43ade62965a747259b953d30933c5e9`.

- Change: Staging Farmer moves to the qa.oanstaging.com scope (#273)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d1b420dc667b](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d1b420dc667b17d74ea588d0e225fc7eac0757e8)
- Changes since 0.0.0-develop.847: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/5986e4dc9fd5273e71563202b858e1361bcdc48e...d1b420dc667b17d74ea588d0e225fc7eac0757e8

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:d1b420dc667b@sha256:20c70a841acbef01209864229e63518b936c0dcb2b81dde7163c5336df38aae4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:d1b420dc667b@sha256:a16ca1792974c11834e9a51930ae74221275be4f77093580f8cd0e16a9a3a14e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:d1b420dc667b@sha256:6ab5af40ab7118b53a62f1c9429484d3f31843925e28e93b92485c1fc0a6c0da` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:d1b420dc667b@sha256:1167186a26a72999f7a1a4d0af0856c5099ef436753023b605a865fb32414411` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:d1b420dc667b@sha256:1167186a26a72999f7a1a4d0af0856c5099ef436753023b605a865fb32414411` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:d1b420dc667b@sha256:3fdcada2dbf85948e4f101350bc2da05e52cca2f59c527c27077f955408bee03` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:d1b420dc667b@sha256:fb6558c1c46a0dc2b3187204378207c412cbb4ded1a3f47c8f255bbdc960c695` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.848.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.847

<!-- source-commit: 5986e4dc9fd5273e71563202b858e1361bcdc48e version: 0.0.0-develop.847 -->
Published 2026-11-11. Archive SHA-256 `b787763b26d4e6b4a3c2ce4070df056eabefe1c25f320b1019d75a84c4be97cc`.

- Change: Give the active Farmer connector its reviewed admin login (#274)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@5986e4dc9fd5](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/5986e4dc9fd5273e71563202b858e1361bcdc48e)
- Changes since 0.0.0-develop.846: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/83049b98b473162e9f8c50b400f990983d69a197...5986e4dc9fd5273e71563202b858e1361bcdc48e

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:5986e4dc9fd5@sha256:41bae320612b9249758c6d2026ac19fcd8f719f89291cd48b19899b24b32787d` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:5986e4dc9fd5@sha256:cf5ed5f9dbd9153a7fe8a553f939e688f0d76c5ed3fbbe02f02e4289780a798e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:5986e4dc9fd5@sha256:c76c11a99becae1980a985514c2a6b9185612eb69b39609557f2bee7de000048` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:5986e4dc9fd5@sha256:707c23064923f3214d879152976499e2c2a64d4ae9992fe08a335cd4dc66f8f5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:5986e4dc9fd5@sha256:707c23064923f3214d879152976499e2c2a64d4ae9992fe08a335cd4dc66f8f5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:5986e4dc9fd5@sha256:a9b48eb1148691d7b56ec3eeaa5997077d7acaa53f33bfa65e626546f7620dad` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:5986e4dc9fd5@sha256:d99bdb4343acb986c7a2a619320e5054b585aeea8e6595f6e03ab31bd7f76c96` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.847.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.846

<!-- source-commit: 83049b98b473162e9f8c50b400f990983d69a197 version: 0.0.0-develop.846 -->
Published 2026-11-11. Archive SHA-256 `b097f2f4cb875057b800195cff08a654b77bd9f4283dbe6296eae967c8d95194`.

- Change: Re-publish farmers whose first notice carried the TEMP- placeholder (#272)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@83049b98b473](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/83049b98b473162e9f8c50b400f990983d69a197)
- Changes since 0.0.0-develop.845: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/51b906f97be0c7b824b240d1936906fe81fa64b4...83049b98b473162e9f8c50b400f990983d69a197

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:83049b98b473@sha256:be712dc85c6db7a13abe3e0a94cfd504fb73168657f7dee1871bdfb684563e67` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:83049b98b473@sha256:d874f25953b6ac2b2e3cad23fd8be7c51b3ff048155d260f4f8e2ec29106117c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:83049b98b473@sha256:6954c34296f0fbd71fbd57f4897d45183001be33d45594341e5417d8d316009f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:83049b98b473@sha256:d316886298b2cb82107c240293d948e1cc87c627e640d95931d1a3126454119b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:83049b98b473@sha256:d316886298b2cb82107c240293d948e1cc87c627e640d95931d1a3126454119b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:83049b98b473@sha256:9b1de2e604a38ecb95f0314b3ff2b4807980dd5720d06c11a443b8679f40292d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:83049b98b473@sha256:692d81d2fae5aeba49f3a34f6897eb3982e9d7364e7f8a176d15ace9acd57a22` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.846.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.845

<!-- source-commit: 51b906f97be0c7b824b240d1936906fe81fa64b4 version: 0.0.0-develop.845 -->
Published 2026-11-11. Archive SHA-256 `333fdc9d4f5256700a22cd1b9e42053afd793158b4045d2b51b2492c075e6521`.

- Change: Staging promotion applies the declared connector definitions (#271)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@51b906f97be0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/51b906f97be0c7b824b240d1936906fe81fa64b4)
- Changes since 0.0.0-develop.844: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/fd9d33ce18fd3ff6cc2b0becac75304900839a55...51b906f97be0c7b824b240d1936906fe81fa64b4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:51b906f97be0@sha256:338ce16c2e052161ad5601823bcf6e5a31848c575e63dade7c998fae8fae209b` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:51b906f97be0@sha256:33e317e2c8a3ba803a1bf28dcfb60a669d938f6b0d2cd34a753a929fc806abdd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:51b906f97be0@sha256:d1928024d398f9577f7938debf1561da3a8183d42edb19c36bc252897bf5be85` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:51b906f97be0@sha256:e9fc24d734f3826b3374263f061ea9aa8c1cc8aa8cfce37e2900d54ed754ce4b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:51b906f97be0@sha256:e9fc24d734f3826b3374263f061ea9aa8c1cc8aa8cfce37e2900d54ed754ce4b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:51b906f97be0@sha256:1a1d5ae721957daf515fff9062f21d4fcbc4ed71202d62d6ca5de328f7b2f248` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:51b906f97be0@sha256:eab45829a67d9c8015e18c593b70f17f1f12540754a3bcb1a8d31b625095d058` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.845.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.844

<!-- source-commit: fd9d33ce18fd3ff6cc2b0becac75304900839a55 version: 0.0.0-develop.844 -->
Published 2026-11-11. Archive SHA-256 `c6de10dbc4f724e5d3d0c4cc7d8b07de92cea887ad18c890bfdc84740760cfb1`.

- Change: Sample loader: a failed head's members don't stop the load; no samples is SKIPPED (#269)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@fd9d33ce18fd](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/fd9d33ce18fd3ff6cc2b0becac75304900839a55)
- Changes since 0.0.0-develop.843: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3e841ba3e9f53dd08a3a276accb5c3de1552c32c...fd9d33ce18fd3ff6cc2b0becac75304900839a55

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:fd9d33ce18fd@sha256:63de1bec53aae52f4a03785f4717f867fcacb0eae2d97e841821465d2672ce76` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:fd9d33ce18fd@sha256:f56af7f2af1453413be76334c41e350583fbcfeaa99014d0d82f92597ce3b7d0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:fd9d33ce18fd@sha256:032f10ac3686aff4a23fc0f51962e6c3eff958c3d511ae46aa7d5745529bb470` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:fd9d33ce18fd@sha256:ff9ee7f10078c70ad15ba81a4419b9345dd5303d4ef78c8d99473711af12f438` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:fd9d33ce18fd@sha256:ff9ee7f10078c70ad15ba81a4419b9345dd5303d4ef78c8d99473711af12f438` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:fd9d33ce18fd@sha256:441b7f6af55323ce4c0a1dac315c3f7b583624ba7e1d2ba11eaf65f467f7242d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:fd9d33ce18fd@sha256:85fe11ffbcb410e526cb98d76a142ea51e4cad6c64d70bf4eaf4373af0d971c6` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.844.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.843

<!-- source-commit: 3e841ba3e9f53dd08a3a276accb5c3de1552c32c version: 0.0.0-develop.843 -->
Published 2026-11-11. Archive SHA-256 `e3fd2d9a4ef759bab3bdb1baba8441802693b9a966b9984d935a54373852903a`.

- Change: Sample loader: one stuck intake no longer stops the load; staging shows the summary (#268)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3e841ba3e9f5](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3e841ba3e9f53dd08a3a276accb5c3de1552c32c)
- Changes since 0.0.0-develop.842: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d...3e841ba3e9f53dd08a3a276accb5c3de1552c32c

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:3e841ba3e9f5@sha256:816bade6f3b15bcca7dc6a46803d0cd147874c738fbce3d8ff0063581b9a7b17` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:3e841ba3e9f5@sha256:947a234b3c5249d1c6bcfa1affdee05382b844c00e669ac5189fff8352798629` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:3e841ba3e9f5@sha256:3ccdc838058ec667c78120cbeec08b1ed2f57c634f65dfac7ffe6bf51f991fac` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:3e841ba3e9f5@sha256:1046f27c1733ad2fc9d9596b16c229a755b2c953097f9caa8b5831768c4a714b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:3e841ba3e9f5@sha256:1046f27c1733ad2fc9d9596b16c229a755b2c953097f9caa8b5831768c4a714b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:3e841ba3e9f5@sha256:b120a514eff2fbb6a5ca421c9ba45ab0be94076a0655831acbad6fabed6ef2c8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:3e841ba3e9f5@sha256:638514fb01341056e5180be4cd548ba405b517ed5d8052c1e9c073674b4be65e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.843.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.842

<!-- source-commit: ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d version: 0.0.0-develop.842 -->
Published 2026-11-11. Archive SHA-256 `95b99f78b525160d0a0435fd701400d47a853a31b08e86fd28c6eb46f704293d`.

- Change: AWE callback registration follows the registry's HMAC Secret (#266)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ae21b3b8a4e2](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d)
- Changes since 0.0.0-develop.841: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/2681f31e6c2e77ed66e3143b622cc4c463ae6250...ae21b3b8a4e240d8cae65b1f4e5542a1b2fcc40d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:ae21b3b8a4e2@sha256:0066dc0ca2f10220802b6744596a4fc4b715b00196bc38cbd00bfaf8b87ed662` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:ae21b3b8a4e2@sha256:004c945bb9257e0ad26bc4cced94beeddaf6a9ca0c6807b46507de174e10bab4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:ae21b3b8a4e2@sha256:69bad1168153b351985b645396decbf667bb52d09e4baefed2d80823f9c98d4c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:ae21b3b8a4e2@sha256:1eae5fe8570c0bfc3faeca710c8385c22a7d6d09e227ba7208f5e5e211c484d4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:ae21b3b8a4e2@sha256:1eae5fe8570c0bfc3faeca710c8385c22a7d6d09e227ba7208f5e5e211c484d4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:ae21b3b8a4e2@sha256:7f23374fa84fb82e77c26c8b762d470cd2469f17f19a3f5e503596d99e3dfa42` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:ae21b3b8a4e2@sha256:037fd8eb7269ffe1f3f1f4fc847526317794e67f10b401c5b23b45638108dea3` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.842.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.841

<!-- source-commit: 2681f31e6c2e77ed66e3143b622cc4c463ae6250 version: 0.0.0-develop.841 -->
Published 2026-11-11. Archive SHA-256 `5221df42ed94e9af0d519c4f3c2f8b676e285ef5a75146b78a711c9b9b912fcb`.

- Change: Sample loader: a failed load never fails the registry upgrade (#264)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@2681f31e6c2e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/2681f31e6c2e77ed66e3143b622cc4c463ae6250)
- Changes since 0.0.0-develop.840: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/ac551813beb073b996f54cd51dcc18a9649ab567...2681f31e6c2e77ed66e3143b622cc4c463ae6250

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:2681f31e6c2e@sha256:170da3c35fc59d0bee124753921dd7af4ee885ce5b1252010e3360da6a1de3b9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:2681f31e6c2e@sha256:a0fb2010db56b80a35761b5c7d214f994d426e9e2db301a62a0cbbb378617183` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:2681f31e6c2e@sha256:9c053c75a4714b8480190d33b9d591a777c29a81b222cf6c8521359707c5ff7b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:2681f31e6c2e@sha256:6ff7a487a6911e94d9a88731eaf14a70fd7ebc3494ace9149b7bac7a9cd55910` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:2681f31e6c2e@sha256:6ff7a487a6911e94d9a88731eaf14a70fd7ebc3494ace9149b7bac7a9cd55910` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:2681f31e6c2e@sha256:2eff8c823d22663092f4f339112a97980ac5ee9dc658b53b895fe745c55d3dc8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:2681f31e6c2e@sha256:539c91bc3409064944c05e73413d60a0e7ceace59f8dbf25c47fd9f8c4ba4090` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.841.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.840

<!-- source-commit: ac551813beb073b996f54cd51dcc18a9649ab567 version: 0.0.0-develop.840 -->
Published 2026-11-11. Archive SHA-256 `56777904fbff4fd7b104726c2ec60dffffa11dcb449dae192905960267869903`.

- Change: Run the sample loader as the chart's own hook Job with its settings (#262)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@ac551813beb0](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/ac551813beb073b996f54cd51dcc18a9649ab567)
- Changes since 0.0.0-develop.839: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/72f2fa0903fe8c77601146d13509ac695ae6525f...ac551813beb073b996f54cd51dcc18a9649ab567

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:ac551813beb0@sha256:f108f7ac876be3f09fc1a9d9e05993e78c3aa581ff7f932c077c8d0e93dc2726` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:ac551813beb0@sha256:a0e047abc9b133e0c229789881de7e01b14a65215df1a7247c5d68881885c4a5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:ac551813beb0@sha256:3332a1e55243b719613963ea6a38d8dc12215d1cec7562a058aab6e4a9b5f082` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:ac551813beb0@sha256:4cd28e752d686f90160fac6925ad4f2b3dc2a68be7213826818fe7c94ebb5342` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:ac551813beb0@sha256:4cd28e752d686f90160fac6925ad4f2b3dc2a68be7213826818fe7c94ebb5342` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:ac551813beb0@sha256:20ef8a7811bca1d964b1f8bd51b0750a33f0fd3f0417c72b243dc9f630a0be78` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:ac551813beb0@sha256:9cb06ee7865fbd550f1ab44dba20a9d7127e084579ca7a92ad88bb157b49ac6c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.840.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.839

<!-- source-commit: 72f2fa0903fe8c77601146d13509ac695ae6525f version: 0.0.0-develop.839 -->
Published 2026-11-10. Archive SHA-256 `0640aa144f9f5192fd1b1ceb9c2361f371f75b5610067443511e237bd69b015e`.

- Change: CI: on-demand agents: retry on agent loss, real Postgres readiness (#258)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@72f2fa0903fe](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/72f2fa0903fe8c77601146d13509ac695ae6525f)
- Changes since 0.0.0-develop.838: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c2efce305864d1407da74e1af5cc082e552be564...72f2fa0903fe8c77601146d13509ac695ae6525f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:72f2fa0903fe@sha256:bbfea215f2dcb82bcda88a947bdf143b2b1621c1fd3e0f14249012b15e9a35f6` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:72f2fa0903fe@sha256:56d8927bbe723bfc949e8e2070712df5c267fe7325da98f899c750c4d9dae22d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:72f2fa0903fe@sha256:4933d57d99cb307f0e3d0b87f8d68029a2080765d8afe635e636f5daa0bc59d4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:72f2fa0903fe@sha256:0d93d0efb9042469ef60b30c57222a6e1badaf48f65b90ecdb70d52808f29092` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:72f2fa0903fe@sha256:0d93d0efb9042469ef60b30c57222a6e1badaf48f65b90ecdb70d52808f29092` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:72f2fa0903fe@sha256:493f92bfe9a20e9d92e02b928bc5528ed529371beda010b9c34f7964cdbcfec2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:72f2fa0903fe@sha256:1513cff530766ea658527912a337f798078c21932738175093b5cf4c34b40a89` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.839.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.838

<!-- source-commit: c2efce305864d1407da74e1af5cc082e552be564 version: 0.0.0-develop.838 -->
Published 2026-11-10. Archive SHA-256 `2b1169746becb70b46720c0567ccc6fa148d17e4e35c019401ca2fa079537c66`.

- Change: Declare the Farmer connector definitions in git and apply them after every services deploy (#259)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c2efce305864](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c2efce305864d1407da74e1af5cc082e552be564)
- Changes since 0.0.0-develop.837: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/4c5d8c3ff558a560afaed8ba03d9ad5208c7e25d...c2efce305864d1407da74e1af5cc082e552be564

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:c2efce305864@sha256:f7c9f7c3bb447ba04738a1728f75e029cc1359dea02b7796f6081233389ce886` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:c2efce305864@sha256:a13f9ecd292b68881712b1440bedbae5c5287f4b6826c4a78b9197c1e57c7e75` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:c2efce305864@sha256:7fbcfae2612d0e4366dd317f45497928fd06a8f8757512ca44c7c7089de2ca63` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:c2efce305864@sha256:935e588c8cd021effe076b8fef9ee5925b95c390f3a1e3f58659f775911eadcb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:c2efce305864@sha256:935e588c8cd021effe076b8fef9ee5925b95c390f3a1e3f58659f775911eadcb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:c2efce305864@sha256:b8f739761b85ea7e9db289fbfcc42760901c62dfdf2b8362c94d2087ad460c1f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:c2efce305864@sha256:b1eed642cb87cc9c9a3be9810a0ca8b4fe0f328fe9dc8728efc4da0fd0440c4e` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.838.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.837

<!-- source-commit: 4c5d8c3ff558a560afaed8ba03d9ad5208c7e25d version: 0.0.0-develop.837 -->
Published 2026-11-10. Archive SHA-256 `ba118b12fcc0a1a1b86cca38d23f9e559103649a6119be6efedfc8826bb35843`.

- Change: Give the sample loader its Master Data settings and skip cleanly without them (#257)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@4c5d8c3ff558](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/4c5d8c3ff558a560afaed8ba03d9ad5208c7e25d)
- Changes since 0.0.0-develop.836: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/2e61eec84e35f92b9a3f246c87b4ed875c87f211...4c5d8c3ff558a560afaed8ba03d9ad5208c7e25d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:4c5d8c3ff558@sha256:fafcc767a79439865527678d822acc9b9857ed9c50f5bea69f5781f223f983bf` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:4c5d8c3ff558@sha256:66008b26fa7eac4f5ec453132b1f503ef31c9ab412d3c3741e6c5a3954bfaeaa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:4c5d8c3ff558@sha256:e6d27561279c8b301b00b65da6f14e1ee2d8c7b1970ebebddaa9cf5607bc4f74` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:4c5d8c3ff558@sha256:40946f2e88876b69b518b9c647e18f7a6538f9b2bfcc83c7258e19b129f5bc6a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:4c5d8c3ff558@sha256:40946f2e88876b69b518b9c647e18f7a6538f9b2bfcc83c7258e19b129f5bc6a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:4c5d8c3ff558@sha256:30644e675b8e597b5acfb909200979883e193f4ebe5f76de773b60cc8ff9c175` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:4c5d8c3ff558@sha256:84eb8871f2f05b04b875bca269e1985420b0c0296954cabb77ad0437da8dcecb` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.837.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.836

<!-- source-commit: 2e61eec84e35f92b9a3f246c87b4ed875c87f211 version: 0.0.0-develop.836 -->
Published 2026-11-10. Archive SHA-256 `6f6837f76b610c9765566ea549f91fc4a1b3e747f28956770b09bdfb5e89fa07`.

- Change: Run deploy stages on the oan-ci-deploy label (#255)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@2e61eec84e35](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/2e61eec84e35f92b9a3f246c87b4ed875c87f211)
- Changes since 0.0.0-develop.835: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4...2e61eec84e35f92b9a3f246c87b4ed875c87f211

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:2e61eec84e35@sha256:d28976b2cdda654debad4b26a02b6097eee4ee61f339b7c43a1ddfcc4ab4699a` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:2e61eec84e35@sha256:66d161ce02aed4aee4cda5b8ea0d1be8071805a4ca27f26e79d83141102ae8c9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:2e61eec84e35@sha256:ba93de71caad96d821a601f7be59daac4405deaeafad6bb5d14f9da91dc7c765` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:2e61eec84e35@sha256:f19b3d6e3c897711a05ea2175c0f93adb4a7509081bb664845dbe6a1b71f666f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:2e61eec84e35@sha256:f19b3d6e3c897711a05ea2175c0f93adb4a7509081bb664845dbe6a1b71f666f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:2e61eec84e35@sha256:85f98e18ecb205ddb09513b11f5147ccf4c98d5d72acbf3db55830e20c8b128b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:2e61eec84e35@sha256:56777330c10dfd428f670c607d2886e9d9a295c6ae6c8da55326d50989520ed4` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.836.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.835

<!-- source-commit: b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4 version: 0.0.0-develop.835 -->
Published 2026-11-10. Archive SHA-256 `6acca71971d9aaa093822c5d22be92719b0dfbb3c34a0f5a5d41f659a7a593b0`.

- Change: Add a load sample data option to the staging build (#253)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b46a215b6731](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4)
- Changes since 0.0.0-develop.834: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/303596597adba08315502216488bea9b136cc376...b46a215b6731d0b8c24d1d2a0c4be522a5b7f2a4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:b46a215b6731@sha256:85920aeed4529b9fcf630c67f6c3875f54a9ffdf29694edf8ec13869413a8e5e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:b46a215b6731@sha256:45b5b667331132a6e70c1c2bcb0928bf7039ba3b3e800572f7f7365b62e36ad8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:b46a215b6731@sha256:f699d8c7cc9014f9ff3817a77dff5fd8c0ab77489acdd8583dcddd98b3e45a0c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:b46a215b6731@sha256:2404f834d2bb51d4ca175a289b274c89a8fcddac481d52c3fcff400402967a0e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:b46a215b6731@sha256:2404f834d2bb51d4ca175a289b274c89a8fcddac481d52c3fcff400402967a0e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:b46a215b6731@sha256:a3337950770856e1c7bfa8edf8155652b3192dcd24539cf6ccd2989918ebdc9c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:b46a215b6731@sha256:40a4f98b1a8a097f68a559ae8d2647d080d0793b67f64878db3f79e1fcd945f9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.835.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.834

<!-- source-commit: 303596597adba08315502216488bea9b136cc376 version: 0.0.0-develop.834 -->
Published 2026-11-10. Archive SHA-256 `8ff2dcd701f2efd8f485796555dfd1c2bb3f0181ee43ee20de09be34af97dbcf`.

- Change: Docs: use the .development New Dev hostnames (#251)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@303596597adb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/303596597adba08315502216488bea9b136cc376)
- Changes since 0.0.0-develop.833: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/0101d51c6ef6f2482b6a91697b39e9aaac390a38...303596597adba08315502216488bea9b136cc376

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:303596597adb@sha256:9150e30f52e4a7cc1c2111d93bb6bf82baec365303adc3246ea2b6920265e1ef` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:303596597adb@sha256:81dfb799dbe72c62d9d697b47ba5ad221467a5b650fefb6748071d35d3fac75e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:303596597adb@sha256:6e6fbca65d7484037fd3cd503d7de1470726e9da068b1e45501f925579c42bee` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:303596597adb@sha256:2aa5652e77c577cd89639c1ff588c0592aa25d1bb074c093d91a1271c4880824` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:303596597adb@sha256:2aa5652e77c577cd89639c1ff588c0592aa25d1bb074c093d91a1271c4880824` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:303596597adb@sha256:b042452d6e5062a011330469edf20289e4e58d5442303dc8f430334e18bca132` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:303596597adb@sha256:2967c5ec1d657b92f5e49e31ffaf3e19182135931554980d668a2ca13c506234` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.834.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.833

<!-- source-commit: 0101d51c6ef6f2482b6a91697b39e9aaac390a38 version: 0.0.0-develop.833 -->
Published 2026-11-09. Archive SHA-256 `c4bcdb7abcb2b6c31b0342837e8f957056c60ee434dfccdcf38e8d5c66fe2d8a`.

- Change: Use the New Dev wildcard host names (#250)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@0101d51c6ef6](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/0101d51c6ef6f2482b6a91697b39e9aaac390a38)
- Changes since 0.0.0-develop.828: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b7b0f527f04ccdaf21dc3d74390227d5288da3ed...0101d51c6ef6f2482b6a91697b39e9aaac390a38

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:0101d51c6ef6@sha256:df9b54da2b99c234cee75f84f259cd15f70204f94889176b4aebda348e4076e7` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:0101d51c6ef6@sha256:d1370d153b76df5e5c5ed24ba0a1bd15f8627abaf45608c16ba30e0c961dade4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:0101d51c6ef6@sha256:4a9e6012774dd38b81db96d80fbf8687b77424ef5aef24a0303afb95f1903267` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:0101d51c6ef6@sha256:fbfb9ff73a522a9596a58c0655999d1e1df9a5f03d1cba67a8eeff030ebf1a76` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:0101d51c6ef6@sha256:fbfb9ff73a522a9596a58c0655999d1e1df9a5f03d1cba67a8eeff030ebf1a76` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:0101d51c6ef6@sha256:8b0adab14e232a3560416326b25bb8aa1aa108da9705e489030dd4441d1ce4fe` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:0101d51c6ef6@sha256:160fda6641d7aa5ad97bd3fbf84b02d03813c15a2ad4891e428fcaa4e1853cfb` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.833.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.828

<!-- source-commit: b7b0f527f04ccdaf21dc3d74390227d5288da3ed version: 0.0.0-develop.828 -->
Published 2026-11-09. Archive SHA-256 `d93cf51dbd00263815075c9772dbed26a2950bac344fd0bac2430b3889656e77`.

- Change: Roll an active connector's images automatically with a smoke check and rollback (#245)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b7b0f527f04c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b7b0f527f04ccdaf21dc3d74390227d5288da3ed)
- Changes since 0.0.0-develop.827: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/d4d3042bb15188a7d71f999627883bb4253bbf71...b7b0f527f04ccdaf21dc3d74390227d5288da3ed

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:b7b0f527f04c@sha256:0ea13856e12daa8e9c9c4a50cdb2e3a0523926bf33001274b8120660e79be2a1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:b7b0f527f04c@sha256:0219a05803b0a5294cf2206617ea3c54336e9e018693e854795adaf912366256` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:b7b0f527f04c@sha256:14c93ded3c690bec404387760d9aac67d5457507e666a6ca4004fa76bfedf8b9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:b7b0f527f04c@sha256:516cbf79b2091fefe424a07e47e5fc17d8e513303cfaf5d19e6b784a2391598a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:b7b0f527f04c@sha256:516cbf79b2091fefe424a07e47e5fc17d8e513303cfaf5d19e6b784a2391598a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:b7b0f527f04c@sha256:7d328518d0c09ee982349e0e2dd191614d5697d64a8467ee675d27ff4e0fc671` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:b7b0f527f04c@sha256:1e7f8e7873b44036902b1fb5758437844898cd8aad1c757e041b0a71673cc71b` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.828.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.827

<!-- source-commit: d4d3042bb15188a7d71f999627883bb4253bbf71 version: 0.0.0-develop.827 -->
Published 2026-11-08. Archive SHA-256 `dc56bb25df910d4cfbdd4fed8088e62c1374ce99642c54c50a8c62e10c6d953b`.

- Change: Carry the connector UI overlay into the services deploy stage (#244)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@d4d3042bb151](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/d4d3042bb15188a7d71f999627883bb4253bbf71)
- Changes since 0.0.0-develop.826: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/969866646703fc964ebb1af28422fe1b68212eeb...d4d3042bb15188a7d71f999627883bb4253bbf71

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:d4d3042bb151@sha256:83efc392ad316e4bbaad41c6b9a2a3844746c759d9c23676eda17837abe50f2c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:d4d3042bb151@sha256:4e73ba129ea446301f0a56dd39a336b8e34c55cc6db56170ab58c39ad3b93581` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:d4d3042bb151@sha256:f722458a00d5ab5303b8567ab19002d52ea8c91dbb35164c1333d8ea6f7e9245` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:d4d3042bb151@sha256:9da31685eefa107d9237656c9683d795293baea32ba577c597aeaeb707e5210a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:d4d3042bb151@sha256:9da31685eefa107d9237656c9683d795293baea32ba577c597aeaeb707e5210a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:d4d3042bb151@sha256:ee76d022545255f199773b972eef2c57dc56c52f0549f97a5921c62a98b0552c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:d4d3042bb151@sha256:baf7aaccc7e49c09fabc3a35638a7910e6e28dd38dcaad342fbe513f92c4ea0c` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.827.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.826

<!-- source-commit: 969866646703fc964ebb1af28422fe1b68212eeb version: 0.0.0-develop.826 -->
Published 2026-11-08. Archive SHA-256 `1722d07a3121c788a6a1381e9a51547dbfd0a1ffc4f8ea33fce3ee7bd51f2966`.

- Change: Run the connector schema rehearsal on the API image only (#243)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@969866646703](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/969866646703fc964ebb1af28422fe1b68212eeb)
- Changes since 0.0.0-develop.825: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/eeafa8593de134b3113eb746e9350b332b74ad1f...969866646703fc964ebb1af28422fe1b68212eeb

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:969866646703@sha256:f6da3eaebcdd9ef359f6c82542398116e0c7727a30df9135502d5472d1e7620c` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:969866646703@sha256:7a30e4c19d4de35933df79bccb5d158b38862cf80513a07e1ee39d23a38705e3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:969866646703@sha256:bfa40b57e6d3169f969e57d0cb19c541c9aca12a030844b9650e09d6e07f98d0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:969866646703@sha256:5b9db84db499e01634761eb2e89a7c915853e6fee674538ae9b0394b1afe06f1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:969866646703@sha256:5b9db84db499e01634761eb2e89a7c915853e6fee674538ae9b0394b1afe06f1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:969866646703@sha256:8ee09d0d233cfaf054717b38d0b4b941c30015b53e90b929a8b7083f043a32f6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:969866646703@sha256:ee641591fc4016f45f3749eb88e3c9c7384a7a2edad443fdde2fbc44a876b7db` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.826.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.825

<!-- source-commit: eeafa8593de134b3113eb746e9350b332b74ad1f version: 0.0.0-develop.825 -->
Published 2026-11-08. Archive SHA-256 `f38bbabe7eb605d5d7ce852bb3e6952af97feb9db3c61b77db0445beb50fccdd`.

- Change: Create a missing role image repository like the component's own, then push again (#242)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@eeafa8593de1](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/eeafa8593de134b3113eb746e9350b332b74ad1f)
- Changes since 0.0.0-develop.824: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a7a37ef1d37aa9e79ab1fcd5fbe697ee8f280f83...eeafa8593de134b3113eb746e9350b332b74ad1f

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:eeafa8593de1@sha256:5792d5dc75d0ebf54c6fde83438895d70dfb03264d5053ae209b76d93c136b78` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:eeafa8593de1@sha256:30214ae401b75a42c44b1d0c4efecffe3f36584a1cd736f00f4f36b26b341748` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:eeafa8593de1@sha256:b17daf89f0ff3d35f98ede3cf52d6988ad0e8cdbb0ba9df5b7f3eb61a4dfe446` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:eeafa8593de1@sha256:5dd83d58ce4659678851ff5d4437778a8103204009d8beec736785287ae5b93c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:eeafa8593de1@sha256:5dd83d58ce4659678851ff5d4437778a8103204009d8beec736785287ae5b93c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:eeafa8593de1@sha256:f3bafaf517ea0b4cd00bf7d5580f33ed2fc8f7fb621e4443bff006ae9aa67bf5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:eeafa8593de1@sha256:9e6f4edf437437a718c96b166a4b41b87222f13172e5a7f9d89ebc6c8a24c44d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.825.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.824

<!-- source-commit: a7a37ef1d37aa9e79ab1fcd5fbe697ee8f280f83 version: 0.0.0-develop.824 -->
Published 2026-11-08. Archive SHA-256 `9225f60a079740b2e84cefcdfaf90923570471129763e9a58649d909d26ba96f`.

- Change: Name the docker step that failed and catch a missing ECR repository on push (#241)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a7a37ef1d37a](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a7a37ef1d37aa9e79ab1fcd5fbe697ee8f280f83)
- Changes since 0.0.0-develop.823: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/60169129495d95f4922fb0a5ce23c660614d4df4...a7a37ef1d37aa9e79ab1fcd5fbe697ee8f280f83

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:a7a37ef1d37a@sha256:e731e0d24b89d8528b4a96032d5ad9bdaa0e5f8ae2cb2613407756c14b60360e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:a7a37ef1d37a@sha256:91392ddc67f4fa595d06770685bb63ab7b8dd7857d9813aec500f9fb65cd0d2c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:a7a37ef1d37a@sha256:ca56755b252130b1da95fab1c13aabfae19f82998a2d883dafbcf246e4d11a37` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:a7a37ef1d37a@sha256:629c674633e91c9631e42fbff7e4323ee216825bf824b6c77426e8282649b4aa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:a7a37ef1d37a@sha256:629c674633e91c9631e42fbff7e4323ee216825bf824b6c77426e8282649b4aa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:a7a37ef1d37a@sha256:d14e3a5cfd7ec5f55dacc758231e13b134c44de39715643d7f96c39796a74f3e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:a7a37ef1d37a@sha256:dd4ff0c9bdde4a61f47c6f283ee246b2959c649207118dd9bbcdeae0c4032c86` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.824.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.823

<!-- source-commit: 60169129495d95f4922fb0a5ce23c660614d4df4 version: 0.0.0-develop.823 -->
Published 2026-11-08. Archive SHA-256 `e58190984d647344513eda80021bc628ccf24d6122a59121830a80fbd90a081d`.

- Change: Keep publishing the earlier farmer change topic until the receivers move (#240)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@60169129495d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/60169129495d95f4922fb0a5ce23c660614d4df4)
- Changes since 0.0.0-develop.822: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/14982326968d46e5733d29cc32516b9e98f0316d...60169129495d95f4922fb0a5ce23c660614d4df4

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:60169129495d@sha256:98e720805feceae36e6e34c62541054fe691c8daec643ed6ce71c4f15512c5d1` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:60169129495d@sha256:2f367b60728ece7fa338c46f7a8b10311a1266f7b4bab9aa415add45dd46ac5a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:60169129495d@sha256:e7abbbec608f254e1bfecc457ebf208bb79703de59a5b3b0512002fa5d9b0c44` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:60169129495d@sha256:82d5a0f65ef446f667b68d49698ea4db25793603d67b1c24c4af843c5776fdec` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:60169129495d@sha256:82d5a0f65ef446f667b68d49698ea4db25793603d67b1c24c4af843c5776fdec` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:60169129495d@sha256:5d95113f206977db219ace596bc2e9bc71bf76afc046c66aa07d66fa52b66f4b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:60169129495d@sha256:9986f046d932bf399df3880c320a1ea2485d67bc5981a592d2a228d0f9e8089d` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.823.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.822

<!-- source-commit: 14982326968d46e5733d29cc32516b9e98f0316d version: 0.0.0-develop.822 -->
Published 2026-11-08. Archive SHA-256 `2bad41c735da0f1c89e58dbb003ee45eaf00abfbbd8927efa494e850232a1884`.

- Change: Publish the farmer change notice as farmer-registry.farmer-profile.changed.v1 (#236)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@14982326968d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/14982326968d46e5733d29cc32516b9e98f0316d)
- Changes since 0.0.0-develop.819: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/c15d5c18f2ccfdfbce08da447cc0c594fe9d6af6...14982326968d46e5733d29cc32516b9e98f0316d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:14982326968d@sha256:21d2c256935dd6491c569806ca66ecc577d2f167bd747abb1926ed86b3e116c9` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:14982326968d@sha256:ba1efc2bc38694246032d2dd1e921e595beab4a29d6e7d358857135965b286bf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:14982326968d@sha256:b1fa5747a32a40c6634bf506f36aff4b56be2fa0da62014bfeee2aac12f9256a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:14982326968d@sha256:806ac4f1e5e87ce6a2a59f1197bf89fdd544e75ae213192df70120c6f58f2ea5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:14982326968d@sha256:806ac4f1e5e87ce6a2a59f1197bf89fdd544e75ae213192df70120c6f58f2ea5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:14982326968d@sha256:2f42d9383c34fc7a5b6853db2994e3af8ce6ff1cb7be0aaba28c732318d21626` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:14982326968d@sha256:0e7ecdc737370e5a67c27afcce3c4bb562b2713a3b3abf26ed37f8574ca15b2a` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.822.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.819

<!-- source-commit: c15d5c18f2ccfdfbce08da447cc0c594fe9d6af6 version: 0.0.0-develop.819 -->
Published 2026-11-08. Archive SHA-256 `aab302f3fe3f0360722860ac12c937e5a96a6f56a04bcbb6cd9408d2a5fdd16c`.

- Change: Add required chart check and failure mail on staging builds (#237)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c15d5c18f2cc](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c15d5c18f2ccfdfbce08da447cc0c594fe9d6af6)
- Changes since 0.0.0-develop.818: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/7daff6e3d2a5bb9150661e71345d6465f8114f09...c15d5c18f2ccfdfbce08da447cc0c594fe9d6af6

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:c15d5c18f2cc@sha256:4c226252d0c9f31b7141c50ef56f6d3a43a1666c27aff7447d1634f15e86f913` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:c15d5c18f2cc@sha256:40e222624ce736cb07b7a78da3e353e82d56f2579560d6d2404852e53fd7fe9b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:c15d5c18f2cc@sha256:38cb79ee461a8e70fa4cf3ea61e383ca578c6b4d0c1d72e9ee28e7a6845fa316` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:c15d5c18f2cc@sha256:94a84d1648d3be607ff644885b0be4695f2701853af3f561a72352f38b3f9bc3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:c15d5c18f2cc@sha256:94a84d1648d3be607ff644885b0be4695f2701853af3f561a72352f38b3f9bc3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:c15d5c18f2cc@sha256:92a7577a07fcc194b76267b852643adea87bbac8bc5d4e78dd4ac1d0e677b365` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:c15d5c18f2cc@sha256:0c9a52f97238f26672c7d58ffd50a0a7aa383286fcef809a1f90ec96029c6327` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.819.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.818

<!-- source-commit: 7daff6e3d2a5bb9150661e71345d6465f8114f09 version: 0.0.0-develop.818 -->
Published 2026-11-08. Archive SHA-256 `b262161388167f9414b44148232948b99143828613127d2ac7e966538bc3ab66`.

- Change: Deploy on merge without Build with Parameters (#235)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@7daff6e3d2a5](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/7daff6e3d2a5bb9150661e71345d6465f8114f09)
- Changes since 0.0.0-develop.803: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/90b2649a7b10d8ba6db48164fdb478f49fcc878b...7daff6e3d2a5bb9150661e71345d6465f8114f09

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:7daff6e3d2a5@sha256:77f45d46f17049eceb7b1495e05f47efe7cb91750902766aedd813edc4085e5e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:7daff6e3d2a5@sha256:f32eb02dcf70d6bbd0078ebf51272dbeb89417ab113b94afe0cc849d53806b56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:7daff6e3d2a5@sha256:74d92e85aa0971f394e491bb4a577226830ebe687a4ba6de9f461fbde6657a83` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:7daff6e3d2a5@sha256:501ba0bc06e90f785006b518dcdbb42283c7f372fa3aef730ea2fb4cadbf7ee7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:7daff6e3d2a5@sha256:501ba0bc06e90f785006b518dcdbb42283c7f372fa3aef730ea2fb4cadbf7ee7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:7daff6e3d2a5@sha256:7ea50d29b05ddc68c2be868dd74d8033160239b9e81a9fc757b34e62f44751a1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:7daff6e3d2a5@sha256:5224daf5d41a1c87933448b9f2459ba0e22e089277eee9dca53d532ed96220b9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.818.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.803

<!-- source-commit: 90b2649a7b10d8ba6db48164fdb478f49fcc878b version: 0.0.0-develop.803 -->
Published 2026-11-05. Archive SHA-256 `5a912d7a7b6c692a3fb9fcf1e9ac3c1933296d091b1e6430e908f3ef39397842`.

- Change: Merge pull request #228 from asmitonweb/promote-staging-automatically
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@90b2649a7b10](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/90b2649a7b10d8ba6db48164fdb478f49fcc878b)
- Changes since 0.0.0-develop.801: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/3337c093d42e4f9f7d1e87cb2b558adcce91ab74...90b2649a7b10d8ba6db48164fdb478f49fcc878b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:90b2649a7b10@sha256:6092fc7a640a0074dac414584082eb608077a8aaeb7f2c30f3e8521a4dc83f14` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:90b2649a7b10@sha256:cb47eea3ae977e5fd7b18ec5bb67c6ed96cfd275d4b6def7b709fce47d256351` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:90b2649a7b10@sha256:c9aaecb15edc64432823824b7125593c3da020bb99afa7bc1719af98263e1b67` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:90b2649a7b10@sha256:77c260d130c5bfc2e5cb36d41b29242f0b2dabc03aff7fe9dfff41287a4a9be0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:90b2649a7b10@sha256:77c260d130c5bfc2e5cb36d41b29242f0b2dabc03aff7fe9dfff41287a4a9be0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:90b2649a7b10@sha256:8529be9464b04716af761d40d5b0f70c1d6e1e1e142843ed11f68611f4e47de9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:90b2649a7b10@sha256:4f5b5f2f3405ff6aaf4cf9761d106a06f683a39284f9e9624bf83c1dbeb09f5f` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.803.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.801

<!-- source-commit: 3337c093d42e4f9f7d1e87cb2b558adcce91ab74 version: 0.0.0-develop.801 -->
Published 2026-11-05. Archive SHA-256 `6e9e40d9ea48ce5cd21c573e97ea2a86bd2c4efec01914f715d86ac227a95cfe`.

- Change: Deploy the chart each develop build packages, and publish that same archive
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@3337c093d42e](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/3337c093d42e4f9f7d1e87cb2b558adcce91ab74)
- Changes since 0.0.0-develop.800: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/a9128872b86d01b86f2174357dceb0230df35090...3337c093d42e4f9f7d1e87cb2b558adcce91ab74

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:3337c093d42e@sha256:02f1918129ff6fd2e4bee08ae215166d2aedf54853e74c868e6c1cff2257f603` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:3337c093d42e@sha256:36e421a7269399f35fc1e9269851b1440e1704bb72cd25cf33e509da821df255` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:3337c093d42e@sha256:bc729ecf854fd000f4cf6c8a97320cebae78b8eb8ced257757175b72b10f38df` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:3337c093d42e@sha256:b24f187eb83b52a176a01bc24576ac05e27b3ed27f7bec73a528058979c9bc89` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:3337c093d42e@sha256:b24f187eb83b52a176a01bc24576ac05e27b3ed27f7bec73a528058979c9bc89` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:3337c093d42e@sha256:14a83b1e4898c681f4f2e97882f173881c35b91e3247377ba5ca0dec35fcd5e0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:3337c093d42e@sha256:89072bd9a741375aaf51645dcfb4471bf70e927a95aa6d3cb87894abe0f868e9` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.801.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

## 0.0.0-develop.800

<!-- source-commit: a9128872b86d01b86f2174357dceb0230df35090 version: 0.0.0-develop.800 -->
Published 2026-11-05. Archive SHA-256 `d4e2b0634a58e0e3ca15422fb548a8acdd8b5ff9d1d361738a297ffb49c559ab`.

- Change: Publish the Farmer chart from this repository after each deploy (#226)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@a9128872b86d](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/a9128872b86d01b86f2174357dceb0230df35090)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-ui:a9128872b86d@sha256:e4032a6d92d6dc703044d68f727c446af97381e92fc6fe9d2262ae766a1c8c09` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/staff-api:a9128872b86d@sha256:d425e7f3a8df88dc17be59e52c8cc43474d1522d7f51036bd8106096aab1783c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/partner-api:a9128872b86d@sha256:242c6af17c68dc03e5f8a728ff66e00cdcb58c4496a6a3eb8469db7423b34d51` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:a9128872b86d@sha256:594552e833467acabbedd13803b4c7615f1e2cf818b4514897fbf771ce0fe9c5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/celery:a9128872b86d@sha256:594552e833467acabbedd13803b4c7615f1e2cf818b4514897fbf771ce0fe9c5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/db-seed:a9128872b86d@sha256:d36ac3d26494e7229911cabb30acf33e1aeb4ab4c5e898373c8f141374a7a57d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/sanity-tests:a9128872b86d@sha256:88a635cdf3a8776a6853ff9ea8411a20eadbf9d6e5427546755db4bfbbf64384` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/farmer-registry/dashboard-api:85fd0a3c2518@sha256:66934adc8a6f5effb3334c8bd80d5afa7eed76486ad8b0ceaf1638a24bc6e6c2` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-farmer-registry-0.0.0-develop.800.tgz -n farmer --reset-values -f environments/dev/values/farmer.yaml --wait --timeout 15m
```

