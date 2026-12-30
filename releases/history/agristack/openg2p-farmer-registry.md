# openg2p-farmer-registry: agristack history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.16-agristack.7

<!-- source-commit: c73b57172c5c4aa30d671569533202fce68fb7d0 version: 1.0.16-agristack.7 -->
Published 2026-12-29. Archive SHA-256 `3fbb5993076316749cb330a7add61130eb7e8838f657b515add8960764380fbb`.

- Change: Ask Master Data only for the farmer's own location at Submit (#597)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@c73b57172c5c](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/c73b57172c5c4aa30d671569533202fce68fb7d0)
- Changes since 1.0.16-agristack.6: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b8b20df1e8fa78594c77e2a113045130a4fffc7d...c73b57172c5c4aa30d671569533202fce68fb7d0

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.7@sha256:d4f8b81bbedc76a85891c4b32f09dcd56289dbbd097e0c860aef61b3d937df5e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.7@sha256:0bb8e10a32a45d0984c8ffb4bc83a8fbfb664dbaca19eee751d2db2d56ef56b0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.7@sha256:143f9285f1f1da3aae6caf49c6652f76d5499f04c9ddec4c61e425067dd8eb34` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.7@sha256:940993a7fcafcb615307a2ed35dff72c0f13a548bcd0beee7cf9227a4a5c15a8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.7@sha256:940993a7fcafcb615307a2ed35dff72c0f13a548bcd0beee7cf9227a4a5c15a8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.7@sha256:6f103d1f33358a33be5ec3ccebd311f0cae29e0bcc07114ffed58f26e8796a43` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.7@sha256:5c6fc5501a071d827ff093cc155b50e13a004a974c4d0314c941fa48f187cea7` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.7.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.16-agristack.6

<!-- source-commit: b8b20df1e8fa78594c77e2a113045130a4fffc7d version: 1.0.16-agristack.6 -->
Published 2026-12-29. Archive SHA-256 `7c852e9e2882a30a71de138748fe36f2277e9d9acbed06bcc1932a3e47b2612e`.

- Change: Send only sections the farmer form has from the file import (#596)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b8b20df1e8fa](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b8b20df1e8fa78594c77e2a113045130a4fffc7d)
- Changes since 1.0.16-agristack.5: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/b23d69b5ead8fe2fdd54cbcbdfb48aa4231c9a0b...b8b20df1e8fa78594c77e2a113045130a4fffc7d

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.6@sha256:43bd2b95fda98a4653c0310a29b04ca417a637daea38c39d344ab82850123c51` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.6@sha256:0e9e2f491ad6d115793f0af98df823c4b91e985b787e96699aaee7fdce6ed203` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.6@sha256:f4b42fcfc9751d047bbb2220c04deac42aa8f811363ec78c37b216e79fba5227` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.6@sha256:268559ef5983068d79094ed70a219c9f0c4fc99d61621d682e4a9b3fc839bdb3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.6@sha256:268559ef5983068d79094ed70a219c9f0c4fc99d61621d682e4a9b3fc839bdb3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.6@sha256:315f8bb3a7e2d2875cefdc1c33427f2334fd9598b8258788729c32ee38d24349` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.6@sha256:4ed38cbb7ac8e1d687bac9bc1a40104ef596192f1164a26385f1c6e71f79bafd` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.6.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.16-agristack.5

<!-- source-commit: b23d69b5ead8fe2fdd54cbcbdfb48aa4231c9a0b version: 1.0.16-agristack.5 -->
Published 2026-12-29. Archive SHA-256 `020f23bfcf6129edb4824ff4082bfdb9a411806db533d5cddfeffa8f153a8dea`.

