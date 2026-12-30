# openg2p-cropsown-registry: agristack history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.26-agristack.6

<!-- source-commit: ee9296d2b795e5eea3ee63f664191de289f74bc2 version: 1.0.26-agristack.6 -->
Published 2026-12-30. Archive SHA-256 `0884ce8eefb607d2cb2fd7b4afd8665be22e055e9dd21208e24492785c1630d5`.

- Change: Answer partners with every crop stage on record (#617)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ee9296d2b795](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ee9296d2b795e5eea3ee63f664191de289f74bc2)
- Changes since 1.0.26-agristack.5: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b8e656493ada78caa61194452f972363a9b8eac5...ee9296d2b795e5eea3ee63f664191de289f74bc2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.6@sha256:ca0b7842e414d465fd933c0e241c95d729d2ec4a446f38d6187354f50eb33963` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.6@sha256:3f49132f24acfbcb373430c4194f2a002540a6a53785ef8e4e348e9ea171345f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.6@sha256:a391140be43ac5f4c91341eeace736762c9565b5a27181782ae5099feb2f175e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.6@sha256:a391140be43ac5f4c91341eeace736762c9565b5a27181782ae5099feb2f175e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.6@sha256:7482f42b933da12b2f6d5cf5bed61c276981a72d37811272aab3da4a92987436` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.6@sha256:211158a00f9ecf0bdd6c86401a6325ec50a02524aae7c3e981851bbf20684808` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.6@sha256:9f632ea0e12dafdffe4a8d2a1a3940f63e6fd8254a96baab6b2112f7bfce0034` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.6.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.26-agristack.5

<!-- source-commit: b8e656493ada78caa61194452f972363a9b8eac5 version: 1.0.26-agristack.5 -->
Published 2026-12-30. Archive SHA-256 `cf5dc6ca8d203bb2ddc349fc6a4967c4950cc660248c30b58cf3ec05cb619738`.

- Change: Enter sample farmers who are not in the Farmer register yet by FAN (#605)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b8e656493ada](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b8e656493ada78caa61194452f972363a9b8eac5)
- Changes since 1.0.26-agristack.4: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/870c96c07960482c48bc9f497eef13c15f971678...b8e656493ada78caa61194452f972363a9b8eac5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.5@sha256:5be2da95e07d68da6a7142010428742e73fc03a4dbdb6e4743e8a1a36bcb24f7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.5@sha256:73b5d6ed120ddf9e49647d7de352f53a5c74345dd5a39a21dfb576bdfaaf4baa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.5@sha256:3809b10fb6a92791673ea05017f4a5f01d2ef2dbb6bc912f6bb1f2f4c39f85ad` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.5@sha256:3809b10fb6a92791673ea05017f4a5f01d2ef2dbb6bc912f6bb1f2f4c39f85ad` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.5@sha256:179f36fa724ecfbf8addbc82f703466a99d332a89b01fb41f1cdd4ee3cc36bb6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.5@sha256:59b716f4bcb280fb3311ca35c0edb6e4612d0d1d4a9924284ff45fe9cf770684` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.5@sha256:dc3657742b7629d1511697759d3dce7f04da3e43d269ebf6ba95c5c442c733b1` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.5.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.26-agristack.4

<!-- source-commit: 870c96c07960482c48bc9f497eef13c15f971678 version: 1.0.26-agristack.4 -->
Published 2026-12-29. Archive SHA-256 `952eed877018a5b96c6dfc86747ead1373408097dacc1e87fbae442c1fcca224`.

- Change: Pin openg2p-data to the corrected sample crop records (#601)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@870c96c07960](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/870c96c07960482c48bc9f497eef13c15f971678)
- Changes since 1.0.26-agristack.3: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/04e6fae4e20bf19a812a576c29c5d499849bf1c8...870c96c07960482c48bc9f497eef13c15f971678

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.4@sha256:a137936f83fd1962bb426a5e13c63c3b7e9667a3e0fe3d45a0a9a60f91f9ba4d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.4@sha256:811e2902af1deec007a2050ea5bc7e1c72adffe364a3cda8db44ae873ce75f17` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.4@sha256:22133d530d19e1d82e668281ae0d3862c9ad952dea38883804529ee60d81ed46` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.4@sha256:22133d530d19e1d82e668281ae0d3862c9ad952dea38883804529ee60d81ed46` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.4@sha256:6b0a433c0cd54dbffdd1d5aa291cf934575533922c353d7497e2dff567474d58` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.4@sha256:19fae43fe22b28ac811a9ffc3c0195eae9457f730b235f57502cfc0e69985dae` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.4@sha256:0d02cf0e9da843005cda78bcc6330c44e2a527d7df4f363851d79da80cce835e` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.4.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.26-agristack.3

<!-- source-commit: 04e6fae4e20bf19a812a576c29c5d499849bf1c8 version: 1.0.26-agristack.3 -->
Published 2026-12-29. Archive SHA-256 `153902b9e65ecfa3b5b511b1d3006fe69e67f4c3e49a6410614f752880e0f078`.

- Change: Run the language test in the checks (#596)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@04e6fae4e20b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/04e6fae4e20bf19a812a576c29c5d499849bf1c8)
- Changes since 1.0.26-agristack.2: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/abad072593ba9016f25b2355b872c108d806f5c8...04e6fae4e20bf19a812a576c29c5d499849bf1c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.3@sha256:3ba3691a585b8e2d87691f0f4c42864779a68b9ce298b39c37826333055c7e34` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.3@sha256:feeeb819365806b7ea91174fa708a7a20658f5540dc2d2ddee521c390a3e1aa9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.3@sha256:6d8dccaa9498a85348de02d747d3132c8af566d893870b4d1ad2757620f4bd2b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.3@sha256:6d8dccaa9498a85348de02d747d3132c8af566d893870b4d1ad2757620f4bd2b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.3@sha256:5fe3c3a5d15a32c1c3545bde6e303dee4724d7e73f6b75c8f16fef180c176d3a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.3@sha256:c47da4247f176e601379e6cd681b3e23bb6cc321fd929b9eb3776c40bc38fd82` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.3@sha256:c0a483bdfcfd0829b991002c1ed37a2e9610a932ff085e318bc2e906858e4408` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.3.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.26-agristack.2

<!-- source-commit: abad072593ba9016f25b2355b872c108d806f5c8 version: 1.0.26-agristack.2 -->
Published 2026-12-29. Archive SHA-256 `e71589bbaedd714d978e40df9f1b5e0d57358da476971f2657e8d328fe145425`.

- Change: Add the missing common words to the language file (#595)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@abad072593ba](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/abad072593ba9016f25b2355b872c108d806f5c8)
- Changes since 1.0.26-agristack.1: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f17394e76fc918ab0a7512e9a50f0cccd4bc9863...abad072593ba9016f25b2355b872c108d806f5c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.2@sha256:806bf4692638427fd097066764b815288c155bfb8b60bdbf284767e9286cc1ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.2@sha256:4f2c9c9c62e9071ae76d1b9dd5617c1b6ff1ada6444cdadb9ab17adb9f6337cf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.2@sha256:9efbc7c2b46577a919f949bb9aa7f7ae9454bc04a3b1251647e23414873db405` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.2@sha256:9efbc7c2b46577a919f949bb9aa7f7ae9454bc04a3b1251647e23414873db405` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.2@sha256:294450650f9ac028c9de79491061e4f35d103598225024da7310abc8af5ee94e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.2@sha256:6ed8b2d14f4badf1d32682c9b464a4fbbf4b869a7b745b4d3b512bd1d309529d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.2@sha256:be1c895efdcbfead52802b82e148f8c717cbcef683b5ca7420d93d1f9983cfda` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.2.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.26-agristack.1

<!-- source-commit: f17394e76fc918ab0a7512e9a50f0cccd4bc9863 version: 1.0.26-agristack.1 -->
Published 2026-12-29. Archive SHA-256 `bef7493fb1088eb737400c46ac1d716bbb75a3a22257a23e4140f00c8d6af061`.

- Change: Keep the independent land fields when only Clustered is removed (#592)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f17394e76fc9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f17394e76fc918ab0a7512e9a50f0cccd4bc9863)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.3.2:1.0.26-agristack.1@sha256:d1272679e920290dcc1be573f6bcbcb1b266765bae4ff8039d04e452aaf58c1f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.3.2:1.0.26-agristack.1@sha256:acb4b4dd4bbc2598f21abf8e075badae58f1a986a9b4aad9c7382f224f6663f1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.1@sha256:88c435ac085fd7f3ff6de81238ccd166850368278a503cb28faa0fb0acb1572c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.3.2:1.0.26-agristack.1@sha256:88c435ac085fd7f3ff6de81238ccd166850368278a503cb28faa0fb0acb1572c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.3.2:1.0.26-agristack.1@sha256:f7143e0c9bb9c940fd640b9564cce2b20d41160a49e9698a0798b9ad6de42851` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.3.2:1.0.26-agristack.1@sha256:4800a917da16981eabf2cf0b06d6728e679a5e2021678a789938fb8cbad4f94f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.3.2:1.0.26-agristack.1@sha256:8c4262cbc7e690fcfa64de39f580f39ff896b9a4cb4f6db8605d051dc714fd8c` |
| `dashboardApi.image` | `eoan/cropsown-registry/dashboard-api:0.0.0-develop` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-cropsown-registry-1.0.26-agristack.1.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