- Change: Pin openg2p-data to the corrected sample farmers (#594)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@b23d69b5ead8](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/b23d69b5ead8fe2fdd54cbcbdfb48aa4231c9a0b)
- Changes since 1.0.16-agristack.4: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/307b9c6864cb01b707bd9abb5a3d34b89249ef75...b23d69b5ead8fe2fdd54cbcbdfb48aa4231c9a0b

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.5@sha256:d502f5266074bce9bd033279e9fc2c446ae4fb847165ff368e5f8f56fdeb637e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.5@sha256:bda7e3ca577e22fe48de7ce6165f66a3a765949873b29ed69139f30d6d5eff1c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.5@sha256:e1c1a2759535f8f19de23806dbf21087033c0b995fee21744feb70514e08f02e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.5@sha256:5636b9df587601cb29c2ca06afe909d143fefd0c414f43a947f925a655a47ec1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.5@sha256:5636b9df587601cb29c2ca06afe909d143fefd0c414f43a947f925a655a47ec1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.5@sha256:099cc7a026c542bef93210fab3ae5f9298cd542b3fbedf8c678858da10ed92b4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.5@sha256:b00cb98541dfb10372cabeceb4cbdaafd84b0938f4a92a306b7bd8e8f94ab080` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.5.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.16-agristack.4

<!-- source-commit: 307b9c6864cb01b707bd9abb5a3d34b89249ef75 version: 1.0.16-agristack.4 -->
Published 2026-12-29. Archive SHA-256 `4cf20bc83ab61b18102b0064c58f37c0ae400787b65d7bf06e032a8e1ce48c47`.

- Change: Run the language test in the checks (#592)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@307b9c6864cb](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/307b9c6864cb01b707bd9abb5a3d34b89249ef75)
- Changes since 1.0.16-agristack.3: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9...307b9c6864cb01b707bd9abb5a3d34b89249ef75

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.4@sha256:761ba41e525c30af32185bb3dbabe3f683f6069939f6322dddec0cc01facaa6f` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.4@sha256:ee2a62bdecdd0fa5f1136ed69fb6c3cef55eb50d32fa802f92babdf0ad96a2bb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.4@sha256:5f475d53b055e2e8fefd0ca7f884c1cbecb7531f028c940e89d7de7ac6d5fdac` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.4@sha256:444f8d051af52753342da213daddf8ac01af4dbfdbab7c25d410876f5e610e2a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.4@sha256:444f8d051af52753342da213daddf8ac01af4dbfdbab7c25d410876f5e610e2a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.4@sha256:28d3f44f9c164d282c5558d44a2ca5dc99605fabf93d10c4fc862a83ec8f229c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.4@sha256:270ea33215654cc96d8c533e61e48e38b3fd8bdf26010e685a511d0cbb697947` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.4.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.16-agristack.3

<!-- source-commit: 6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9 version: 1.0.16-agristack.3 -->
Published 2026-12-29. Archive SHA-256 `0b2a99cb6e94cef01261198668ab7faebad7a3091fe706893985b6f9f2945aec`.

- Change: Add the missing common words to the language file (#589)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@6d9c4baf8969](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9)
- Changes since 1.0.16-agristack.2: https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/compare/417f75672b88ad2f3db431ac18c706857c8365dd...6d9c4baf8969b156bfe89eb2e857754a7dd3f3b9

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.3@sha256:1478d19b0214de613f5657f39f54ed3f910e0a55908f7dba4198c7d4acc331f4` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.3@sha256:1048764699fa33fef3a00ba001cd55a9bb7c91e4b9e11daa09c1e7e474ccdf4c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.3@sha256:1734dfafe45772cf161f5c1805206525f14f2f7d149494aab99ece1d79dc0c9b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.3@sha256:281ad07d1e17542af1fa595f9d9ce668ad47598a159ea22004e841e4c99f1eee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.3@sha256:281ad07d1e17542af1fa595f9d9ce668ad47598a159ea22004e841e4c99f1eee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.3@sha256:7c8a676847f766a0d020a5e7cd9d8f6ed3372d424cffad9e004be458939656bf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.3@sha256:e7a5cc6a47c97a214913818b80046f6b30c1ff445ec5757705ae9f5acfeef194` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.3.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

## 1.0.16-agristack.2

<!-- source-commit: 417f75672b88ad2f3db431ac18c706857c8365dd version: 1.0.16-agristack.2 -->
Published 2026-12-29. Archive SHA-256 `ccb097d5caf45b40ff00cb92402d61f382be0dbda4012339fe5c297bc35d5d55`.

- Change: Move the location save test to platform 1.3.2 (#586)
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@417f75672b88](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/417f75672b88ad2f3db431ac18c706857c8365dd)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.3.2:1.0.16-agristack.2@sha256:fbc634a18a9588e7e6412d76dd5e990be4c77c117f1ebc1973180f715450c71e` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.3.2:1.0.16-agristack.2@sha256:e9c363a6069e1ea09857814f4eb201dc4ebc1e792bda431c7b685b6aa6231b7c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.3.2:1.0.16-agristack.2@sha256:9ec0be130e5aeaf519a5537bf83db2a1070bc3e642a3edd94316d13082cb2645` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.2@sha256:4047a0594193a70384a3c60c6145692743270245293a2821e88f0ef1efdd8e02` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.3.2:1.0.16-agristack.2@sha256:4047a0594193a70384a3c60c6145692743270245293a2821e88f0ef1efdd8e02` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.3.2:1.0.16-agristack.2@sha256:4333eb7cb428c8d4b22e249d587addefe98c65b7905f8fa43bb02f70dad10e59` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.3.2:1.0.16-agristack.2@sha256:8b848ac6afdba5108da8b31d93cc26fac8493a71ee3f1e8a47525f4f6b0aeb58` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `eoan/farmer-registry/dashboard-api:0.0.0-develop` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

This chart is not for New Dev, staging or ATI; use the values file from the Open Agri Stack server.

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/agristack/openg2p-farmer-registry-1.0.16-agristack.2.tgz -n agristack --reset-values -f <values file of the Open Agri Stack server> --wait --timeout 15m
```

