# openg2p-da-registry: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.8-develop.69

<!-- source-commit: fe98858f8c46ea8c84f62a4f32221b336a0454c4 version: 1.0.8-develop.69 -->
Published 2027-01-01. Archive SHA-256 `a62c48ad08c47382c8fb61765b58bc57ecd52fd2a0f3b88b2f615d17384dc2dc`.

- Change: Run the chart's own helper containers as a non-root user (#167)
- Source: [Centre-for-Open-Societal-Systems/da-registry@fe98858f8c46](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/fe98858f8c46ea8c84f62a4f32221b336a0454c4)
- Changes since 1.0.8-develop.67: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/962cc14936d97a28d56acaefbb571db6b22f5b4d...fe98858f8c46ea8c84f62a4f32221b336a0454c4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.8-develop.69@sha256:6c9d86fed2e819000f98ab8b97af6f014f3b6416290c80742befa4f61771a010` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.8-develop.69@sha256:a51314a02ca0245fc56bede868b766f4b415f5c0d0319c0629f15ea0d240da66` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.69@sha256:f943d7cf837747922592042048702b6c8f3b0ee04656b4a9e32c1b259454ff6d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.69@sha256:f943d7cf837747922592042048702b6c8f3b0ee04656b4a9e32c1b259454ff6d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.8-develop.69@sha256:03c77235f30f86c457ebd19dd16d63cb8ce5429e844b1f667f054abca97e6736` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.8-develop.69@sha256:b6655b775cc8360f306a11fffea6efc4997185e0bbf610bcc9527aa670899172` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.8-develop.69@sha256:085ab2a7f5e2e0bfa5e746e3a7acb9929306988386b35bd47c3fb902406dd8f5` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.8-develop.69.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.8-develop.67

<!-- source-commit: 962cc14936d97a28d56acaefbb571db6b22f5b4d version: 1.0.8-develop.67 -->
Published 2027-01-01. Archive SHA-256 `1d74bc7480e34b8234dc839bb22ab0de6e918907f6c434176b66b9874323f5bc`.

- Change: Fix the helper images of the chart to an exact version (#165)
- Source: [Centre-for-Open-Societal-Systems/da-registry@962cc14936d9](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/962cc14936d97a28d56acaefbb571db6b22f5b4d)
- Changes since 1.0.8-develop.66: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/c3385dc1bdd4f71969a0348b0372f4ed4e3c9d15...962cc14936d97a28d56acaefbb571db6b22f5b4d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.8-develop.67@sha256:58f9b1a218a3313dc2b5002383caaa691a130f78f10498bc0e323970ea446291` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.8-develop.67@sha256:0cafe82221dd1a815614857efe61a135b973399eb2495ffd23642d34c7b0fd5d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.67@sha256:7416341a977bc443e199c0331c12c7fdee92291aae372819882381a644a19f62` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.67@sha256:7416341a977bc443e199c0331c12c7fdee92291aae372819882381a644a19f62` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.8-develop.67@sha256:8fe70a9ebc3aa9200624c52b5660dc9f2dc0a06ddd3fb127a3b9fd263a3546b5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.8-develop.67@sha256:296eb4957cffc58048dc275c6b9eae2be58b64992f005af8875c83629e54d0e1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.8-develop.67@sha256:76a9497611556ff3453d82013a01c0617fef2f0830b3ca76340504eb4138f9de` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.8-develop.67.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.8-develop.66

<!-- source-commit: c3385dc1bdd4f71969a0348b0372f4ed4e3c9d15 version: 1.0.8-develop.66 -->
Published 2026-12-31. Archive SHA-256 `04420d39b265c89ff3fbfa3803662843e55660346e508c3267729df70b590553`.

- Change: Keep idle connections to the staff and partner APIs open (#162)
- Source: [Centre-for-Open-Societal-Systems/da-registry@c3385dc1bdd4](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/c3385dc1bdd4f71969a0348b0372f4ed4e3c9d15)
- Changes since 1.0.8-develop.65: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e14909f23a4bd20be594b61b351f740eadf23ba0...c3385dc1bdd4f71969a0348b0372f4ed4e3c9d15

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.8-develop.66@sha256:d07776d7c65ca4c3bdb33d188f5275adb6b4ad30f5daa575a02ccfc8c40dd3a5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.8-develop.66@sha256:fec5bb54a0abcb7870f01c65545b99e817a4238433efb1f534be12cb2cefa730` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.66@sha256:f46ab12b4c858fcd0863a2514a5fd50324f5223f311c0ac6e6db6872a35b7da8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.66@sha256:f46ab12b4c858fcd0863a2514a5fd50324f5223f311c0ac6e6db6872a35b7da8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.8-develop.66@sha256:abf7fcb32d57e29adbb6190fa9d3bbc8b58d1c19849f645cce8ceb8c38d9c65b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.8-develop.66@sha256:2f79c24e823274acde89130924da028f11cc25fceaf015bc02802832a110cef2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.8-develop.66@sha256:fea9f031498d33d5bf18defe8ec5e0e32bc9aa38c4ce25128b8806f9d77f4256` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.8-develop.66.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.8-develop.65

<!-- source-commit: e14909f23a4bd20be594b61b351f740eadf23ba0 version: 1.0.8-develop.65 -->
Published 2026-12-31. Archive SHA-256 `d082d3f7c499c6ce994e4db0190dc47c370ba0832f6604500d954027cc146530`.

- Change: chore: raise the version to 1.0.8
- Source: [Centre-for-Open-Societal-Systems/da-registry@e14909f23a4b](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e14909f23a4bd20be594b61b351f740eadf23ba0)
- Changes since 1.0.7-develop.64: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/3ae409d842869829a02b7c73522696ca976781b7...e14909f23a4bd20be594b61b351f740eadf23ba0

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.8-develop.65@sha256:5cd17b2de49fee04672eb9c444a26f24f4994626aad61d1428adbcd57b01fced` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.8-develop.65@sha256:3df0961811b4eb69e67e99619186ce728c77186668511068faa9799ffb63760c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.65@sha256:44180eb723a69202be8cdbee7644e57ff7f49881c6c7e94132102acc906ec639` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.8-develop.65@sha256:44180eb723a69202be8cdbee7644e57ff7f49881c6c7e94132102acc906ec639` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.8-develop.65@sha256:c3b8755c28e010781b5681220679ff6a78f11fd0947d155a9a4bcc65ceed6f12` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.8-develop.65@sha256:91ed041a26b4e86ee4767b50d24797bb7aef505a8865a5c29c6f47e04bcdde70` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.8-develop.65@sha256:409acb56c268d8f0a1e129771f702f3342fc0c4e1f31ac47351b883d0f017a9a` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.8-develop.65.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.7-develop.64

<!-- source-commit: 3ae409d842869829a02b7c73522696ca976781b7 version: 1.0.7-develop.64 -->
Published 2026-12-31. Archive SHA-256 `2b2a20e5fdc83f35e0ca687c2b01c782df9c26b5af0d642a370c9b3fb178afe6`.

- Change: Raise the version on develop after a promotion to staging (#161)
- Source: [Centre-for-Open-Societal-Systems/da-registry@3ae409d84286](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/3ae409d842869829a02b7c73522696ca976781b7)
- Changes since 1.0.6-develop.63: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/910a1c10113d44ee322a5b4ceb80d5d8d6a9de83...3ae409d842869829a02b7c73522696ca976781b7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.7-develop.64@sha256:03f0b05179dad932048b1b34512516d1e4c648cfe05d788aec6638029a69c023` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.7-develop.64@sha256:96fa058ce80eafaa557561e366df14cf9086342068ea130e23845af4eadfd511` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.7-develop.64@sha256:0221a90e38660dd4fd5fdd25ed7362b681f06d8a486ae4b870d85f68b3e9e116` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.7-develop.64@sha256:0221a90e38660dd4fd5fdd25ed7362b681f06d8a486ae4b870d85f68b3e9e116` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.7-develop.64@sha256:b6eaae040f2c08ab5695382ecff62dd544ff87b304938799cffb378be1df3d89` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.7-develop.64@sha256:7d45b6744a597813532234ff8241e6eac65ff101136a30455f8e00f7ad077031` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.7-develop.64@sha256:a51e22b5ff5085b647568d0dedeb89ddbef4d7015015ed9aff84c8dcdd606c8c` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.7-develop.64.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.6-develop.63

<!-- source-commit: 910a1c10113d44ee322a5b4ceb80d5d8d6a9de83 version: 1.0.6-develop.63 -->
Published 2026-12-30. Archive SHA-256 `e8e8a8a7c50ecf1a8c93a150850ef8fdaac666148428650e8a631c84f3c062f3`.

- Change: Keep the month and year of birth in step with a changed date (#160)
- Source: [Centre-for-Open-Societal-Systems/da-registry@910a1c10113d](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/910a1c10113d44ee322a5b4ceb80d5d8d6a9de83)
- Changes since 1.0.6-develop.62: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/d79577225be9063774cd50b71a21fe14f701ea03...910a1c10113d44ee322a5b4ceb80d5d8d6a9de83

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.6-develop.63@sha256:1db8af2f8d4ee5c2e4cb4136586db7c247fd239e7bff15c15d54a0f940be51fb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.6-develop.63@sha256:c3f4f366ad879becead6b5f535f4a892eb09b1a571ab24643c07b50268ae35c2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.63@sha256:a6b5bef3602e9230b8a4d07dfe3969b7161b82a08670e01f10a82e8d7b2e0f2d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.63@sha256:a6b5bef3602e9230b8a4d07dfe3969b7161b82a08670e01f10a82e8d7b2e0f2d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.6-develop.63@sha256:4f540e0c9b1ee31a34c40aab8644fd737618ec9658d49aa38edb9fe04b4d4dec` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.6-develop.63@sha256:ba4df5d846fec8f6d7d1fd9b296f4ff47e0f47e4074ee6e366b4278bdb97f71b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.6-develop.63@sha256:d0aa43a67c7156f626b186974f36e5298c7ee66a4ba8727f49641f734b9e7be6` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.6-develop.63.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.6-develop.62

<!-- source-commit: d79577225be9063774cd50b71a21fe14f701ea03 version: 1.0.6-develop.62 -->
Published 2026-12-30. Archive SHA-256 `c27b7722f4fb41d9e42099886f2482d94f7dd6284299b713c7d7b7764cd46b64`.

- Change: Show the month and year of birth when there is no full date (#159)
- Source: [Centre-for-Open-Societal-Systems/da-registry@d79577225be9](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/d79577225be9063774cd50b71a21fe14f701ea03)
- Changes since 1.0.6-develop.61: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/5b6f728ff95456a4fa6d9445570936f744aaf343...d79577225be9063774cd50b71a21fe14f701ea03

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.6-develop.62@sha256:fd15228af9764ed7a292296028087e4713787b5c28744d7b93945591a105f003` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.6-develop.62@sha256:959c885031b515b3f46af482e15fdd1d8940b0debb4cfeb6c1ee312e46464132` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.62@sha256:1ac49352f247db625d74ca8259a28e6077784dddd3c063a97cc6a6b1ff66f65e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.62@sha256:1ac49352f247db625d74ca8259a28e6077784dddd3c063a97cc6a6b1ff66f65e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.6-develop.62@sha256:16916b1e16a8f899c35a46be040b93cbfa809c3d14f11b0fded6cbefb566a580` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.6-develop.62@sha256:67d2a07a8861e1c515853be5e497734064fa599466b53023f8161cb9762f7c05` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.6-develop.62@sha256:121246fb873317b7f2ebf95dfe79e307b23b39769195f94fe8e8126c3b625003` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.6-develop.62.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.6-develop.61

<!-- source-commit: 5b6f728ff95456a4fa6d9445570936f744aaf343 version: 1.0.6-develop.61 -->
Published 2026-12-30. Archive SHA-256 `17fa3b6ab53ab478fe3fef6a08cf1a0562e65d48b89e09333e9f1ae915423642`.

- Change: Keep the date rules with the newer widget package (#157)
- Source: [Centre-for-Open-Societal-Systems/da-registry@5b6f728ff954](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/5b6f728ff95456a4fa6d9445570936f744aaf343)
- Changes since 1.0.6-develop.59: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/035e1d978da6b65239c8c90d3c9b2d775d2ac455...5b6f728ff95456a4fa6d9445570936f744aaf343

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.6-develop.61@sha256:4d85af7bf04797a3cf4fc8c1af994aa936b4d5ec1f86903820e2d14bcf1f676e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.6-develop.61@sha256:7c51026d02c5c955e0c60a1ab68048346ffb6a81606531c6a2be29a21f98d08d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.61@sha256:e4781432f48df967d60b0e2d385357a33a7b18c0bdc6b4cfaac7b7e7b38185d2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.61@sha256:e4781432f48df967d60b0e2d385357a33a7b18c0bdc6b4cfaac7b7e7b38185d2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.6-develop.61@sha256:3b5f81085e815ffe6283c39684d85acd760499b3ea7bfd0a64dfd20228cc9d77` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.6-develop.61@sha256:3b7dd700ddc0bd2ac86b230f9314e5f1963c159ffeb1265c1333a62778311538` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.6-develop.61@sha256:8579a2698f37fecb93bf7e90374a6155e24ee4a5060aa010c04cfcaa9256e8d6` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.6-develop.61.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.6-develop.59

<!-- source-commit: 035e1d978da6b65239c8c90d3c9b2d775d2ac455 version: 1.0.6-develop.59 -->
Published 2026-12-30. Archive SHA-256 `90ff2f1753563390d36a5589444e9034236cf72d418888f26d6abe91cb729d7e`.

- Change: chore: bump release version to 1.0.6
- Source: [Centre-for-Open-Societal-Systems/da-registry@035e1d978da6](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/035e1d978da6b65239c8c90d3c9b2d775d2ac455)
- Changes since 1.0.5-develop.58: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/1b71edbc352c832b1e4d6c9b449133ce7966a2e7...035e1d978da6b65239c8c90d3c9b2d775d2ac455

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.6-develop.59@sha256:3f173c60cd77ed857e1e0e2c3e3d0181681b1933fe7bcccfd518f9d046d4c4df` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.6-develop.59@sha256:3a14914c7b3b360c2b500d3be0550bb5be8041442e1f9a412f3ead7b662fe378` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.59@sha256:2ab0264081e3d9555799b9bc719ac440e5da150d6e30ce1b304e86b239833194` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-develop.59@sha256:2ab0264081e3d9555799b9bc719ac440e5da150d6e30ce1b304e86b239833194` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.6-develop.59@sha256:701d4fe2d3140b3be492476bb2dc1ee1ce1d0a95b1011dcc9792e405841d7f14` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.6-develop.59@sha256:df64454377a4a2c58e71445ae7660113391d5cbd30352588093b5074058f07e3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.6-develop.59@sha256:42add42870c6d54e90acef8baa71299214a6d6852ecfde03b455d58a1a26a8ed` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.6-develop.59.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.5-develop.58

<!-- source-commit: 1b71edbc352c832b1e4d6c9b449133ce7966a2e7 version: 1.0.5-develop.58 -->
Published 2026-12-30. Archive SHA-256 `288be96a0b1d9eccd345a8040a8f44845f65a937538dfb1957faeb1fd83ef227`.

- Change: Keep every key of a date typed after the date message (#154)
- Source: [Centre-for-Open-Societal-Systems/da-registry@1b71edbc352c](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/1b71edbc352c832b1e4d6c9b449133ce7966a2e7)
- Changes since 1.0.5-develop.57: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/ca146443eab266818dfa4ac2f749d3bb5977b0a5...1b71edbc352c832b1e4d6c9b449133ce7966a2e7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.5-develop.58@sha256:743a747faed67c66549f79682d16c9982eb6431be53ffc76c8d903177842a33f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.5-develop.58@sha256:24379af69231d0dc31dc1ee9d769cd76cbb4e7d79a06ce42efe47ad6954ba343` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-develop.58@sha256:8195fe895a9e49ce749df64f9690ba638888fb79d4db721301e16eb39b38d69c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-develop.58@sha256:8195fe895a9e49ce749df64f9690ba638888fb79d4db721301e16eb39b38d69c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.5-develop.58@sha256:729eca82df39dc56a84be9979fcaefd96ed96095225330cf94da0200d4a3f991` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.5-develop.58@sha256:9ca88a33bae14d813c1f7b3367d44272cd954b0e233a78a2ab21f9b6de3599b1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.5-develop.58@sha256:d9bac955a49c0bfe4c97bc1df62f8acaafac708be2730cce32fa92fe3891024e` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.5-develop.58.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.5-develop.57

<!-- source-commit: ca146443eab266818dfa4ac2f749d3bb5977b0a5 version: 1.0.5-develop.57 -->
Published 2026-12-30. Archive SHA-256 `0eca311169f713119033a004a425b5b4e4864b2dd7df76acc51e40b118fec0a8`.

- Change: Show the date message when Save is clicked from the box (#152)
- Source: [Centre-for-Open-Societal-Systems/da-registry@ca146443eab2](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/ca146443eab266818dfa4ac2f749d3bb5977b0a5)
- Changes since 1.0.5-develop.56: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/5ef40956943b5069ee3cc6c652c4c69a015fd7d5...ca146443eab266818dfa4ac2f749d3bb5977b0a5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.5-develop.57@sha256:efde9815552730486e30a93a2da05b9162ac58cf700076d0d70812e769b681a2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.5-develop.57@sha256:38e0bd9517bde50587cb77f1559ca207aaa6bbc717c13e4cf042f0e07577e431` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-develop.57@sha256:4cf2e18482ee5fc1ee6c2ae2d9ff2456ffb2a146799c8ce6ae783504af99cbf6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-develop.57@sha256:4cf2e18482ee5fc1ee6c2ae2d9ff2456ffb2a146799c8ce6ae783504af99cbf6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.5-develop.57@sha256:484facb6d3844020580dce0311f18fd7216cc5483f82af42a37f114b532290ab` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.5-develop.57@sha256:ed335337a7c425b171bf2c1c35c0a35ad3524dcede94d4c5e2b4587722ec04b3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.5-develop.57@sha256:9e90b7eb8f205935cf77716f89c761c47381614c76e3fe0bd19d375a51497f64` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.5-develop.57.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.5-develop.56

<!-- source-commit: 5ef40956943b5069ee3cc6c652c4c69a015fd7d5 version: 1.0.5-develop.56 -->
Published 2026-12-30. Archive SHA-256 `91908f52a8a177be03eb5c479ec3574144cda398c2ed75bb921f50885f964297`.

- Change: chore: bump release version to 1.0.5
- Source: [Centre-for-Open-Societal-Systems/da-registry@5ef40956943b](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/5ef40956943b5069ee3cc6c652c4c69a015fd7d5)
- Changes since 1.0.4-develop.55: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/ca268463d23736fea34c3b1ac2ef3c7595daa1c6...5ef40956943b5069ee3cc6c652c4c69a015fd7d5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.5-develop.56@sha256:e982659205d60296f2bca0908e815a6f61ab435e77535d6c0eb75cd6d90d6c3f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.5-develop.56@sha256:924b45aba1fe9e558ec764f34a0327208320a06f27419750c4aca6a0ce6e878a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-develop.56@sha256:9303eac06ac3162db7e28f0049d468192fd4d9f037579470bb3cfc6708a07869` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-develop.56@sha256:9303eac06ac3162db7e28f0049d468192fd4d9f037579470bb3cfc6708a07869` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.5-develop.56@sha256:680d1e79d7afec3a2a1d1ce0f5627fc9c936539a7b432b0befa2d942eac55527` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.5-develop.56@sha256:6fbdc11f95dde15b5c6eee0ff46fe999eb1844978d58a3f2d0b81f50dc269161` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.5-develop.56@sha256:25924d6e7b8a70d76d9d18eaf69333e2206049102e7a30c99505e3e5f5c4df0c` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.5-develop.56.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.55

<!-- source-commit: ca268463d23736fea34c3b1ac2ef3c7595daa1c6 version: 1.0.4-develop.55 -->
Published 2026-12-30. Archive SHA-256 `5d15ce7cfae7162f7d5a25005c653146503b41914be4d27f636a27af13b88334`.

- Change: Hold Save while a date is outside its limits (#150)
- Source: [Centre-for-Open-Societal-Systems/da-registry@ca268463d237](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/ca268463d23736fea34c3b1ac2ef3c7595daa1c6)
- Changes since 1.0.4-develop.54: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/045a01ccc96d82e19a3f8c7eeb1f43ebb49d9f39...ca268463d23736fea34c3b1ac2ef3c7595daa1c6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.55@sha256:6f28ce0b38e426ad3295498ba2149b4a535dddbfe2ad268137e1d12686a57cc5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.55@sha256:725d96b9548214f77342c54945c7e96a38ee00dd56adb81546afb43e8e5692ac` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.55@sha256:0c35d365122293478752bb9a8a95df2c50dec3f41521a801fcb35230359fc066` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.55@sha256:0c35d365122293478752bb9a8a95df2c50dec3f41521a801fcb35230359fc066` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.55@sha256:4bc9b863a763b614006bf5dea9deb5876c42fc6c77e2ef061669379f71d703c8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.55@sha256:ce8a1206e7b9557a171e230c83b6f996dfe217bc0232bee31e8c80d5e564eec6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.55@sha256:b983e2d4fd3f05960484a9e3fd019f63362bbe867ce4aea404f1332509e2a34c` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.55.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.54

<!-- source-commit: 045a01ccc96d82e19a3f8c7eeb1f43ebb49d9f39 version: 1.0.4-develop.54 -->
Published 2026-12-30. Archive SHA-256 `a521cf0cef58e2887b019ad5a593268264509e031da718bdc1adbabf3c597376`.

- Change: Keep the second click after a half typed date in an empty field (#149)
- Source: [Centre-for-Open-Societal-Systems/da-registry@045a01ccc96d](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/045a01ccc96d82e19a3f8c7eeb1f43ebb49d9f39)
- Changes since 1.0.4-develop.53: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/c821c07407ff2324e6b9cbc4fae8c16c4d3208d9...045a01ccc96d82e19a3f8c7eeb1f43ebb49d9f39

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.54@sha256:d0abb19ef2e7ab18a990cd7b65864bc0e30eb866411910c692580b7b293bbcb4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.54@sha256:9bc5b382c89786bcd3ce2c452d5de7f64b726ae3ed9a0e9c712c4e823d07dfe1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.54@sha256:86b1bf9b0ae67947d754f0ede769515c1753758caf304f82019131902b4094bd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.54@sha256:86b1bf9b0ae67947d754f0ede769515c1753758caf304f82019131902b4094bd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.54@sha256:7b12c74e599577489bd3be8ae6697a0a5ecd8aff043517a0daa7849beb1945e0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.54@sha256:e7c75b3f4bc3ecebac1e9859700d9e040041f23ec417a788dc03abec73d179a7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.54@sha256:7b600b6b690005ed4ac0f15ffdad3894fcb1be105b11b2af4f143d20569e16fb` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.54.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.53

<!-- source-commit: c821c07407ff2324e6b9cbc4fae8c16c4d3208d9 version: 1.0.4-develop.53 -->
Published 2026-12-30. Archive SHA-256 `995ac6d19855a13b2271ffd56574f7b86f5b48771ecf2e9b2e979037de8ddb9e`.

- Change: Dates: never save a mixture of a stored and an unfinished date (#147)
- Source: [Centre-for-Open-Societal-Systems/da-registry@c821c07407ff](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/c821c07407ff2324e6b9cbc4fae8c16c4d3208d9)
- Changes since 1.0.4-develop.52: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/a25dfacb06c2ae14a786ed41ffa9322d2274b61d...c821c07407ff2324e6b9cbc4fae8c16c4d3208d9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.53@sha256:4f323be2303e15a8e2b84e543e64c31fd817d1725f5a74e22d7f48ac38f94d30` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.53@sha256:1eb5f3cb4d5bc879817ffc93dd858f7d968b2d8313160486e0ca27d33d050dc8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.53@sha256:92efe3f363df034d233752ca3790b9c7f0f0e284e19002e075ce0e9c4ad9050c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.53@sha256:92efe3f363df034d233752ca3790b9c7f0f0e284e19002e075ce0e9c4ad9050c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.53@sha256:1adf52a975d539ba882fb27e6c511897ed53a12721305da43eeff6866d2ba78d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.53@sha256:5b3b86edbccc5a039788003ddfbe7d6c8bfcd7fe70e42060a2e7d9ac15e160c4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.53@sha256:c65e1e134854104a1b3aa1a89b9ccfe19e0e9a3b7c7268a409f254f3064ad290` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.53.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.52

<!-- source-commit: a25dfacb06c2ae14a786ed41ffa9322d2274b61d version: 1.0.4-develop.52 -->
Published 2026-12-30. Archive SHA-256 `a53000f626da34c92caa0392ffd987738fe58e0efe1cb0b688f9e44aad1449e0`.

- Change: Dates: a stored date can be removed again (#146)
- Source: [Centre-for-Open-Societal-Systems/da-registry@a25dfacb06c2](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/a25dfacb06c2ae14a786ed41ffa9322d2274b61d)
- Changes since 1.0.4-develop.51: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/d4c8156cb05224eae46f4382293959995e1b8b42...a25dfacb06c2ae14a786ed41ffa9322d2274b61d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.52@sha256:21f096f697f523a1bdb0b2d3813a7e2bf8ff62ee881475e402c730e03d28c518` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.52@sha256:8cf68c2d7d3b7060a9bcc257d459d03d6786723e62d72c763d200596c7bace18` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.52@sha256:b458a435ef871ae2aaf97a9f97529ed53db71b7bf62892eb23a242cdc0a33d78` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.52@sha256:b458a435ef871ae2aaf97a9f97529ed53db71b7bf62892eb23a242cdc0a33d78` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.52@sha256:e45a63b167e09f2f216141fc95cdc6f1ce94c89ad7d7f898b4850ebe86eaf9eb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.52@sha256:b5fac2874e66417ea326ba4e76e3564d9272043145b5ae42eeb06298b149eca6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.52@sha256:22bfee8e54b6b0f4cfe5b9a1bd5b44d022ff4a123f5e20b4a8d2d1171e831e6e` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.52.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.51

<!-- source-commit: d4c8156cb05224eae46f4382293959995e1b8b42 version: 1.0.4-develop.51 -->
Published 2026-12-30. Archive SHA-256 `88701d0fc3b538ff087a331c68e941cd492c0cff1c6b52ba645f1316f4eca836`.

- Change: Keep a stored date when a typed date is unfinished, and stop the redraw on a future date (#145)
- Source: [Centre-for-Open-Societal-Systems/da-registry@d4c8156cb052](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/d4c8156cb05224eae46f4382293959995e1b8b42)
- Changes since 1.0.4-develop.50: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2eb87b3819830b91da8f3736b0221487301e55ca...d4c8156cb05224eae46f4382293959995e1b8b42

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.51@sha256:7f747fe5b5c4fc941d97c642a3f1c3fd340ff943087c8d7c37beee16a75b20c4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.51@sha256:f938518e74e883287d9ca2c20a53b855abc552708728ccf7a993943081a2dd60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.51@sha256:229ba421c8fc5bdc655da3e7c77255466a81373b55b0e61c7c95af29f0d9397b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.51@sha256:229ba421c8fc5bdc655da3e7c77255466a81373b55b0e61c7c95af29f0d9397b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.51@sha256:5994736e24e14bcf4480dea67a4934b0c104e5ac879e42b6ffbc0d45e07ac6ed` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.51@sha256:87aacbd39427c024e6a50a78ddeaf7ecdaaab8a3fffb226f4bd3a0229cdc330d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.51@sha256:e88e364f1205f7e02ea069c5759b6951b7f0ee22b131969179d885cdfedabc2b` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.51.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.50

<!-- source-commit: 2eb87b3819830b91da8f3736b0221487301e55ca version: 1.0.4-develop.50 -->
Published 2026-12-29. Archive SHA-256 `2aac00606681da28a0583485cbaa23eea050017ba8cdc941bb02b409c65e2564`.

- Change: Run the language test in the checks (#144)
- Source: [Centre-for-Open-Societal-Systems/da-registry@2eb87b381983](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2eb87b3819830b91da8f3736b0221487301e55ca)
- Changes since 1.0.4-develop.49: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/d2b12537bc4614cee653f0385199bedbcc0ad5df...2eb87b3819830b91da8f3736b0221487301e55ca

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.50@sha256:808a2072688363eae54a1ce2f596d9efcc8b513eb93feee6dab7fa223dc96b60` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.50@sha256:fd091c036075affdb725f06e442bbbca7e7e0c5bad81d8afe3d4aa741e805952` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.50@sha256:a21fb91e7156d0bc942423f5ba104f27b8f3418a68ff2c60c32bbba02d1aaaf3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.50@sha256:a21fb91e7156d0bc942423f5ba104f27b8f3418a68ff2c60c32bbba02d1aaaf3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.50@sha256:c20c86dc71fe26cd43cf624d8c5a874045af1cd5fac0f888084c8e85f29cda73` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.50@sha256:2c71519b24c359b7ed52746bdbc499b806ae7688d2bb85c8f2c515e240d45040` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.50@sha256:5050dd420967e34c96b7d6d8b70f4d5d6769c2bdb7d4abd5df8c0b163c049422` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.50.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.49

<!-- source-commit: d2b12537bc4614cee653f0385199bedbcc0ad5df version: 1.0.4-develop.49 -->
Published 2026-12-29. Archive SHA-256 `32cc2f6ec693e1345718fff633004eae9fb4c093b08874b9bd18ce90644eba52`.

- Change: Set staff UI keep alive timeout (#143)
- Source: [Centre-for-Open-Societal-Systems/da-registry@d2b12537bc46](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/d2b12537bc4614cee653f0385199bedbcc0ad5df)
- Changes since 1.0.4-develop.48: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/9e4b85a6c9ea6e8b0e80e4cc5507bb7d58801f92...d2b12537bc4614cee653f0385199bedbcc0ad5df

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.49@sha256:71617391bbc1b1aafb83dc6e304300ec12d673090fe95fde997189c730ec2108` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.49@sha256:b58cc464669b8d1f49eeba18ba02c900e8db96edbeed2c9ebe539c8fc374a1aa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.49@sha256:f0af76ded52ad0adb82bcf38889747e9dad555f99e4d068b6d899ac95bfd847b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.49@sha256:f0af76ded52ad0adb82bcf38889747e9dad555f99e4d068b6d899ac95bfd847b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.49@sha256:e4cc38b1f3b238cb3a0c6a2c0192a655d6551ba0095d98e17c19fe0934853304` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.49@sha256:1df5ec86fdaba2c99cecacf4cd8adf0c4d9a52cf3be9d3cda009ab22eb95d20a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.49@sha256:e4b6de9a6c146fd6c426fdb2f2b8ce3ab6c52ee8d5802c25b84b143bf4ade5e5` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.49.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.48

<!-- source-commit: 9e4b85a6c9ea6e8b0e80e4cc5507bb7d58801f92 version: 1.0.4-develop.48 -->
Published 2026-12-29. Archive SHA-256 `4bfd14526137fdae882d50cc3d9ece0212d10abe5b57e853386f3c7c227fffef`.

- Change: Add the missing common words to the language file (#142)
- Source: [Centre-for-Open-Societal-Systems/da-registry@9e4b85a6c9ea](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/9e4b85a6c9ea6e8b0e80e4cc5507bb7d58801f92)
- Changes since 1.0.4-develop.47: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b75b6845cf284b8498647338c1f1c914d9289162...9e4b85a6c9ea6e8b0e80e4cc5507bb7d58801f92

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.48@sha256:eab29cb5891b26f4240cfaadf960c4e1e555833324eba13ac4fb19ee263ffee1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.48@sha256:8ae0912744fd7c5c2f1d518436cd53954a0365fc45b9f07d4e431a1ca43a5f6c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.48@sha256:7e6ee7a84029e7187a8cf7f4569eeb4ad9835df5ea0394bef9012266c7eceb1b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.48@sha256:7e6ee7a84029e7187a8cf7f4569eeb4ad9835df5ea0394bef9012266c7eceb1b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.48@sha256:44494b05c6eb45a35039bc30498ac5c9cb71711a69df533f53d1632063ac7c80` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.48@sha256:b2d1588377eb15d0cf6d01aae2e8c675126b4dafe0b306e547bf65b9d6805f79` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.48@sha256:a6146c7267b79abb7d70855c232afaa1a01a8523f0b7d9042ce4e2fb3a99767b` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.48.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.47

<!-- source-commit: b75b6845cf284b8498647338c1f1c914d9289162 version: 1.0.4-develop.47 -->
Published 2026-12-29. Archive SHA-256 `3ed44f31dfb2dbf37768be3759809bad2d3f4948d693eac8abe445c9b6601744`.

- Change: Add a button that promotes a reviewed pull request (#141)
- Source: [Centre-for-Open-Societal-Systems/da-registry@b75b6845cf28](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b75b6845cf284b8498647338c1f1c914d9289162)
- Changes since 1.0.4-develop.46: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/9bbe2c2a0ede81f827fe39aedefcbddfd787f3fa...b75b6845cf284b8498647338c1f1c914d9289162

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.47@sha256:688cff562786e17509cf667aa86873e484c9591e0051fd9149622a60c2482ef4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.47@sha256:e80ba5d3d8e07c1c4af50398830ce84d47facdf40ae0203c6f9a0fa34d472684` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.47@sha256:6c9fde7dc37ac5a1693af51e28d99be4d1bc6153ddb21796cb6033831f6d6610` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.47@sha256:6c9fde7dc37ac5a1693af51e28d99be4d1bc6153ddb21796cb6033831f6d6610` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.47@sha256:cce770532191e3b067bc5754151427a0055e195611200374abb2aa8c861847a6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.47@sha256:268d23c5424175b6745e8074603085de797df9f8961e47acca7766b61f54b096` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.47@sha256:361a5384ba14405e6a56df5189aca0afec5504c6d3c70c32151fb1b87f7736ae` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.47.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.46

<!-- source-commit: 9bbe2c2a0ede81f827fe39aedefcbddfd787f3fa version: 1.0.4-develop.46 -->
Published 2026-12-29. Archive SHA-256 `40a3766c8fdcac7f157a1dfd11ceae7ef0d3088d95ec1c4c758498f8cd11ec42`.

- Change: Merge staging into develop (#140)
- Source: [Centre-for-Open-Societal-Systems/da-registry@9bbe2c2a0ede](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/9bbe2c2a0ede81f827fe39aedefcbddfd787f3fa)
- Changes since 1.0.4-develop.45: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/1832b6712bf5f462987c286542b764d69dc3140e...9bbe2c2a0ede81f827fe39aedefcbddfd787f3fa

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.46@sha256:a63f8cfd820d9f2cbf02e0ac8c66f288a420fb1a3e0c3bc90613eabda90c5340` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.46@sha256:177cb5b0330ffd1a2fbcb679695c930d10c46ef532474b7c35ba2451d695157d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.46@sha256:00eb687abe679c1d1dd0c21916f698cc4dbf7197b6f42a2e53f859351b3014a9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.46@sha256:00eb687abe679c1d1dd0c21916f698cc4dbf7197b6f42a2e53f859351b3014a9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.46@sha256:fa1d9b82bce51bd9e249956925a3da97907b08e111eef9ad3ef4a228a51270b7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.46@sha256:965f75d187e609790c53cdf7c90066f1c568e86d3f9007bee5001613402998ca` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.46@sha256:7bb0fcf3e85ce19784dafe91043af4c5abcf2b47769273dff3264b496dcba8e5` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.46.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.45

<!-- source-commit: 1832b6712bf5f462987c286542b764d69dc3140e version: 1.0.4-develop.45 -->
Published 2026-12-29. Archive SHA-256 `6cdc839cd080a64b8f7ec8afa4886fd87e4ff777754b5f90845758363e3b70f8`.

- Change: Pin openg2p-data 228300d: ARTI header logo 32 px (#138)
- Source: [Centre-for-Open-Societal-Systems/da-registry@1832b6712bf5](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/1832b6712bf5f462987c286542b764d69dc3140e)
- Changes since 1.0.4-develop.44: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/318879b92b87ebbb5f613c8cfb07ea4145011bd2...1832b6712bf5f462987c286542b764d69dc3140e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.45@sha256:2080789c045448150a451142cfb5a8c69072bb93406ffb587ce3ec1468ec84b1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.45@sha256:727a03c30dc92c7dbba08f2ff19be5babe5f08bf8fc001539194f8d4c5bad0dc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.45@sha256:c272ef2dfe64454573603d15b5210db59dac7d35e0fee6a52134bec2a7f8bcd0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.45@sha256:c272ef2dfe64454573603d15b5210db59dac7d35e0fee6a52134bec2a7f8bcd0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.45@sha256:9f22eef842b93239ce074f5d5bf0564048be73f6fb0dfd1dcdc8d4c3db7461b6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.45@sha256:043bc7e58044b6e46d82586da143de917b39a93bf5f962d3f441f9b40ec22c76` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.45@sha256:e384d2c5133016d9a0a4fd3dacbc8a2c4df37dae88857947a2268f9c6af843b6` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.45.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.4-develop.44

<!-- source-commit: 318879b92b87ebbb5f613c8cfb07ea4145011bd2 version: 1.0.4-develop.44 -->
Published 2026-12-28. Archive SHA-256 `79e5f7e0c9e8ffab9dafc904bd607c88ca00cd20c7481e6f253e5fc5a658a065`.

- Change: chore: bump release version to 1.0.4
- Source: [Centre-for-Open-Societal-Systems/da-registry@318879b92b87](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/318879b92b87ebbb5f613c8cfb07ea4145011bd2)
- Changes since 1.0.3-develop.43: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/a8bee008775ac8f0a9d54616a9f83d5b8bf20540...318879b92b87ebbb5f613c8cfb07ea4145011bd2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-develop.44@sha256:4859acb740b5cff432281ebe4178a3447d3143111968717c251c44bef3dec4a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-develop.44@sha256:7d87b223b5436fcdd1a339daa017827cd4e1a0175b552c62c059efdd58c85b6d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.44@sha256:17671f7154eef8fdc922af8627f1bc45d7a483bbc3b12faaebe3e6077c6b92e3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-develop.44@sha256:17671f7154eef8fdc922af8627f1bc45d7a483bbc3b12faaebe3e6077c6b92e3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-develop.44@sha256:953bfd3cb27051f680f5a5eb1d4c63b936d4cef44d06afa89975e34edffbab4f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-develop.44@sha256:35e7b5e0a5c69e7996c572d7640f27337b38b1cc9d5db6f860402a3fe9129129` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-develop.44@sha256:cff4fbcecc957f7f895c7a63eebe39f11c5304e2ef800a5a568a8695a194f0a8` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.4-develop.44.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.43

<!-- source-commit: a8bee008775ac8f0a9d54616a9f83d5b8bf20540 version: 1.0.3-develop.43 -->
Published 2026-12-27. Archive SHA-256 `6f4719247fccd8972747d5925f21aaa20bc1802fd835425333ec18b02c1e63fc`.

- Change: Show Ethiopian dates beside Gregorian DA dates (#137)
- Source: [Centre-for-Open-Societal-Systems/da-registry@a8bee008775a](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/a8bee008775ac8f0a9d54616a9f83d5b8bf20540)
- Changes since 1.0.3-develop.42: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e87f9a23dd6a39db9ab3d5b0008d7ca13fad699f...a8bee008775ac8f0a9d54616a9f83d5b8bf20540

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.43@sha256:a04480c45713e3e6bc0a333a05ad81dfaf08005cfea95a94fdf9900cd52aaec7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.43@sha256:2f58fe00d7709b1866822687ad35f4d7884b15b076889ef39f5c3fb4726cb257` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.43@sha256:9c6b41852d403696b9afde66baff138464062d4bb6eff8677551c8c20c1c4fb4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.43@sha256:9c6b41852d403696b9afde66baff138464062d4bb6eff8677551c8c20c1c4fb4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.43@sha256:cc6c45fcf5780c706e6e344cc53503c4c9df5edda2e576bc3ed33115fbee3e6f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.43@sha256:f327a06fcca9793ee87a92b4f87fcbd122d28f1ee4a0143f54b32503197aa85b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.43@sha256:e14ce999ba10cbce332bdebd9749ad230617ffce3bc7a3545f770d6cb74f97ee` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.43.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.42

<!-- source-commit: e87f9a23dd6a39db9ab3d5b0008d7ca13fad699f version: 1.0.3-develop.42 -->
Published 2026-12-27. Archive SHA-256 `f171894c2bda839ece9060cb074582c7f16c8b6897365229816ffed7ced32f91`.

- Change: Pin openg2p-data 7c216d4 (#119): ARTI logo and tab icon (#136)
- Source: [Centre-for-Open-Societal-Systems/da-registry@e87f9a23dd6a](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e87f9a23dd6a39db9ab3d5b0008d7ca13fad699f)
- Changes since 1.0.3-develop.41: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/c67578a0e0dc4e0b72300f6b08c29e93d2f77cba...e87f9a23dd6a39db9ab3d5b0008d7ca13fad699f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.42@sha256:4b3be290eb7fb6c6c1697ef76fcfefddd0db29fdd088873c525eaca85234c172` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.42@sha256:2e5667c490e2b6bdc0998a322c6cc4b1b1c9e8e0c5b7472ef765362e7251b48c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.42@sha256:376a599a3bc1466e04416b95e75861867eaf6de79de6fe26e84af826d3d72b95` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.42@sha256:376a599a3bc1466e04416b95e75861867eaf6de79de6fe26e84af826d3d72b95` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.42@sha256:8a731ffd22373540c12ce70b5764c6b59cd4a81967a642241548d0f272427dd5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.42@sha256:dce175708f48a77b749502016ec2f7bd6af1b0330041e191ff3d4a0fc6946cd4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.42@sha256:7838178c82e440cfe6fb8f8537de12f99f881bbbaa18261c71d0c892529ea798` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.42.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.41

<!-- source-commit: c67578a0e0dc4e0b72300f6b08c29e93d2f77cba version: 1.0.3-develop.41 -->
Published 2026-12-27. Archive SHA-256 `8d74318e8500445b0309212c99f5b580da35fb36d63d85b22e4877836383ee45`.

- Change: fix(staff-ui): ARTI logo and tab icon for the DA registry (#135)
- Source: [Centre-for-Open-Societal-Systems/da-registry@c67578a0e0dc](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/c67578a0e0dc4e0b72300f6b08c29e93d2f77cba)
- Changes since 1.0.3-develop.40: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/79f2c3bca9748aeb9949a2dc8b61b1d3086ba0d6...c67578a0e0dc4e0b72300f6b08c29e93d2f77cba

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.41@sha256:748bff76c896585978bfb603146264cf1f30dd1d4f0d834461aa55c93e2d0df3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.41@sha256:ac525fb7ba2a79213ae0094e262ecfd3d0e90b8e3acaf8bac866c8fa193ed568` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.41@sha256:f00da10da57eb1b9e09c6724b8e403b2e74cbe9dbaf1b755d739158699dcbd00` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.41@sha256:f00da10da57eb1b9e09c6724b8e403b2e74cbe9dbaf1b755d739158699dcbd00` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.41@sha256:6cf8ff0f64326bd15fd83a9f0cf66786e3b55d807d085c162aafb0b051a9837a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.41@sha256:dc56f78e387c3ab9a049118b4999208ccd7dc08e923dec5c8cb997e09537e8f9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.41@sha256:7ba84bfd79cc1a36c07c01e67b4e94896c1c36e2aea42b7245626bc565b9c60e` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.41.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.40

<!-- source-commit: 79f2c3bca9748aeb9949a2dc8b61b1d3086ba0d6 version: 1.0.3-develop.40 -->
Published 2026-12-24. Archive SHA-256 `5d78187f7549c0258e76e550432a63fc5ad9db87d5b1c645e2a907491d830cd1`.

- Change: Merge pull request #134 from yash7473/feat/staff-keycloak-accounts
- Source: [Centre-for-Open-Societal-Systems/da-registry@79f2c3bca974](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/79f2c3bca9748aeb9949a2dc8b61b1d3086ba0d6)
- Changes since 1.0.3-develop.39: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/70a5b56b9e6e83236ace570aa533f2c5dfc8ca26...79f2c3bca9748aeb9949a2dc8b61b1d3086ba0d6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.40@sha256:f39041692ebd2dc8427732bf3d2b238012495cd6ca167841c90e284b34c2b0b4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.40@sha256:8c7367f3ff4e8e71702408ee8595e54899548df5a31720cfc2b2054903bc0463` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.40@sha256:3b5e887e2d626206fd7f90d1d652c94b2f6f33243c67b85ccdce6746be76b123` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.40@sha256:3b5e887e2d626206fd7f90d1d652c94b2f6f33243c67b85ccdce6746be76b123` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.40@sha256:7906b46a0ef7e291f5390178c019eabdffa4f43fd33f159b92f736d9b1f409a4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.40@sha256:e06f2427619c6ede69ad8f6fbae61288adb2ed85a925c9f734939fe5cfffbc27` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.40@sha256:08a1880f360499a2917fb08ed800294b1107f597e36038a50a5c32cdcae82436` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.40.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.39

<!-- source-commit: 70a5b56b9e6e83236ace570aa533f2c5dfc8ca26 version: 1.0.3-develop.39 -->
Published 2026-12-23. Archive SHA-256 `ce1fdadb937bfff2f66796043cd298bc7127805f9033e7af02a5f0e4765f3fe2`.

- Change: Add the registry developer guide and shared team skills (#133)
- Source: [Centre-for-Open-Societal-Systems/da-registry@70a5b56b9e6e](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/70a5b56b9e6e83236ace570aa533f2c5dfc8ca26)
- Changes since 1.0.3-develop.38: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/3210241ee4fba5c7929828108d3d28cf9113c7ef...70a5b56b9e6e83236ace570aa533f2c5dfc8ca26

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.39@sha256:bc489bb8308c9050ddd4129cc286a362b79202c6450f0042d335706915079972` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.39@sha256:a1bd51cce40040ac22f92d476f2b517201fc732e7055c753019bf815cadd9518` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.39@sha256:75f9434884de80b9859be23f99ef69256bf5430beaf18d5bad095fed4b9944f5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.39@sha256:75f9434884de80b9859be23f99ef69256bf5430beaf18d5bad095fed4b9944f5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.39@sha256:76eb9715624fe88e464cd79e8a47a2571013c7211830623ec5aa1d43beec013a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.39@sha256:bf4af91b1b1cb8564e4e07948afe47ce50e119bf4073e4115746ca5f41a3cacb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.39@sha256:e00a094704e821b0d0fda0085ab4a4a0d7c55259edbd647d6041214d0307c94b` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.39.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.38

<!-- source-commit: 3210241ee4fba5c7929828108d3d28cf9113c7ef version: 1.0.3-develop.38 -->
Published 2026-12-23. Archive SHA-256 `036d612ecf85c476e88e7af11215d21c6502f217e21c56b96b122554c3f8259a`.

- Change: Show the OAN tab icon in the DA staff portal (#132)
- Source: [Centre-for-Open-Societal-Systems/da-registry@3210241ee4fb](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/3210241ee4fba5c7929828108d3d28cf9113c7ef)
- Changes since 1.0.3-develop.37: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2d7c0f962ff7165ce146f7348da78255eb27dc05...3210241ee4fba5c7929828108d3d28cf9113c7ef

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.38@sha256:d1d6ce2560e4f9adbf28c23ede77c1ff95c421a09fe3c25e146e6509c9274a75` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.38@sha256:5ae8950988eed1f8d217a7fc82bf0aa4ad526106c32f11e771eee2e951b9523d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.38@sha256:871b5ab36be899c4898d050ad5adaa7f381561d7d24fdef18f7faed25ffaa3ca` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.38@sha256:871b5ab36be899c4898d050ad5adaa7f381561d7d24fdef18f7faed25ffaa3ca` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.38@sha256:9f9dc4c6917749e19184eeebb92133659976b82022280420ad8d2c7c9bbb3528` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.38@sha256:1293bc1229b29e052577d48a081e529525d26938f4d184a3369fddc78e8ed455` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.38@sha256:2beab57ad8102471fbb3bf7ee580f4bcd47e2dc264e8e4ae8e99fbeee2dc6108` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.38.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.37

<!-- source-commit: 2d7c0f962ff7165ce146f7348da78255eb27dc05 version: 1.0.3-develop.37 -->
Published 2026-12-22. Archive SHA-256 `7ceb893874593a012d103e91b138d0bd7efd6c3924711c881aea357705512d91`.

- Change: Test the ID generator database the chart renders (#118)
- Source: [Centre-for-Open-Societal-Systems/da-registry@2d7c0f962ff7](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2d7c0f962ff7165ce146f7348da78255eb27dc05)
- Changes since 1.0.3-develop.36: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/8f4f8db7f0bf858667d6c29de30c927cb36e89da...2d7c0f962ff7165ce146f7348da78255eb27dc05

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.37@sha256:bb79f14995ea90d8defc1892948a63ddb58b0fd5554c77392321b7c746614034` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.37@sha256:2d48d8186727e96fe4f6a0b6499367b4afde1a388eacc7e07eb63277abe8705a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.37@sha256:643b2594f34d27d04a0f8ad449493f6bc23e178b181ff67dce0a58a479cd7ae6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.37@sha256:643b2594f34d27d04a0f8ad449493f6bc23e178b181ff67dce0a58a479cd7ae6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.37@sha256:082b23ac056f2ea3e2691d0b8485ee335c657366985d17c67b110136a1320f56` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.37@sha256:6ca8b3e529f52832240ccc0458464af177f5fd42cdb3ead83b5debf4b31ad319` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.37@sha256:f5be962854363cba8803e7feca5c3d78e62a36c3b403e2185ab0fdebef1e1a4c` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.37.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.36

<!-- source-commit: 8f4f8db7f0bf858667d6c29de30c927cb36e89da version: 1.0.3-develop.36 -->
Published 2026-12-22. Archive SHA-256 `2515ad83c89f13a00a1a7351b0ae38c0b5e528c705cd44c6e8954d8e11beb993`.

- Change: Make a failed startup migration stop the DA pods (#116)
- Source: [Centre-for-Open-Societal-Systems/da-registry@8f4f8db7f0bf](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/8f4f8db7f0bf858667d6c29de30c927cb36e89da)
- Changes since 1.0.3-develop.35: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2c1558628d26440b495a91057eef91c2104bc50e...8f4f8db7f0bf858667d6c29de30c927cb36e89da

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.36@sha256:7871b0953f1eb377b3257a2203c8ff2262952bfb6851636445f2246ebdf8c393` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.36@sha256:a4d0fd5d36d892cbfba282d89c414b069f894e2d0208c791923e922cdbb95a85` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.36@sha256:a627f19cea4dfcf577c3eaca38127e3483defa350cf58aeab2cf36dcfd34ac14` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.36@sha256:a627f19cea4dfcf577c3eaca38127e3483defa350cf58aeab2cf36dcfd34ac14` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.36@sha256:c328aadba96854e504317359926ea7f1ad7f9582a2c665a61614d931e4d07e59` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.36@sha256:481911faec0bd86d6570a246514b07779284cde31a958d62164c15c1af02f893` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.36@sha256:7757a78b65bd0a6a8c216bc060e3773c41e60a4991906493895431d9e3db3071` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.36.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.3-develop.35

<!-- source-commit: 2c1558628d26440b495a91057eef91c2104bc50e version: 1.0.3-develop.35 -->
Published 2026-12-18. Archive SHA-256 `e6f5d30f3b60f17520f6250ab0ff9e8c0df5e067cebbe8dc66e72028d8262db8`.

- Change: chore: bump release version to 1.0.3
- Source: [Centre-for-Open-Societal-Systems/da-registry@2c1558628d26](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2c1558628d26440b495a91057eef91c2104bc50e)
- Changes since 1.0.2-develop.34: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/172f934ac2c0bd3d8ed4b2795ebfcb915e0f80e3...2c1558628d26440b495a91057eef91c2104bc50e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-develop.35@sha256:abcbb0774c51d862115d3d4629e5c9728054fa7c00e48380eb1d4908b8a2156f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-develop.35@sha256:c69ffb098f67c4dcfd42a4393249240efac1b44ebfbbd13197f3e9c2f9b2177f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.35@sha256:415ac6e1de9eb0f440d84a6bea9d1cb49f37750185dd2420be1c675b65c2362c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-develop.35@sha256:415ac6e1de9eb0f440d84a6bea9d1cb49f37750185dd2420be1c675b65c2362c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-develop.35@sha256:be46a808f71bab62a3cfea6270dc624cdef73259096fa8a385cd7cd9bd4dbdb1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-develop.35@sha256:45233ffa339c687fb6da1d7b6bbfe503313f2b363149b0cae7f10f3e2518317b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-develop.35@sha256:4135e4b70977d4470ca70746a8e21e365fe3493348fc69d1ba320f30ebe0e5dc` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.3-develop.35.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.2-develop.34

<!-- source-commit: 172f934ac2c0bd3d8ed4b2795ebfcb915e0f80e3 version: 1.0.2-develop.34 -->
Published 2026-12-18. Archive SHA-256 `0d55b68ab7c1e740bf8051c84101104170ed3d77f401892184da14638a92ea7f`.

- Change: Merge pull request #130 from yash7473/fix/id-generator-restart-on-id-types
- Source: [Centre-for-Open-Societal-Systems/da-registry@172f934ac2c0](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/172f934ac2c0bd3d8ed4b2795ebfcb915e0f80e3)
- Changes since 1.0.2-develop.33: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/28264abb1f0bd363f0dd34653fd091452f2f89cf...172f934ac2c0bd3d8ed4b2795ebfcb915e0f80e3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.2-develop.34@sha256:714b9c684ed54789c2b8c9c4841567b9d9ebb82a435608c9c68642f6a18cd41a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.2-develop.34@sha256:60f4b7698d805456b918deddfad03adee8f1df9d3d1a608277b9b6bdd9154093` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-develop.34@sha256:f8539f8615f11262442a4955f57d667e859ade1746741d415525c4b382c37bfe` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-develop.34@sha256:f8539f8615f11262442a4955f57d667e859ade1746741d415525c4b382c37bfe` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.2-develop.34@sha256:6daa1bee0a3cae83a1b90f685e39991607751ea78222a19931f55bfcdf6a81cb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.2-develop.34@sha256:34b1945fefc543f0af2017d846f74f200d5dc7c92bc6872f825e01891abf22fb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.2-develop.34@sha256:3a6115f5e293f2f998ea181559ca24db4a885df31fde23ff205164a61e9b34b1` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.2-develop.34.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.2-develop.33

<!-- source-commit: 28264abb1f0bd363f0dd34653fd091452f2f89cf version: 1.0.2-develop.33 -->
Published 2026-12-18. Archive SHA-256 `8eeebab8a0c2f0504a947897c1e2e7436cbae55a896108eddbbb9fdaee503eb9`.

- Change: Give the Staff register its ID type in the chart, so a Staff record gets its Staff ID (#129)
- Source: [Centre-for-Open-Societal-Systems/da-registry@28264abb1f0b](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/28264abb1f0bd363f0dd34653fd091452f2f89cf)
- Changes since 1.0.2-develop.32: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/d17b942eb2a97acffabcc1a1a08ed56563e37cae...28264abb1f0bd363f0dd34653fd091452f2f89cf

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.2-develop.33@sha256:1009e820abdc3c2003174f456c12f932d3488b86f3b8d09ec8f9de120803b250` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.2-develop.33@sha256:dcaa8494ffd1ce9489cb2e9e1b8ea635bdb81e852b0f6a044055156e9781e185` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-develop.33@sha256:6097fc46f98204f2211f47b21a19778df35d7806e33f89351247c2bf3b2d2c37` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-develop.33@sha256:6097fc46f98204f2211f47b21a19778df35d7806e33f89351247c2bf3b2d2c37` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.2-develop.33@sha256:025852607bfa18429110c9d72d9382d2ab6c307435a4d37ee3fb4a301095a261` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.2-develop.33@sha256:898464fa58a3993f312a0ad86953666b5812e0b63ddbf83a600b5099521da4c8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.2-develop.33@sha256:c1a0b057f242fe123993ad932f4105270560be70c4d09da55f3b49486876760d` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.2-develop.33.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.2-develop.32

<!-- source-commit: d17b942eb2a97acffabcc1a1a08ed56563e37cae version: 1.0.2-develop.32 -->
Published 2026-12-16. Archive SHA-256 `8954424634adf3ee150a8f3b6cb81b58b307d470570a8a66ca1f12083bde6a53`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/da-registry@d17b942eb2a9](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/d17b942eb2a97acffabcc1a1a08ed56563e37cae)
- Changes since 1.0.1-develop.31: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2a8d61c40f64315a787df1b7657c08862d256d86...d17b942eb2a97acffabcc1a1a08ed56563e37cae

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.2-develop.32@sha256:cdf9e3bdba6bd5978e223f168a386e7d780c5563faebce822a51a33f7f9565a6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.2-develop.32@sha256:4066c818cf127084f5f259ae54714d9a510f436f0f0a336bb2ec5210a69f028a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-develop.32@sha256:1fe36cd448442edd9b037b4cc78e0c70a63e24e807ca34e4dba6093411603329` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-develop.32@sha256:1fe36cd448442edd9b037b4cc78e0c70a63e24e807ca34e4dba6093411603329` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.2-develop.32@sha256:5362d58bdd4d4528d1d66b062bd90ef289c39fc913f180e408cac053eb8e5a4a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.2-develop.32@sha256:0de7996b6a4e399a3eb89f457da9c23b593cdc05f0a901d0b01e0f12234bcf06` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.2-develop.32@sha256:3e3d49b91a3192785692ae818037618a441faea733db4c949b81f4ebf3f26c79` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.2-develop.32.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.31

<!-- source-commit: 2a8d61c40f64315a787df1b7657c08862d256d86 version: 1.0.1-develop.31 -->
Published 2026-12-16. Archive SHA-256 `c1697f17eb38cddfd7afa95902317fccc852eddd0c6f391869de2ae31a6a00c3`.

- Change: Merge pull request #127 from yash7473/fix/da-import-sheet-and-grandfather-name
- Source: [Centre-for-Open-Societal-Systems/da-registry@2a8d61c40f64](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2a8d61c40f64315a787df1b7657c08862d256d86)
- Changes since 1.0.1-develop.30: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/7646b335bd63aeb5166cde1a9800a672c6daaa4d...2a8d61c40f64315a787df1b7657c08862d256d86

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.31@sha256:0c34adfb6e9dd8c0b0cce4f6dbd82efc8690b6b3a13b475516276d474c7ebb20` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.31@sha256:98eaf3ddfc5b449bcd924ffbae781db4c59eab9150ba1d3d770c42d326426cab` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.31@sha256:93a9f77c8d59fce7d91ae5615e1ba58c2a4413200cb7355c07b492c800f62e08` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.31@sha256:93a9f77c8d59fce7d91ae5615e1ba58c2a4413200cb7355c07b492c800f62e08` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.31@sha256:16632928a95ea85758d5cd3c08583f0a8c6834601878755077b212563b41fc9e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.31@sha256:02c1fbfcc479e6931cf9a334c913709fcd27aa4f34612bbbbdd834d9a7bc7f33` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.31@sha256:6cd8423837a9cc2c311729541422367cdb09c61f753a9a3cff941cea599ddf71` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.31.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.30

<!-- source-commit: 7646b335bd63aeb5166cde1a9800a672c6daaa4d version: 1.0.1-develop.30 -->
Published 2026-12-16. Archive SHA-256 `64e9e03687bf363a5fd8575134e9967ae1ba5d62bb3b435188c0bd3196eaedab`.

- Change: fix(staff-ui): smaller header logo and full OAN wordmark as tab icon (#126)
- Source: [Centre-for-Open-Societal-Systems/da-registry@7646b335bd63](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/7646b335bd63aeb5166cde1a9800a672c6daaa4d)
- Changes since 1.0.1-develop.29: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/a5d677109e41fba85a3f2bced7c77eb1f23d18cb...7646b335bd63aeb5166cde1a9800a672c6daaa4d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.30@sha256:e67b149baae5f20f22ecb5fd057b4f31647e148430666829bdf014061ec3599f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.30@sha256:8f06521705270a070a979ddbd86f0b91331a0e06589ae75a4c1f4c5513825727` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.30@sha256:eaba70443a49c2ec49041e6e5db1030ceefd6d827b417ccd2fc3ddb845563bf7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.30@sha256:eaba70443a49c2ec49041e6e5db1030ceefd6d827b417ccd2fc3ddb845563bf7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.30@sha256:e09dd89f8994da506cd86dca69fb1d129dbc45ed90d96f3516331cdd1bec4be0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.30@sha256:57f9a95ccfe0176396aefd7d7b4b42347533af5491bfbb8b90ba0e0a8ef6f0d2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.30@sha256:d077700ae94a249045c7b74a11e296e6608b76ad67db0d3fe1670bb0437afb8b` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.30.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.29

<!-- source-commit: a5d677109e41fba85a3f2bced7c77eb1f23d18cb version: 1.0.1-develop.29 -->
Published 2026-12-16. Archive SHA-256 `ca880e508d8f257faa0e5e096266b922958d4b5a7a19b5d436390974c575ac6b`.

- Change: Guard extension Python growth in pull requests (#121)
- Source: [Centre-for-Open-Societal-Systems/da-registry@a5d677109e41](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/a5d677109e41fba85a3f2bced7c77eb1f23d18cb)
- Changes since 1.0.1-develop.28: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/282b4a31144194dd33881e735f33c05fd3026a46...a5d677109e41fba85a3f2bced7c77eb1f23d18cb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.29@sha256:a3a4eea47545945ec232a6682f9fd4c91563ec0c561b814e01b24ab16f870553` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.29@sha256:b5e8592c593a001a9d935f6fba4ebba088cf3c81bf3ae9f3b6dec029261c515f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.29@sha256:87c51b5698b4246298c5e252d865ce3390a399d105816a106fa240138166027b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.29@sha256:87c51b5698b4246298c5e252d865ce3390a399d105816a106fa240138166027b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.29@sha256:2abd8952418e47f60290e57c0f8aff33817162c8539fb3925a47c999524e7497` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.29@sha256:f7031074fb5a85c6b2edb8f4ba9a75c789dedc93cd13b3697cecba34587252db` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.29@sha256:ce67c5f200734dc7cb4d69d8292f28a2716a57f3c557d80bd242225012555311` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.29.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.28

<!-- source-commit: 282b4a31144194dd33881e735f33c05fd3026a46 version: 1.0.1-develop.28 -->
Published 2026-12-16. Archive SHA-256 `36bed29addf16dec5b0d95cb91f2a880ebb01213e10d7087ca7f3a32d633234b`.

- Change: Release bot: do not require the workflow on the default branch (#125)
- Source: [Centre-for-Open-Societal-Systems/da-registry@282b4a311441](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/282b4a31144194dd33881e735f33c05fd3026a46)
- Changes since 1.0.1-develop.27: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b514a0752e12a2f183cdcf8d4b5a9e746e5e2831...282b4a31144194dd33881e735f33c05fd3026a46

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.28@sha256:55d9d54f25fc261d6429c5b832ca42bd6b7290488decca00564fb6bee45b92f9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.28@sha256:034036c933359c470f148e503a921e7cc130cdf11a2370d2afc61aeb31f82fdb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.28@sha256:bcfd210303b354c7faec76214c7e17b2fc7a8f17c041b792d2dd3992b0ceddf6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.28@sha256:bcfd210303b354c7faec76214c7e17b2fc7a8f17c041b792d2dd3992b0ceddf6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.28@sha256:52da09f8e44bdf2263422a56256826e5457da968a5b117cfda3adfa92539f9e3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.28@sha256:0f0404387ec37278d0623f56928bb6c24d6aefb508543dc37995451172e34203` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.28@sha256:760895cb82597e476f1b10330454c2b638f561b1cfbc9b6981307b0c2fc03bef` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.28.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.27

<!-- source-commit: b514a0752e12a2f183cdcf8d4b5a9e746e5e2831 version: 1.0.1-develop.27 -->
Published 2026-12-16. Archive SHA-256 `8957eb9f644194d3ec9070efc71e24fffece40e70f4384646f460e5c8f05caa5`.

- Change: Merge pull request #123 from yash7473/feature/da-record-status
- Source: [Centre-for-Open-Societal-Systems/da-registry@b514a0752e12](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b514a0752e12a2f183cdcf8d4b5a9e746e5e2831)
- Changes since 1.0.1-develop.24: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/55fc61583e975d5ff922fe9f2ab9e20fb23a6ac9...b514a0752e12a2f183cdcf8d4b5a9e746e5e2831

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.27@sha256:5d7e69af262e2c9da59dba6561b214801a08a8c7c094e4658ae2fe6a8a8fd71f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.27@sha256:53dfab1fdf0a42fea61492446adc84fd43de4788695712d5d7fac4de3928841e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.27@sha256:79a7a957ad09b601a230e0bffacff2d4014c2d74c4456c4b31884fb7ea241ed8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.27@sha256:79a7a957ad09b601a230e0bffacff2d4014c2d74c4456c4b31884fb7ea241ed8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.27@sha256:8ea2ee4ec1bb76daa5e65857137afff761a0dc8fbe93505e2cc3d7c97995b657` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.27@sha256:48ef3460fc87e5cacfc67d6ba929e0aaa0bac20a6a9224b465955cc46c0e074f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.27@sha256:4004f9c008ea068988c983dc8d15fa4f3d15be434cfa308ae4e43a8e47617ff9` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.27.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.24

<!-- source-commit: 55fc61583e975d5ff922fe9f2ab9e20fb23a6ac9 version: 1.0.1-develop.24 -->
Published 2026-12-15. Archive SHA-256 `5b97de21ba275069e31478bc0af2f1cf170432f64ea7bc6b6b46f3a7686ae333`.

- Change: Merge pull request #122 from yash7473/fix/keycloak-role-name-and-invite
- Source: [Centre-for-Open-Societal-Systems/da-registry@55fc61583e97](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/55fc61583e975d5ff922fe9f2ab9e20fb23a6ac9)
- Changes since 1.0.1-develop.23: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/aaefdae06d443c73b15d04de1fcb81ba0dfa2ea9...55fc61583e975d5ff922fe9f2ab9e20fb23a6ac9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.24@sha256:c08b40192b746119e6a6ba732a24791d5717bcd44026c099246c1dd3e070f8e0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.24@sha256:6a63e5d774f2266156ac31fddad799fbaed58ae5925cfdb0a9832fd05fee12b4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.24@sha256:5140d0e28203da8e9aad01475f384f4374ec4731d8991711801f8ba96fa96b80` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.24@sha256:5140d0e28203da8e9aad01475f384f4374ec4731d8991711801f8ba96fa96b80` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.24@sha256:14f2a54ee53b91c76449a3cb563eda53c23cb719c2e14e39a765a02384967387` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.24@sha256:f8da012557d628e45bb7e55ddde8e87a7bb628bb74db5df5ef499d51ae67a0a5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.24@sha256:b12aa308c551e419968d0ff6934527c49bd1c7ae82ecd43efe6cb387644eed27` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.24.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.23

<!-- source-commit: aaefdae06d443c73b15d04de1fcb81ba0dfa2ea9 version: 1.0.1-develop.23 -->
Published 2026-12-15. Archive SHA-256 `110de2b9f9283fc34d4193cdbd41a89b292fdf181960d0037ee32aa89005dbfa`.

- Change: Localize the DA staff UI page not found (#120)
- Source: [Centre-for-Open-Societal-Systems/da-registry@aaefdae06d44](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/aaefdae06d443c73b15d04de1fcb81ba0dfa2ea9)
- Changes since 1.0.1-develop.22: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/5e0bfd108b22aaa3ec18e113e3d134e3452958fa...aaefdae06d443c73b15d04de1fcb81ba0dfa2ea9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.23@sha256:fc59c297ff1df3df2fd1e51ccd08322d90e38e2dc5b8b416d040e26b5bccff1c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.23@sha256:ab0d34db2ef61f660e5907f691f82e7b4d0067a53630de1a354b5365178e608f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.23@sha256:9c795b99126cf16bd4921e352f9f8f1ac7c2e21883d5bd0f68bf7d5e08c60af7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.23@sha256:9c795b99126cf16bd4921e352f9f8f1ac7c2e21883d5bd0f68bf7d5e08c60af7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.23@sha256:f643204a235ac91a4396da2bb2f944d61afa2c9a5384195ced53d5ab9a8e1d47` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.23@sha256:10e7842c00cff972793180099cb30777698d9e0d83757785ab30b75edb45b341` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.23@sha256:e10487524f44566655f9c097350c8548d4bc12f4604913c0c5b53d2743300bc2` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.23.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.22

<!-- source-commit: 5e0bfd108b22aaa3ec18e113e3d134e3452958fa version: 1.0.1-develop.22 -->
Published 2026-12-15. Archive SHA-256 `8be8685a3b6ca6ed7d0ac58bf4d8104896bb3e7c71b09dc02887df64af3d43a2`.

- Change: Merge pull request #119 from yash7473/fix/keycloak-users-no-stall
- Source: [Centre-for-Open-Societal-Systems/da-registry@5e0bfd108b22](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/5e0bfd108b22aaa3ec18e113e3d134e3452958fa)
- Changes since 1.0.1-develop.20: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/672622d351c01a1ba145d74019266491f2ab6eed...5e0bfd108b22aaa3ec18e113e3d134e3452958fa

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.22@sha256:bfc8d4635fd29564d430a7bd264e8300699e801e5b5f384e8104cbcb6d4b0c48` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.22@sha256:f2291e3517e659f904c1a889b1c995252b78f8da11a35eb29440d267b24bb03c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.22@sha256:08df0f598644493bb2878086945ac28dacb2c36b07fb4fd189c90629fdef5aa8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.22@sha256:08df0f598644493bb2878086945ac28dacb2c36b07fb4fd189c90629fdef5aa8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.22@sha256:baf41af76055a2d05ee0e43b7eac2db3f24922b06ff8fd770714216d8daad5d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.22@sha256:9d1e95a60c79aaf3592ccdb238721f4ea5fdf8afae1a4c9bd4675c53206422a9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.22@sha256:0e426790a01d5046c7b02d81276724cc0ea1e644904a915d2664bfe5e3012a9f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.22.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.20

<!-- source-commit: 672622d351c01a1ba145d74019266491f2ab6eed version: 1.0.1-develop.20 -->
Published 2026-12-15. Archive SHA-256 `b135a5d383f411bc2baf78c008caa68e86060d697a8ce06aa2eebddab77607b3`.

- Change: Offer the bulk upload sample file in the Import from file dialog (#114)
- Source: [Centre-for-Open-Societal-Systems/da-registry@672622d351c0](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/672622d351c01a1ba145d74019266491f2ab6eed)
- Changes since 1.0.1-develop.19: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/06da9c614ada976830fa582e7cec4f5756450ec6...672622d351c01a1ba145d74019266491f2ab6eed

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.20@sha256:76729fd8e95001ebf9ad23d460fe812a7b4e850435faa0dd94fe0d2ab04d065f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.20@sha256:c3c5d8926f52642ef6fc8d36154eee9c4df273ac01e978ace85a63e3683dcbd7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.20@sha256:4685a54d50ef186103a6631bc65856d8a38bcebba7b9c8a82713f06c3c3c2511` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.20@sha256:4685a54d50ef186103a6631bc65856d8a38bcebba7b9c8a82713f06c3c3c2511` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.20@sha256:f3681e545aa786b69dbe8dd369a5c18619c62046974bd1815cb9f8be5591dc65` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.20@sha256:588fc274828a6317c9af75e1c7b7a49dd32882035b924648a8b445be46c994e3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.20@sha256:226393942526b743d39a9370cbf66c0544c24583e046cb71ca3c3dcb9d3cf5e6` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.20.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.19

<!-- source-commit: 06da9c614ada976830fa582e7cec4f5756450ec6 version: 1.0.1-develop.19 -->
Published 2026-12-14. Archive SHA-256 `3bc179f2b2432811fc8985c6a327cc3b87c27f1c885d9750135c450362430490`.

- Change: Release DA to production from main: prod pin, prod-dry-run and prod-deploy, rollback runbook (#112)
- Source: [Centre-for-Open-Societal-Systems/da-registry@06da9c614ada](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/06da9c614ada976830fa582e7cec4f5756450ec6)
- Changes since 1.0.1-develop.18: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b5a6db7ab0f659cb8edb80798965346d7098cb13...06da9c614ada976830fa582e7cec4f5756450ec6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.19@sha256:8b7ff7d063b0829b3a6b635d64b1c23ada8017b13e6ae919b1ca6e521d238d5c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.19@sha256:b46fca3f3d7bef6553d9f3de8ab0c4bdc48ed58c2872f8f176e7f3289d8d82b9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.19@sha256:1c546e4bb14a249fe30270c33a2277166d25eecc7e563926cbf402085b1d4168` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.19@sha256:1c546e4bb14a249fe30270c33a2277166d25eecc7e563926cbf402085b1d4168` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.19@sha256:5b2331750eaa06badcc345f37879222eb43ca1d6e2fef0eaa71028daa3f989d2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.19@sha256:6fdf897b6d67e726dba7b512c4fab573a11a06d4ece3c8af99bf1516a2f834f7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.19@sha256:d266531571b9275adf55942fc1c1d929417056fb0cfb29a6fcf8b6192c9e8e6e` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.19.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.18

<!-- source-commit: b5a6db7ab0f659cb8edb80798965346d7098cb13 version: 1.0.1-develop.18 -->
Published 2026-12-14. Archive SHA-256 `f0789fe07f1ea51663c9c346fc71240be04691b33748bbce9f26d4c026a10704`.

- Change: Approvals as in OpenG2P's reference setup: named users plus admin, two stages (#111)
- Source: [Centre-for-Open-Societal-Systems/da-registry@b5a6db7ab0f6](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b5a6db7ab0f659cb8edb80798965346d7098cb13)
- Changes since 1.0.1-develop.17: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/9c991c79f4161c948734563c4677dba00f120461...b5a6db7ab0f659cb8edb80798965346d7098cb13

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.18@sha256:e0e7c56aceb6a6d33b64bcc4bbb5a5b0978412f0cb7878f99a4e6582205cc583` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.18@sha256:3b254370c88dfced7fa43ca2ef2ac07e4db5c4bc36538a2c4ddaf1327cc329dc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.18@sha256:4aa371142cdfb75b964ef70c48411537df353afae06eb5aad974c677bccd9165` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.18@sha256:4aa371142cdfb75b964ef70c48411537df353afae06eb5aad974c677bccd9165` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.18@sha256:5b93bad17e4c70c7624f475713b9daf38693e183188867d73b510301727bfa10` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.18@sha256:da2bcd4256f8747a206d5eb3465ef62ddec3032fb93f5172f542d6eef5b968a1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.18@sha256:d4a1da9e55e313ca0a62a9b847fe64d1f98fcc641bdc2d5dcdb73b756228a28a` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.18.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.17

<!-- source-commit: 9c991c79f4161c948734563c4677dba00f120461 version: 1.0.1-develop.17 -->
Published 2026-12-14. Archive SHA-256 `51e25c862165503d814bb50d36c61564a4651db17f70af9f27a99006e4776239`.

- Change: Replay the seed and build the images on pull requests, and start the version bump again (#110)
- Source: [Centre-for-Open-Societal-Systems/da-registry@9c991c79f416](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/9c991c79f4161c948734563c4677dba00f120461)
- Changes since 1.0.1-develop.16: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e3526249f843b6b8db8bde205467bd7402a033b4...9c991c79f4161c948734563c4677dba00f120461

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.17@sha256:6719cdd0d53ec31c567abdb29ea4869aab13eef430a39cdfa4979b4c98c7cabb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.17@sha256:87a4445061e528a12f8396e480679ea676bfda81a07879a1b5f5236554320cfa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.17@sha256:e1a0177be9806910d2055b371664798a5c6ba216f63ff72fecd80010d95fc152` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.17@sha256:e1a0177be9806910d2055b371664798a5c6ba216f63ff72fecd80010d95fc152` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.17@sha256:e1e42bf130b57ea8bc8b5bc3b99fbc000559a8914dace4516eb11210183e7590` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.17@sha256:d6bd04370cd7e1c72fe1aa7c0218fd7cf9722654a9c775948af924ebe0b468c2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.17@sha256:c4f199e7a6cc90650ac89f4585a32094edc1527976b64dcf071d1d37309adcb6` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.17.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.16

<!-- source-commit: e3526249f843b6b8db8bde205467bd7402a033b4 version: 1.0.1-develop.16 -->
Published 2026-12-12. Archive SHA-256 `2707a29c40ac190544231ea8419e9417b3a4b1efc8ef9a03c522c3b27e83ec18`.

- Change: Merge pull request #109 from yash7473/fix/date-bounds-crash
- Source: [Centre-for-Open-Societal-Systems/da-registry@e3526249f843](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e3526249f843b6b8db8bde205467bd7402a033b4)
- Changes since 1.0.1-develop.15: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e7b88d7784e56dc3449f4e06a0dff00175702949...e3526249f843b6b8db8bde205467bd7402a033b4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.16@sha256:073dfc87bf81dbc1a3cc33ac2ab2eed3f19c52e1eb9e9dcec99b0f43ba02d748` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.16@sha256:e848e2a78add053296e1f274b99ad619973f47a7d613c62298ffb3b1ba90c515` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.16@sha256:a1e45fdfe31489a1c26d0d1fcefa71f3d2bae40d1d00ddf2dee26d7ec3e0979f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.16@sha256:a1e45fdfe31489a1c26d0d1fcefa71f3d2bae40d1d00ddf2dee26d7ec3e0979f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.16@sha256:e7b2c5ac1c2547b71331b9ead5bde8bfa6fc69b28d74fd76236327bc20ee2263` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.16@sha256:1b478f952e51bb8f32a3f9165096e0ea0db881382b02f9a49b7179e583608bdd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.16@sha256:fe4050012d4c53d5c69d5dbd06f712b10f8c1f0d7b1c4094dfe1862b6726fdbf` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.16.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.15

<!-- source-commit: e7b88d7784e56dc3449f4e06a0dff00175702949 version: 1.0.1-develop.15 -->
Published 2026-12-12. Archive SHA-256 `e1b505da50839b3f7dcb989e852c8d88d8ed9e4f0dc40d4945136ab2f47b47bb`.

- Change: Merge pull request #107 from yash7473/fix/gender-gen1-codes
- Source: [Centre-for-Open-Societal-Systems/da-registry@e7b88d7784e5](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e7b88d7784e56dc3449f4e06a0dff00175702949)
- Changes since 1.0.1-develop.14: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b6a207eb58cb88bbe73f737aeb14f846384d507c...e7b88d7784e56dc3449f4e06a0dff00175702949

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.15@sha256:463e244001183e29b276f3ecbb0d1839b110fbf68a01310e800b05e16850a1a9` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.15@sha256:94902471cb2baaf308e8ecd35857a3e85712e43ef7a00098341d1f0c1590b27b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.15@sha256:5cfe6976ad815ee3a58bb3acc0e3a51ace2ff404190f5ab6770c9c39b4b35c53` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.15@sha256:5cfe6976ad815ee3a58bb3acc0e3a51ace2ff404190f5ab6770c9c39b4b35c53` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.15@sha256:84af577fb76027d94dcd0ac2cc8be75b8f819cd49de7295001f6193ed331be7c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.15@sha256:1357892ec2fa4421c058a8c9e6e176682b26ab4fcaf9418d924da4060161a51c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.15@sha256:31a5791e5cf2f15730370e11843c5ee051e08bf9e6c35a691fcea92f95d13fd7` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.15.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.14

<!-- source-commit: b6a207eb58cb88bbe73f737aeb14f846384d507c version: 1.0.1-develop.14 -->
Published 2026-12-12. Archive SHA-256 `ba70f5365dfb50f236f2671250eae5a27aae7662d5d0536a1d7a156d18cfb73b`.

- Change: Merge pull request #106 from yash7473/fix/da-607-no-country-box
- Source: [Centre-for-Open-Societal-Systems/da-registry@b6a207eb58cb](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b6a207eb58cb88bbe73f737aeb14f846384d507c)
- Changes since 1.0.1-develop.13: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/1c2c64c5dad14bc51bb4060c60177c1883823565...b6a207eb58cb88bbe73f737aeb14f846384d507c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.14@sha256:12f54ee76d271814ad61f4b7a6d7b95551c85266f20fca1f68d5603e58c38d89` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.14@sha256:ac7d2a1196754d0f57806d07772d70d6b36af7231a7a42e0834c9bd90093d08c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.14@sha256:a5e122c9fe75bb36bf77ccef40a3eaec816ca09ab80030b1e5c9c8d6d43ac365` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.14@sha256:a5e122c9fe75bb36bf77ccef40a3eaec816ca09ab80030b1e5c9c8d6d43ac365` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.14@sha256:db437f25e35faf46376a2e320b0d1905b30f65b358f863c73da2bc7b8694d671` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.14@sha256:03af79a974fd0cf55e5558ad8913e0a8ce7578c6d1d1933594c023ba24c1008b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.14@sha256:f3ac00a8c3fff43d90f2fbd205feba68766770a7c09befbb2c4aee9dff88f681` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.14.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.13

<!-- source-commit: 1c2c64c5dad14bc51bb4060c60177c1883823565 version: 1.0.1-develop.13 -->
Published 2026-12-11. Archive SHA-256 `bd3652595c09eb21d9a94335e002c5793ce4f8b43159c8f746e15035a8f17dd4`.

- Change: Merge pull request #105 from yash7473/feat/da-designation-location-reporting
- Source: [Centre-for-Open-Societal-Systems/da-registry@1c2c64c5dad1](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/1c2c64c5dad14bc51bb4060c60177c1883823565)
- Changes since 1.0.1-develop.12: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/15e2f0ecee2a9e8c18659a635373ab756e793b17...1c2c64c5dad14bc51bb4060c60177c1883823565

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.13@sha256:2e67b135f9826db711b8a2e1ca23897702a4c52be0d51850bf4db94ad0e356f1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.13@sha256:e97a1042e583c4ebf3116f3f30e601c504fa1eb86c1d8a4949356db36ccf03e3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.13@sha256:36dab80ef054f5d07469fd547c69b8bf226cd499d7c1f244890404e44016bd12` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.13@sha256:36dab80ef054f5d07469fd547c69b8bf226cd499d7c1f244890404e44016bd12` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.13@sha256:5e1f8f87d538fb210ac5c69ce81eda84b19bda98f87eb59372da4901d087182d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.13@sha256:3d5decfc5e858adbffad033e4f800de8dc30256f9582c5654edbaafe1eec0ae1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.13@sha256:d038f26dfb3f79754b7f952cdf553ac7c00d8d0585d0d5cbc6764e45814eb87f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.13.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.12

<!-- source-commit: 15e2f0ecee2a9e8c18659a635373ab756e793b17 version: 1.0.1-develop.12 -->
Published 2026-12-10. Archive SHA-256 `93d48283c8e76c5ecf4b22dcf806d44fc5ae05b1e9f2a7ec907306591379c41f`.

- Change: Merge pull request #104 from yash7473/feat/contact-uniqueness
- Source: [Centre-for-Open-Societal-Systems/da-registry@15e2f0ecee2a](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/15e2f0ecee2a9e8c18659a635373ab756e793b17)
- Changes since 1.0.1-develop.11: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/3547cf2a1199886ffa5e961d41b6371e8d931295...15e2f0ecee2a9e8c18659a635373ab756e793b17

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.12@sha256:3c172d10a895fae81257086ab756e99459fee239027d911ddb0e738216987048` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.12@sha256:7e30344059999cb5d1f3245b8dc15c0cfd8b39ec0b7730492ff22dcf46f9541e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.12@sha256:accae7494b21b1b5e142ff94756f57991056caec496501222008b28befb7807e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.12@sha256:accae7494b21b1b5e142ff94756f57991056caec496501222008b28befb7807e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.12@sha256:b5a201b4a80f3facbc2e2ea2e6c0b78eefdc53ad2096352209faa8c79eec7eb8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.12@sha256:564f852a07d4afdefc9ad39967ab537064ce9d3ef8608e88b5d62379b6c35144` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.12@sha256:9512cd130e46d4a61e08a2c05574c1e55868714de726cf091773d2df9d3557a5` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.12.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.11

<!-- source-commit: 3547cf2a1199886ffa5e961d41b6371e8d931295 version: 1.0.1-develop.11 -->
Published 2026-12-10. Archive SHA-256 `169c259367bd02c96075031474bfaf646cbbe3a84e91f9226231857b2e3f1f06`.

- Change: Merge pull request #103 from yash7473/fix/da-form-validation-bugs
- Source: [Centre-for-Open-Societal-Systems/da-registry@3547cf2a1199](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/3547cf2a1199886ffa5e961d41b6371e8d931295)
- Changes since 1.0.1-develop.10: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/23a0d4edb11eecba65f4ff2e528305790367933b...3547cf2a1199886ffa5e961d41b6371e8d931295

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.11@sha256:513f18c1405d2cfca72e0786444212c6d9a7cdc3cbd6f95972169e7acb318721` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.11@sha256:a023a9d323468e2eb8425d6bceeee1b7e737c2e8071ee01690e4e783124cc12c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.11@sha256:628df40040185f698093d82723f1199978fed9c6ca56ba7526bfcc65d7a478d0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.11@sha256:628df40040185f698093d82723f1199978fed9c6ca56ba7526bfcc65d7a478d0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.11@sha256:bbc37ba7f5770ba9d304dde58db12715685868e54b1c50107ac480256056dfd4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.11@sha256:11896e6b216b2bf0b1b97f17a89453bede4cce165cb3d4150e246298750c3aad` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.11@sha256:7a44511949c09aadddab16c4067711c9beaf18014a696ea09c153453f9da8597` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.11.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.10

<!-- source-commit: 23a0d4edb11eecba65f4ff2e528305790367933b version: 1.0.1-develop.10 -->
Published 2026-12-10. Archive SHA-256 `4b4a54976e7dafa501d4509dc8df4df137211238bd0d62d54ba461115d202b53`.

- Change: Merge pull request #101 from yash7473/fix/da-import-log-no-fayda
- Source: [Centre-for-Open-Societal-Systems/da-registry@23a0d4edb11e](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/23a0d4edb11eecba65f4ff2e528305790367933b)
- Changes since 1.0.1-develop.9: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/33e2c7b2a8324238aee06b813a3f0cafa27fc507...23a0d4edb11eecba65f4ff2e528305790367933b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.10@sha256:8b57b2e1f52de734f521da66ba463d7ef4fe12073d2effd68e25d71c8183ad26` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.10@sha256:f4542fdc35918054ac876977b4ac0eea507e0e1bb207cb022f17cb9ca5328281` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.10@sha256:526dcc46ed21dadc1d7b591e1d12004ae83f8a3e92ea5e2c947104fa252172f8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.10@sha256:526dcc46ed21dadc1d7b591e1d12004ae83f8a3e92ea5e2c947104fa252172f8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.10@sha256:9cc76a0702081ac7c9caf44e0c142d66863d77057d03d250e14b43227da6121a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.10@sha256:862b5d131aea9785e3944f2967034bd99c10c36df96d842d89e557e0a13f3f49` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.10@sha256:17725723b435d620d4bb4fd521379d2811b1046cc7315b23c66aa0f5b2fe71e5` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.10.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.9

<!-- source-commit: 33e2c7b2a8324238aee06b813a3f0cafa27fc507 version: 1.0.1-develop.9 -->
Published 2026-12-10. Archive SHA-256 `e63a5a9441f1ecf7d8bc029534afe1aac020ccac5c245e0481421a56b059257e`.

- Change: Merge pull request #100 from yash7473/fix/staff-work-location-layout
- Source: [Centre-for-Open-Societal-Systems/da-registry@33e2c7b2a832](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/33e2c7b2a8324238aee06b813a3f0cafa27fc507)
- Changes since 1.0.1-develop.8: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/97f15ea4f939039f0d09100aa81c1a46ac511f5d...33e2c7b2a8324238aee06b813a3f0cafa27fc507

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.9@sha256:16c32a2ddf4d196bcd9394dfe3e0ac57e4a1b40bc55a3fc4db5187cf1225aa3e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.9@sha256:5abfd7fdf9a182118509deb8e823eb719bd8d77eef2b2342a181d2e38037ff70` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.9@sha256:27beaced7f39387aa5bbe3b2e5582bb9757f5ee447da104e5a2e6ee444ad3f41` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.9@sha256:27beaced7f39387aa5bbe3b2e5582bb9757f5ee447da104e5a2e6ee444ad3f41` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.9@sha256:c6555879605310238deb7629ad25e50104040b64432cf0630bc46aeb8916242d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.9@sha256:9c0432542697cb6411702a1bdd46c72fbfc842950245752d6bb22ab46a835687` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.9@sha256:264efa9dc49ce8e52b59f61af851afe731804b22e9ba947b879511599ee76061` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.9.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.8

<!-- source-commit: 97f15ea4f939039f0d09100aa81c1a46ac511f5d version: 1.0.1-develop.8 -->
Published 2026-12-10. Archive SHA-256 `1d9480c3f0b5a582a03838fb3d5e5ecf47f09ba0862dbaeb5cc4894f4bb95d89`.

- Change: Staff register beside the DA register; "Position" reads "Designation" (#92)
- Source: [Centre-for-Open-Societal-Systems/da-registry@97f15ea4f939](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/97f15ea4f939039f0d09100aa81c1a46ac511f5d)
- Changes since 1.0.1-develop.7: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/94f5b473d7fc5845d55228ba982c2114740cae72...97f15ea4f939039f0d09100aa81c1a46ac511f5d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.8@sha256:e1594fed56df571f92eb50c67d95bedf5d735f5ae22856a5912724af0897f676` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.8@sha256:5714ed74ea68ff18a539f616177692e2db6d041b596cc24e0e74266c140f0ad7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.8@sha256:0a5b13524444ab9620c4ed2377bfd61928e0e73807944970575cdade7e4972ae` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.8@sha256:0a5b13524444ab9620c4ed2377bfd61928e0e73807944970575cdade7e4972ae` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.8@sha256:e6a2a4eb19d543a3e4605efecd1623186d8d599b39b6ec7971b4f583413cade5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.8@sha256:c8c06a685b78c21f5ef976e269c5f1727f6e732d5a2e27a1833131771871659a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.8@sha256:ec4f1c28c3f3fc51e40d1e34a9adb17b7dc8baf2b57f0f5b7694e98e12cc7493` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.8.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.7

<!-- source-commit: 94f5b473d7fc5845d55228ba982c2114740cae72 version: 1.0.1-develop.7 -->
Published 2026-12-08. Archive SHA-256 `939a8db6e14a477a0a6302e670296c87fe09481ddff36d38fba30d512e63d47a`.

- Change: Remove unused schema_compat, pin local Keycloak, tighten extension metadata (#98)
- Source: [Centre-for-Open-Societal-Systems/da-registry@94f5b473d7fc](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/94f5b473d7fc5845d55228ba982c2114740cae72)
- Changes since 1.0.1-develop.6: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/c7ed73bc789fd71e19059a8318b2e9340aaa3848...94f5b473d7fc5845d55228ba982c2114740cae72

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.7@sha256:358e93ce95d13060f84b2d54ae8176b1d16c04dcf0e834ec3662d214b9a2ac75` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.7@sha256:aaac10040bd34285d3d3b6ac7b62adf9f75c8dc3438173cefbf0ef98c2269f87` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.7@sha256:e3a18cfdac518b6b4ff6a18c3b6e28c58124b6cea551d549f409ab8223b3b5f3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.7@sha256:e3a18cfdac518b6b4ff6a18c3b6e28c58124b6cea551d549f409ab8223b3b5f3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.7@sha256:b8f7a28ca2fa322ae94606461dc81b0b294b4233ce2d0b3accf9f4f44a5e3ffa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.7@sha256:1a6f024da0f429a3663bd88332d2cb5071e33438b8cb12ac72100ccc49f04b54` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.7@sha256:e9d0bd65d72f675a934137b20e2433e9a124abfa3a8e2a0524084bc99fbc696f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.7.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.6

<!-- source-commit: c7ed73bc789fd71e19059a8318b2e9340aaa3848 version: 1.0.1-develop.6 -->
Published 2026-12-06. Archive SHA-256 `673cdecb85eef796a373837af9e08340595083d8ad6e9c38845359b8928e5dba`.

- Change: Merge pull request #95 from asmitonweb/docs/delivery-standard
- Source: [Centre-for-Open-Societal-Systems/da-registry@c7ed73bc789f](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/c7ed73bc789fd71e19059a8318b2e9340aaa3848)
- Changes since 1.0.1-develop.5: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b4c3aaeefd308b36c6e8bbb3c1705d2d4620a986...c7ed73bc789fd71e19059a8318b2e9340aaa3848

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.6@sha256:da7e56c9e475b6b4a8d65e94b96cd4a20a74536a69509e55624bef9974a346a8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.6@sha256:00466cf0e6ebf465b69a9864be86555acf163a05cebde77d5c7881c9c527f306` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.6@sha256:85900b679cd8142df6928ad17cb28fb188f857208d530e3c4501cedd92979269` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.6@sha256:85900b679cd8142df6928ad17cb28fb188f857208d530e3c4501cedd92979269` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.6@sha256:034a619828a1a04e6c3d14105b1936e7eaf246ffd4c228eabde968ea4220677c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.6@sha256:d1ceba403deeaa9f56bfb228e7691764e770558554d30b4a2fdfae9c16790d37` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.6@sha256:cbd9cb140b40cd331153edd599ec25740f9f141fb22fd64087588667bf7d893d` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.6.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.5

<!-- source-commit: b4c3aaeefd308b36c6e8bbb3c1705d2d4620a986 version: 1.0.1-develop.5 -->
Published 2026-12-06. Archive SHA-256 `7360ffc4b556a5ccde01e5ccce593fe67c513067c18d4547a1340bd95c09534f`.

- Change: Merge pull request #94 from asmitonweb/ci/G2R-602-release-version-bot
- Source: [Centre-for-Open-Societal-Systems/da-registry@b4c3aaeefd30](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b4c3aaeefd308b36c6e8bbb3c1705d2d4620a986)
- Changes since 1.0.1-develop.4: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/edacb8f8f3dddbd46978cdc1a8c5291f9d5c6d03...b4c3aaeefd308b36c6e8bbb3c1705d2d4620a986

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.5@sha256:b0d6e0c7705acb0d79ef231c94306bfc394cdb8ed3e7a7771edc96b7a7821e70` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.5@sha256:a7f5c0a905897642dc7f6331f2487895adf862549255a17ba3997873999127b5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.5@sha256:80c3a8118102483b34038e84e9dcca9d1145afd533904b8f49cc59ef0b024b13` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.5@sha256:80c3a8118102483b34038e84e9dcca9d1145afd533904b8f49cc59ef0b024b13` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.5@sha256:6a22ab5b2c7e5f799b53ee1cee94382fd0634393fc474582960b18774d659813` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.5@sha256:0efcba447780e2bb4b9ca5b05b0e35b7a537a1c4a4510e038f627d9ad59b6817` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.5@sha256:75e19f2f8fd90bec947791990344118395efd2841c93402e869d83bbc3635547` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.5.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.4

<!-- source-commit: edacb8f8f3dddbd46978cdc1a8c5291f9d5c6d03 version: 1.0.1-develop.4 -->
Published 2026-12-04. Archive SHA-256 `6b1dfc4fee9bc9166559817c467aecf4dbdaa84066c013d279244408ed9ff9de`.

- Change: Merge pull request #93 from yash7473/feat/keycloak-set-password-email
- Source: [Centre-for-Open-Societal-Systems/da-registry@edacb8f8f3dd](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/edacb8f8f3dddbd46978cdc1a8c5291f9d5c6d03)
- Changes since 1.0.1-develop.3: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/16794c901ad503bf476425ddfbcf188f3b56c0b8...edacb8f8f3dddbd46978cdc1a8c5291f9d5c6d03

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.4@sha256:f4d70da19e72f1f273f446d09a5917d30c036d9bbb4da5f40cb52f21fbbf6df5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.4@sha256:a9cdd2b5e442ab9bc8d8f54f7481be5fec90dd0dec977c118d09d7727af40445` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.4@sha256:5511ee2cfd78b56e9478e00ab8712465dccec269f744954b76b79bee6223468b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.4@sha256:5511ee2cfd78b56e9478e00ab8712465dccec269f744954b76b79bee6223468b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.4@sha256:e1a04321052419b2ea1ffbc86411a8441d10dc905eac82520efb7d414a1cedcc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.4@sha256:e03fa4aa37d4c14d790e4390d9968e15c150ca84d526d3cb45e5b8d0760bc17a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.4@sha256:cc59444e56967ec58f0bd7ead1dbf4180625a920adf9455be7b9799c65bc4906` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.4.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.3

<!-- source-commit: 16794c901ad503bf476425ddfbcf188f3b56c0b8 version: 1.0.1-develop.3 -->
Published 2026-11-27. Archive SHA-256 `067ed093c89b81dec8557e773587e78382466b79f56f1e1be44b87a4f9ac3bae`.

- Change: Merge pull request #90 from yash7473/feat/executive-officer-zone-location
- Source: [Centre-for-Open-Societal-Systems/da-registry@16794c901ad5](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/16794c901ad503bf476425ddfbcf188f3b56c0b8)
- Changes since 1.0.1-develop.1: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/1a734e4933ba08813cfbe1b9abd5dcde7558ec38...16794c901ad503bf476425ddfbcf188f3b56c0b8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.3@sha256:5403fc3204da83a0aa9f56d8c866294393806a946bea7fc01c50d6ca6dd8d5c5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.3@sha256:9697168ccc4340e0e5010f3e7f3f4c79f6c5fab335c37e3d1d47d90efab5f4d1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.3@sha256:22d37312040171a6ef80a55ac5033741d9047ab011b91b4aaaeaa846165fad22` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.3@sha256:22d37312040171a6ef80a55ac5033741d9047ab011b91b4aaaeaa846165fad22` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.3@sha256:cbf3d3baf7db58486e19c5098847430a2c7edafdb40e632b3e1283af559a8bbd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.3@sha256:4291a3226147f6a379e7a669c2fb67c3420773aa9077b6b1da415f3013472da2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.3@sha256:1cc4debd5eac6164f23fda4a44cbdcb6753b61ce0daaf48caea3f1d2e3ee5841` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.3.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.1-develop.1

<!-- source-commit: 1a734e4933ba08813cfbe1b9abd5dcde7558ec38 version: 1.0.1-develop.1 -->
Published 2026-11-27. Archive SHA-256 `bbc0aa4fbe38804036eeba0667c3fa941d02b3d4cbcb61d15681b5bf1a11d2d6`.

- Change: chore: bump version before the recreated Jenkins job (#89)
- Source: [Centre-for-Open-Societal-Systems/da-registry@1a734e4933ba](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/1a734e4933ba08813cfbe1b9abd5dcde7558ec38)
- Changes since 1.0.0-develop.92: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/929b7fedb1d3dda14a26f55faf0618ca168046e1...1a734e4933ba08813cfbe1b9abd5dcde7558ec38

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-develop.1@sha256:1da11a4c4d90eb70c223d3879680eb5c3245172a6d4ad5006906b0343750a8d6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-develop.1@sha256:07c2ef6c715c2d01741393e5311ae830eba225827d35d02cef08bd4284537c6f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.1@sha256:a823ead92407ef26cbbe2310073253fad458c72e1cd84d3d438589fc42e4367b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-develop.1@sha256:a823ead92407ef26cbbe2310073253fad458c72e1cd84d3d438589fc42e4367b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-develop.1@sha256:a1fe2362e5adbff41e15ad0e410b3fffd8b27ae41e18790d0d0c9f1b7f788f7e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-develop.1@sha256:53a5fdb3cf27528c5fb4db6e1c6d48d52f35f8e5e0a67a616d478f12bff880db` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-develop.1@sha256:990aef48dd45c5e66eb88dc4b9b5bbc0de5c35f420007ae4eb637b6749a1020d` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.1-develop.1.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.92

<!-- source-commit: 929b7fedb1d3dda14a26f55faf0618ca168046e1 version: 1.0.0-develop.92 -->
Published 2026-11-25. Archive SHA-256 `40fc1f3fcec4f9c42f4e25fef145db3d542a3c4aa27e57ccd6e72198a04602ac`.

- Change: Merge pull request #88 from simretyibeltal-commits/docs/deployment-release-changelog
- Source: [Centre-for-Open-Societal-Systems/da-registry@929b7fedb1d3](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/929b7fedb1d3dda14a26f55faf0618ca168046e1)
- Changes since 1.0.0-develop.91: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/490f2e20f673b533579bb83e9546093840ecf601...929b7fedb1d3dda14a26f55faf0618ca168046e1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.92@sha256:2187e93345e075d61dde58c5dfd54f1206c42d98debdf7c2cc599fcfcef54cb0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.92@sha256:c43df5503395be307dd3831383c719c838345fbbbea38424010a9d390eb67676` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.92@sha256:2e3e6634269c0a2ddda51c2205c80b1d58788810ca20cf42e4f40223b6b67bd6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.92@sha256:2e3e6634269c0a2ddda51c2205c80b1d58788810ca20cf42e4f40223b6b67bd6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.92@sha256:97a7df01a949877f684f15fdda35d2802a8f7578e26e9d91d33ef486a752aa13` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.92@sha256:b7e7de0bc1c2c50473ec01526280677319ee6e031211d52653b61154c600524e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.92@sha256:4669bf3ff92a8712265c6ccdcb3060f305332219e11217ab55ad61ac50195ecb` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.92.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.91

<!-- source-commit: 490f2e20f673b533579bb83e9546093840ecf601 version: 1.0.0-develop.91 -->
Published 2026-11-25. Archive SHA-256 `7d83e3fbb2b0a014be3c05630b2e8b7e015c5d0d7927f1cc3caf9f747421e89d`.

- Change: Merge pull request #87 from simretyibeltal-commits/ci/coverage-and-lint
- Source: [Centre-for-Open-Societal-Systems/da-registry@490f2e20f673](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/490f2e20f673b533579bb83e9546093840ecf601)
- Changes since 1.0.0-develop.90: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/4db8e7dafe9811be74020f2d9dada319e14615f7...490f2e20f673b533579bb83e9546093840ecf601

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.91@sha256:b3b83aa8799f44e43ff64d36d6e0e7a2eadb8965042319433169c485e3505041` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.91@sha256:1bab2b5b0abbceb88f5fb97e6d517d4eb411dcc7576773d438597f95495e8fc0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.91@sha256:cc4780b494d85b7115253ed8a1caa17c08e6244d5a0608fe517ae7336a9d6d7e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.91@sha256:cc4780b494d85b7115253ed8a1caa17c08e6244d5a0608fe517ae7336a9d6d7e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.91@sha256:d71e4b372951252c2156cde7266e1c8905e3ae6dc440aed915dedadb45f60ca3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.91@sha256:5a873773797bd04c5156e1e384c003857e15534f4d0ddbd7e798a1f8f20995a0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.91@sha256:c8317867cd19b989b8b7281d5b07f30c2395a4e7ade52e191a942119f815bac8` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.91.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.90

<!-- source-commit: 4db8e7dafe9811be74020f2d9dada319e14615f7 version: 1.0.0-develop.90 -->
Published 2026-11-25. Archive SHA-256 `6aec7d2e7a62eced67d5c5f37ca25b676f0631cfeae7ed725d6b7cf4a0cde701`.

- Change: Merge pull request #86 from simretyibeltal-commits/test/guard-tests
- Source: [Centre-for-Open-Societal-Systems/da-registry@4db8e7dafe98](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/4db8e7dafe9811be74020f2d9dada319e14615f7)
- Changes since 1.0.0-develop.89: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/41a30cd0157ab60be8ba43e39a91ed2a6a78d2ad...4db8e7dafe9811be74020f2d9dada319e14615f7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.90@sha256:b8807112c65640ade3ee24b1dcb805eb99456e586d49da30a9020945579026cf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.90@sha256:9f351004d4799161652881659c41fbce4b1158817ce5f408a6661f1748bad05c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.90@sha256:888adb79a556983fd699bde31dd6cf523a1b220df44fd54fe449fa6a15e49ace` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.90@sha256:888adb79a556983fd699bde31dd6cf523a1b220df44fd54fe449fa6a15e49ace` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.90@sha256:fbc0187d85ea8b87666405fb084868308faf9a0068019dff9b4bf2862505eb5a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.90@sha256:ee4ed4037a61a6e0276a81279afbf8809f2883947e98198049feb30575b0d37f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.90@sha256:3994a5a61bbf20c6fa2189cd9d819b09e0d352516b2f3cb1723e1a39dbf6e38d` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.90.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.89

<!-- source-commit: 41a30cd0157ab60be8ba43e39a91ed2a6a78d2ad version: 1.0.0-develop.89 -->
Published 2026-11-25. Archive SHA-256 `2a8683ee506a79d7cdd2233ea03af41f85f6065bcbd2e74b142a151e24e8141b`.

- Change: Merge pull request #85 from simretyibeltal-commits/ci/validate-runs-all-tests
- Source: [Centre-for-Open-Societal-Systems/da-registry@41a30cd0157a](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/41a30cd0157ab60be8ba43e39a91ed2a6a78d2ad)
- Changes since 1.0.0-develop.88: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/91c10fcf21b7bcfe0b930c1a8d393b2afd2542c8...41a30cd0157ab60be8ba43e39a91ed2a6a78d2ad

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.89@sha256:ffd341cb07a46fc241a89d41d99723a2de0cc8a56788e9756d4efc29ddf58272` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.89@sha256:16b1aad7eba9fb4279e968b47fc6c80c1c0d7b66a0a1686c7f6714dc4a3d6c1f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.89@sha256:a26f33438cae82f423c674fe8a891041d6c0eaeb1752cfb7d95aab01c75bd8d4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.89@sha256:a26f33438cae82f423c674fe8a891041d6c0eaeb1752cfb7d95aab01c75bd8d4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.89@sha256:5743a95df07f6df4c6e85ebc7104cbfa114a00003bf2792f54cae366a9b0feac` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.89@sha256:6abf55e84752bb135efa36548f00ce080964b4ca0070f83a411797b984ee6d36` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.89@sha256:c8f0e81b490e82f5e5b2bca735ec4fdc1f6d343456a4379ac1e5b4cfd898d6d2` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.89.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.88

<!-- source-commit: 91c10fcf21b7bcfe0b930c1a8d393b2afd2542c8 version: 1.0.0-develop.88 -->
Published 2026-11-24. Archive SHA-256 `2837a87a339ba4d48b3b1484f787c95b936a386f27e25ddfc198636667e26bdd`.

- Change: DA dev: object links for the Garage host, staff UI image CSP checked on every deploy (G2R-614) (#84)
- Source: [Centre-for-Open-Societal-Systems/da-registry@91c10fcf21b7](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/91c10fcf21b7bcfe0b930c1a8d393b2afd2542c8)
- Changes since 1.0.0-develop.87: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/6fba7b111ff9cd7c2805906ce00ca65c8cd63385...91c10fcf21b7bcfe0b930c1a8d393b2afd2542c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.88@sha256:11819cc0e2d132a29a71394e8122dcc24062f5a75a0355862af67b37d5e1eb89` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.88@sha256:e2f3d3a90cdef331fc44f5789b70b9fa8652d8a2a9e43d7c0152a0b084a915c6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.88@sha256:5aa586d02b7362e412fccf47d85fb79eb7b6afeb4f04693c4dca56ff0050b7f5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.88@sha256:5aa586d02b7362e412fccf47d85fb79eb7b6afeb4f04693c4dca56ff0050b7f5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.88@sha256:69da69f50b5174bb9a3774003db4e2ffcc6c7abb33e457580cfbb42210c91772` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.88@sha256:7b1bf36da96f7ef6b263ce74345ae84acae091780820386fafbee1106476f269` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.88@sha256:bb01666fba0c991b0055d4cc7218d786dd1db4d6ad953b538181c652474e10a7` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.88.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.87

<!-- source-commit: 6fba7b111ff9cd7c2805906ce00ca65c8cd63385 version: 1.0.0-develop.87 -->
Published 2026-11-20. Archive SHA-256 `8ce4beb8723f60487b393daa3b66ca84197bbe58ef997cfa407b552bca0dba47`.

- Change: DA intake: a required field the form leaves out is refused on Next (#83)
- Source: [Centre-for-Open-Societal-Systems/da-registry@6fba7b111ff9](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/6fba7b111ff9cd7c2805906ce00ca65c8cd63385)
- Changes since 1.0.0-develop.86: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/c161f2db1699c3656d017e57eae2e8594e072866...6fba7b111ff9cd7c2805906ce00ca65c8cd63385

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.87@sha256:2c36c9a5b68e00313840a723b03c90dfecfa67d03c86da1d7db8f0b63ebd04b2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.87@sha256:dd929f6b3312d06d2c73e732cde679014b6b43cd115710cd5821fe5faa31dcbe` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.87@sha256:1d5bb73fb0db2f71affd778c0ffc185f8d7f06418b7e861d6a57841864bdb073` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.87@sha256:1d5bb73fb0db2f71affd778c0ffc185f8d7f06418b7e861d6a57841864bdb073` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.87@sha256:927fc50fdfdf23b68a88ee90a485af26dd74e74260e00af50d7f3c7729f08847` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.87@sha256:c0f44a715e73208223d94371faa33472deb619c8b9bc8a559dd5c1bb1d35a66e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.87@sha256:b0ce9c31dbc0b3c552bc16b2dfac22c20a8987bc655b3edab4c91c30b1298f66` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.87.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 1.0.0-develop.86

<!-- source-commit: c161f2db1699c3656d017e57eae2e8594e072866 version: 1.0.0-develop.86 -->
Published 2026-11-20. Archive SHA-256 `f5356cc047e6f8af1b48260236c1956777a49125b94f21403e97ceb853a0a153`.

- Change: Name and version DA images from init.yaml; every eoan repository immutable (#82)
- Source: [Centre-for-Open-Societal-Systems/da-registry@c161f2db1699](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/c161f2db1699c3656d017e57eae2e8594e072866)
- Changes since 0.0.0-develop.131: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/81651c21e3478f23c07cc83e1e33eaef5a71a747...c161f2db1699c3656d017e57eae2e8594e072866

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.0-develop.86@sha256:a9f001bda5bd8afe75f49f1fc0bff0d9359b102e659b2580414075ac649495c5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.0-develop.86@sha256:f2479e7872946f78927aadf567556229a913f16388f2542a418f65f7ce59590a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.86@sha256:f9be561302a2fe753febe00f599300f4f8502b75edf91f7ddf019c75e122097c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.0-develop.86@sha256:f9be561302a2fe753febe00f599300f4f8502b75edf91f7ddf019c75e122097c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.0-develop.86@sha256:d8b296867021df9d927c1b97f5e715ee34b82815d939b0152d1c80e0d6d5d7ab` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.86@sha256:b9235cec3bbb36f702a95603d16ea925fbbb4163bd4d8ee21fae2e4adbbec2e5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.86@sha256:f3e97fb4072d1d4f2374bec4006c62e4b8e602bbeed7f8460494d72103e5705f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-1.0.0-develop.86.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.131

<!-- source-commit: 81651c21e3478f23c07cc83e1e33eaef5a71a747 version: 0.0.0-develop.131 -->
Published 2026-11-19. Archive SHA-256 `2778c23a16650a30accbf3a5a8eda80c0d40c49f0d69039e571c1fbbd96d722c`.

- Change: Reporting views for the DA register: da_rpt_da and da_rpt_da_qualification (#81)
- Source: [Centre-for-Open-Societal-Systems/da-registry@81651c21e347](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/81651c21e3478f23c07cc83e1e33eaef5a71a747)
- Changes since 0.0.0-develop.130: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/0d6c6a29fcabe84bd03da8286f3490c59e7684d3...81651c21e3478f23c07cc83e1e33eaef5a71a747

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:81651c21e347@sha256:b0ebd9859dbf260a7d6a9a2b3772c208464ff1fa4690d4174579bc42b5378375` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:81651c21e347@sha256:e472496113e23f170e03536537831036732f2fa18f2e2eab83e4494936a6bea0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:81651c21e347@sha256:cb16286df40b92c8caa917bdf2f6b28f928ffd7b9adeb2157c83264f95a80715` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:81651c21e347@sha256:cb16286df40b92c8caa917bdf2f6b28f928ffd7b9adeb2157c83264f95a80715` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:81651c21e347@sha256:0c0c92a6b616925127e5c329debf3d790c8e4578e1d3a6f7299796c332b8743d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/sanity-tests:81651c21e347@sha256:2e1794d1ceaa579310d8ef2fcfcc66d18b7d8bd817ea8e47ce3970bac5eb9487` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:81651c21e347@sha256:4907bc45e1216721ce296bfe92dd1eba7ae70b4aefa8fa4c59679c2774be2d49` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.131.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.130

<!-- source-commit: 0d6c6a29fcabe84bd03da8286f3490c59e7684d3 version: 0.0.0-develop.130 -->
Published 2026-11-19. Archive SHA-256 `28fc32ef1bd822b487f3f9181ff01305f89f6d933241718c0b8c456b2ce15394`.

- Change: Pipeline wiring test: the Checks green stage comes before the deploy (#80)
- Source: [Centre-for-Open-Societal-Systems/da-registry@0d6c6a29fcab](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/0d6c6a29fcabe84bd03da8286f3490c59e7684d3)
- Changes since 0.0.0-develop.126: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/1ab7e247d74aa96be317d41f61667547db9fbb73...0d6c6a29fcabe84bd03da8286f3490c59e7684d3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:0d6c6a29fcab@sha256:1a8e401dff4a82f831863da975e01cc9edae94bf4a6281025a681559f5d930de` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:0d6c6a29fcab@sha256:83db8fbcd41188902d7ec7a827730c5c9746cff11f7212a10832c653750aa32d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:0d6c6a29fcab@sha256:356b4c482590f03f3523ab550f3e62126fb0691e119fa13a74af6b35e6610a44` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:0d6c6a29fcab@sha256:356b4c482590f03f3523ab550f3e62126fb0691e119fa13a74af6b35e6610a44` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:0d6c6a29fcab@sha256:131f22a87fa85a1c08f392ccaffb3c5b7c696dbbbc37c8e35d515e8d7fd983ec` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/sanity-tests:0d6c6a29fcab@sha256:96d8b2410621d973727b3f354af7ccaf863a82e5b06cd1666ff407da58941eee` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:0d6c6a29fcab@sha256:fbcddef0f82018d59990a096628ef599c9eebf6346d6a5026aaed98c7a363cec` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.130.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.126

<!-- source-commit: 1ab7e247d74aa96be317d41f61667547db9fbb73 version: 0.0.0-develop.126 -->
Published 2026-11-18. Archive SHA-256 `e56eea54acacac13b21ba64d56584e049c1a03acfea171276c796f54b8ff16f4`.

- Change: Merge pull request #78 from yash7473/feat/da-reports-to-marital
- Source: [Centre-for-Open-Societal-Systems/da-registry@1ab7e247d74a](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/1ab7e247d74aa96be317d41f61667547db9fbb73)
- Changes since 0.0.0-develop.123: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/d291007fcb7c32eb9ed536399705045916b40f4e...1ab7e247d74aa96be317d41f61667547db9fbb73

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1ab7e247d74a@sha256:0fbd5abac8a4e457294202f44dbd427ede53105a32d8e30af3bdf86ff1d530d0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1ab7e247d74a@sha256:70df12e3ab773d53bae01a83dfde2e999694481fe13aae2883b9d20f4d411dc2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1ab7e247d74a@sha256:f676a92a5baac2db7030bedc381596740be978aa3bf9356dc09626054d23fa96` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1ab7e247d74a@sha256:f676a92a5baac2db7030bedc381596740be978aa3bf9356dc09626054d23fa96` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1ab7e247d74a@sha256:bb4d4020cb5a5dd6988c9de531ad46011cf04bb73efcb2dd82dff391d0dad361` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1ab7e247d74a@sha256:ed8e82066e1e62df59601d28a3ac2cb58ce5514d12d9cdfcb2dc226f99e22c54` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.126.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.123

<!-- source-commit: d291007fcb7c32eb9ed536399705045916b40f4e version: 0.0.0-develop.123 -->
Published 2026-11-18. Archive SHA-256 `f94bdc0443bfba8d7bf4fddbb43121a03777030537f1eed88b85b2e5e592c91e`.

- Change: Merge pull request #77 from yash7473/feat/da-professional-details
- Source: [Centre-for-Open-Societal-Systems/da-registry@d291007fcb7c](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/d291007fcb7c32eb9ed536399705045916b40f4e)
- Changes since 0.0.0-develop.119: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/3ed1d9ed8d494c14b6370e3c1f0e1543d8ceb7d6...d291007fcb7c32eb9ed536399705045916b40f4e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:d291007fcb7c@sha256:ff48c2ace0309999197f3685dad59bb58c7a13d5d408c5afbed82f6356177d89` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:d291007fcb7c@sha256:f2f17624d35a8e8c19b16b91ced940409ec392fb0bf7cd994f1fa7f1a4e0f33b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:d291007fcb7c@sha256:fbef0fbf4703577994d7d3b77b062def6fb508386ad32b42c76c058956c71732` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:d291007fcb7c@sha256:fbef0fbf4703577994d7d3b77b062def6fb508386ad32b42c76c058956c71732` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:d291007fcb7c@sha256:300c9ff5cc01e9a8f4d3199ea1eb4fa43a6a05e99b5b6086ccd055f205287055` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:d291007fcb7c@sha256:5fd77037584a0c5eedd977184146b8a29f0f62deb3b22e931915d33eda181144` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.123.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.119

<!-- source-commit: 3ed1d9ed8d494c14b6370e3c1f0e1543d8ceb7d6 version: 0.0.0-develop.119 -->
Published 2026-11-17. Archive SHA-256 `e469055c86451077bec8fe26dc438fd7b5b8fc2f08e71bca693ef68892b48864`.

- Change: Merge pull request #76 from yash7473/fix/da-home-address-layout
- Source: [Centre-for-Open-Societal-Systems/da-registry@3ed1d9ed8d49](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/3ed1d9ed8d494c14b6370e3c1f0e1543d8ceb7d6)
- Changes since 0.0.0-develop.117: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/61387b620acbf0b8ef0dd4c3ecb3f895d88975a9...3ed1d9ed8d494c14b6370e3c1f0e1543d8ceb7d6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:3ed1d9ed8d49@sha256:f3cc9e0a8d27f66333ecadb5d969a0f628ad0df1cc3ea65f2fd3f526772c0add` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:3ed1d9ed8d49@sha256:355b603f162216570ef49e6f0a41838d20467bea1ac0a7c38f7c5f29d16f39c3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:3ed1d9ed8d49@sha256:9edcf31df050134e8a9be85fa9a2ad57565a36296c01d0a71b5b6566b281f694` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:3ed1d9ed8d49@sha256:9edcf31df050134e8a9be85fa9a2ad57565a36296c01d0a71b5b6566b281f694` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:3ed1d9ed8d49@sha256:76198a30acd4ca4188f468c1adefb41b3a38e271466eb190988be6e8735161e8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:3ed1d9ed8d49@sha256:6fa6f6a9c99d40cdb98deaf0a3cf4f4cb8de515701538e19ad01b4f167a38371` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.119.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.117

<!-- source-commit: 61387b620acbf0b8ef0dd4c3ecb3f895d88975a9 version: 0.0.0-develop.117 -->
Published 2026-11-17. Archive SHA-256 `38738dfc5e911864871b9c594d029ed6e27f75c1db1f1eef2b0e56f9fcb6a554`.

- Change: Merge pull request #75 from yash7473/fix/da-location-names
- Source: [Centre-for-Open-Societal-Systems/da-registry@61387b620acb](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/61387b620acbf0b8ef0dd4c3ecb3f895d88975a9)
- Changes since 0.0.0-develop.115: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/bf099136e6881a4cb7cb34de1d415b4ebceae2fd...61387b620acbf0b8ef0dd4c3ecb3f895d88975a9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:61387b620acb@sha256:9228df806bed02251c208264584a83015fc8751790a77310398163a095119f0b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:61387b620acb@sha256:6f426f6abff076f680840fe3e0721da3bca74c08d4db7d671f45c461cfd2e156` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:61387b620acb@sha256:4bccf9103be4151cdd45da7296b6706b6c81652b9d9528db1602777d5c48d0b9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:61387b620acb@sha256:4bccf9103be4151cdd45da7296b6706b6c81652b9d9528db1602777d5c48d0b9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:61387b620acb@sha256:0ede815401ef1404de13e210e19eda39b7894699d4ca04145d1a562f960bf1e5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:61387b620acb@sha256:03d4c6ac314d2499ddc3da39ddbfb75aed78109f8a91c483a0a21da9e08ab584` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.117.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.115

<!-- source-commit: bf099136e6881a4cb7cb34de1d415b4ebceae2fd version: 0.0.0-develop.115 -->
Published 2026-11-16. Archive SHA-256 `6375109cb78b9c5b67cd7cd92d35a9094644e1d35a97454864410ad2c7e1a317`.

- Change: Add contracts and chart checks (#72)
- Source: [Centre-for-Open-Societal-Systems/da-registry@bf099136e688](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/bf099136e6881a4cb7cb34de1d415b4ebceae2fd)
- Changes since 0.0.0-develop.114: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b0fb8b85de0798940ca3223ebd979307e8c313a1...bf099136e6881a4cb7cb34de1d415b4ebceae2fd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:bf099136e688@sha256:93c4aeb1c3d1e1b1fb107d0580d9b49b78de0c4d2177ee763e68f309f6a10af6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:bf099136e688@sha256:e365fcb456d5c8eaac060950a99062806568712efe6ea1921b15f305b25e24f6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:bf099136e688@sha256:10582dfc6831b69475719b1feba8c2954dafc19ccb1088b448741a429fa96956` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:bf099136e688@sha256:10582dfc6831b69475719b1feba8c2954dafc19ccb1088b448741a429fa96956` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:bf099136e688@sha256:f1139313b35f17c8e00dcd1cb1e3e7b422c73e97011e516a730071cb76ccdcd5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:bf099136e688@sha256:121fc3038af52c68618d2e6d8655f9a27de927d7966d42702f66a042c81af670` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.115.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.114

<!-- source-commit: b0fb8b85de0798940ca3223ebd979307e8c313a1 version: 0.0.0-develop.114 -->
Published 2026-11-16. Archive SHA-256 `1db2831bdb3bb7854d624e0f0f915770b124186a00f79ce918cc7e7af2a42287`.

- Change: Merge pull request #71 from yash7473/feat/view-record-files
- Source: [Centre-for-Open-Societal-Systems/da-registry@b0fb8b85de07](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b0fb8b85de0798940ca3223ebd979307e8c313a1)
- Changes since 0.0.0-develop.111: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e623b553eff2770a6bf5f45b85e938dfa87711cb...b0fb8b85de0798940ca3223ebd979307e8c313a1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:b0fb8b85de07@sha256:cfcb0f1b0786eb86b850948beda8f6d7d127db5eec960c7d5fcefa6d46f5ca98` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:b0fb8b85de07@sha256:af21a181a2b9ec6f89d2354725273a30b0a546cf1a7bc83c1111089ace2b6a34` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:b0fb8b85de07@sha256:6376f26f7a2af7550981622fe5f2f62d50dfb7f03c73475e0693d5a35b9c4103` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:b0fb8b85de07@sha256:6376f26f7a2af7550981622fe5f2f62d50dfb7f03c73475e0693d5a35b9c4103` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:b0fb8b85de07@sha256:a5e84eeec9702ef953eae7d2aa88bd28f6345d3bb1049261bfec771ccb536965` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:b0fb8b85de07@sha256:215c575b678ff16fe0b052d2ac8dcfc2aacd3edc9493e3981dc979dc8f4ea21a` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.114.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.111

<!-- source-commit: e623b553eff2770a6bf5f45b85e938dfa87711cb version: 0.0.0-develop.111 -->
Published 2026-11-16. Archive SHA-256 `9bc35f49941c73e6971f2827e09974344688553120e780cc076c9abfede410ca`.

- Change: Merge pull request #70 from yash7473/fix/da-id-copy-one-row
- Source: [Centre-for-Open-Societal-Systems/da-registry@e623b553eff2](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e623b553eff2770a6bf5f45b85e938dfa87711cb)
- Changes since 0.0.0-develop.96: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/ffbe64bf583dd9ee3993e27caeaa88f4dfe4eb5c...e623b553eff2770a6bf5f45b85e938dfa87711cb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:e623b553eff2@sha256:fea3fdb402eea385e607f538f9b6f3e6be3135eae6f1850a8ce1901c461b69fc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:e623b553eff2@sha256:486bc251d8a5738526e19123980dfa107adae5904dd85ccf488560857ffa32b9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:e623b553eff2@sha256:16cd70c1310ca11d4c00c9f8705f3fe3b94262d167daca8276af2717d8db3770` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:e623b553eff2@sha256:16cd70c1310ca11d4c00c9f8705f3fe3b94262d167daca8276af2717d8db3770` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:e623b553eff2@sha256:e40f104fcf46b07dab24639aaaa755e5a5d7385bcf258a0583a737853d00fff5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:e623b553eff2@sha256:d56cad61d2f3e6346a3725dbc2a21a0183fb12caac37faa806e6427eee20ab4f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.111.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.96

<!-- source-commit: ffbe64bf583dd9ee3993e27caeaa88f4dfe4eb5c version: 0.0.0-develop.96 -->
Published 2026-11-12. Archive SHA-256 `7b28fee8ea6752d86136ffc9e5d9286f463cd7a64f86aed2d498446a46d0cf66`.

- Change: New Dev: pin oan-helm 488d505 (DA dev values load the sample agents) (#63)
- Source: [Centre-for-Open-Societal-Systems/da-registry@ffbe64bf583d](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/ffbe64bf583dd9ee3993e27caeaa88f4dfe4eb5c)
- Changes since 0.0.0-develop.95: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/f9a4aabe4080e8ac60829f2629565339f768d4a4...ffbe64bf583dd9ee3993e27caeaa88f4dfe4eb5c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:ffbe64bf583d@sha256:0034b0030ae659ab7100aed35f4c8bfbf0f85a4fd1200495804bb801694d0f5f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:ffbe64bf583d@sha256:dff558c7ebaf8ced181cac37cbb24851d3796fb903a603b7bba97643c99a033d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:ffbe64bf583d@sha256:a5818492dab6daec2a7e0b5378ea02a8e92c9db7ce9da75ebfd49f67d00d4c7a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:ffbe64bf583d@sha256:a5818492dab6daec2a7e0b5378ea02a8e92c9db7ce9da75ebfd49f67d00d4c7a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:ffbe64bf583d@sha256:362397096b05f7cd774bae88f9b45294b17773eccd3ded8d5f13a201349de9d6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:ffbe64bf583d@sha256:c5ed88b52de57c296a66195cd5d6ec44aa344ffd29efa287ce8740edcac0195f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.96.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.95

<!-- source-commit: f9a4aabe4080e8ac60829f2629565339f768d4a4 version: 0.0.0-develop.95 -->
Published 2026-11-12. Archive SHA-256 `c576963c7b5545c2ee423d0717dc11ee69d4ae9b318e5a5f010917d42102453c`.

- Change: Enter sample DAs as the signed-in submit user (#61)
- Source: [Centre-for-Open-Societal-Systems/da-registry@f9a4aabe4080](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/f9a4aabe4080e8ac60829f2629565339f768d4a4)
- Changes since 0.0.0-develop.94: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/620d6c87af94d9cf95e14de6c01fe4af2e711e9c...f9a4aabe4080e8ac60829f2629565339f768d4a4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:f9a4aabe4080@sha256:70c7b38ea95006e5397893ebba0cc81f0c60ad99cf1a6bf10c0cfbb0245776f7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:f9a4aabe4080@sha256:26a2e0ddc0af44d596b7d83d0e95486f9b8f23530ca589b4603be46ffd1d3ced` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:f9a4aabe4080@sha256:30e1ac7ee1fd7bb8169c3b504c77ab9cbfe7d5bff867c71bf22467bcd13a052d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:f9a4aabe4080@sha256:30e1ac7ee1fd7bb8169c3b504c77ab9cbfe7d5bff867c71bf22467bcd13a052d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:f9a4aabe4080@sha256:afc15f5ccb8fa2c5a27243ffc742b44587aedf9b6c0455a39f227810ae1a9e41` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:f9a4aabe4080@sha256:bc33f76efe83c4b61bd05b381e8c7b25abc3d7e490181334954be6aa38d62231` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.95.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.94

<!-- source-commit: 620d6c87af94d9cf95e14de6c01fe4af2e711e9c version: 0.0.0-develop.94 -->
Published 2026-11-12. Archive SHA-256 `f4a60455b7f923c544911e4936afd2d6cdc2bb3e94c2b79c6ba2293e96edf63b`.

- Change: Run the sample loader tests in the dev pipeline (#60)
- Source: [Centre-for-Open-Societal-Systems/da-registry@620d6c87af94](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/620d6c87af94d9cf95e14de6c01fe4af2e711e9c)
- Changes since 0.0.0-develop.93: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/cba80649ebcdf7210aafdb80fdf90d855f9bfec4...620d6c87af94d9cf95e14de6c01fe4af2e711e9c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:620d6c87af94@sha256:3fa9dc8cb9d3e10a8c7790098f30c62bafd16b46f1145c51376770afc6bc5485` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:620d6c87af94@sha256:1a73e06ab8e06cda8daf7533e2f4ba059e9a79ea30418e7296f1edb0254656bd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:620d6c87af94@sha256:2079d9afff625d8907b0b55d6e93c0667632f2bd5774db3788949d1b9c22486a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:620d6c87af94@sha256:2079d9afff625d8907b0b55d6e93c0667632f2bd5774db3788949d1b9c22486a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:620d6c87af94@sha256:3fbb74a592dad810455c2734c1ecf249e729e71d2eae6f5a299f41b74e1c4b5e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:620d6c87af94@sha256:83e0bfe01484394d7a67f407425df2764572f383ae22a92d0d01b05e66549f0a` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.94.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.93

<!-- source-commit: cba80649ebcdf7210aafdb80fdf90d855f9bfec4 version: 0.0.0-develop.93 -->
Published 2026-11-12. Archive SHA-256 `e1dc8e1ce948acf8a91974c15f4168c53673f835145333b2447ba97e45f437a9`.

- Change: Give the sample approvers their declared password after every deploy (#57)
- Source: [Centre-for-Open-Societal-Systems/da-registry@cba80649ebcd](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/cba80649ebcdf7210aafdb80fdf90d855f9bfec4)
- Changes since 0.0.0-develop.92: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2fb048e4f5f63e5004cdc88092535096d807367b...cba80649ebcdf7210aafdb80fdf90d855f9bfec4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:cba80649ebcd@sha256:adf86df169bf5c9fe2d2e24162436903f03a0dda2e90a3422b4c04868348cbc4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:cba80649ebcd@sha256:c00cf1520cc980956e147b0c74c4f6005542b8f43a090aa1d7bd96cdcc12b9e5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:cba80649ebcd@sha256:483f06670c8baa141e9cd0fb25b2941e019b3f6fd2ded3fb25b1dfe323e3a9a4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:cba80649ebcd@sha256:483f06670c8baa141e9cd0fb25b2941e019b3f6fd2ded3fb25b1dfe323e3a9a4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:cba80649ebcd@sha256:aa83582590b0428c8d42e7313beef401b59bc41f11defae730549d6384e86d4e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:cba80649ebcd@sha256:940dcd356dbd5c6a563cf86ffbd7837ecd8e522bd3be9cdea976a13514d08ea7` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.93.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.92

<!-- source-commit: 2fb048e4f5f63e5004cdc88092535096d807367b version: 0.0.0-develop.92 -->
Published 2026-11-12. Archive SHA-256 `b08d8a5aba81d1a3decd8c5c34d2bacc4c9d2f709e71f51a217e096c9339f703`.

- Change: Sample DA loader: sign the approvers in again (#58)
- Source: [Centre-for-Open-Societal-Systems/da-registry@2fb048e4f5f6](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2fb048e4f5f63e5004cdc88092535096d807367b)
- Changes since 0.0.0-develop.91: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/9602fb22623994a5e760ae2c2c108712bcb0d0a7...2fb048e4f5f63e5004cdc88092535096d807367b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:2fb048e4f5f6@sha256:7b2fa585607c276d1f1015a91d34939b302841b192dcf85aaca7f81d02f39103` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:2fb048e4f5f6@sha256:b402b4463b4397fd16c39ccac4518322d6cd5633e6169c5ecbf916f9d97af26c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:2fb048e4f5f6@sha256:9fb1a2e82d7a8416a736722febbe4037c53de5d3d79d8abab2775006d1ad0978` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:2fb048e4f5f6@sha256:9fb1a2e82d7a8416a736722febbe4037c53de5d3d79d8abab2775006d1ad0978` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:2fb048e4f5f6@sha256:fe4bb519e56829293feb52249cfc211d584cdee55d7006eb9de5855a70510d6a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:2fb048e4f5f6@sha256:2e9775f55f12875fb0d8b683c71ff8e289d9941f9542d50b45fd05c1bef30282` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.92.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.91

<!-- source-commit: 9602fb22623994a5e760ae2c2c108712bcb0d0a7 version: 0.0.0-develop.91 -->
Published 2026-11-12. Archive SHA-256 `5ba1ff36e34fbcc18e494757aaf2246a892787ca28c47215fae8d732d8f1e4c8`.

- Change: Merge pull request #56 from yash7473/fix/da-id-on-intake-submission
- Source: [Centre-for-Open-Societal-Systems/da-registry@9602fb226239](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/9602fb22623994a5e760ae2c2c108712bcb0d0a7)
- Changes since 0.0.0-develop.89: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e275ed0fbe0436f1d44d7348dc29d4da6f756b55...9602fb22623994a5e760ae2c2c108712bcb0d0a7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:9602fb226239@sha256:9c27737797b5936cd995e930c441666629ac1e34b15f11cb04d1657ea546e4f6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:9602fb226239@sha256:86d74f5a7bfcd9d418b6bea8903ae77ae5ca28f66830321aaf836ca83f65c9e8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:9602fb226239@sha256:a081cb78ad77f61306b2a71fd9bea5639fe830faacb9cf9ce751aed4c1102eec` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:9602fb226239@sha256:a081cb78ad77f61306b2a71fd9bea5639fe830faacb9cf9ce751aed4c1102eec` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:9602fb226239@sha256:086ff67ffeb749c2a0da32253e6d0e25a1df3cb7e542d157f8edf6af501a9365` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:9602fb226239@sha256:c3993763e32dd74846dc847b0c35c194cc71098a39652b4c8792eef257610d08` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.91.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.89

<!-- source-commit: e275ed0fbe0436f1d44d7348dc29d4da6f756b55 version: 0.0.0-develop.89 -->
Published 2026-11-10. Archive SHA-256 `582e5d7c1d56bb71dbf1aff2560b08449b166694aca3296ecbaaadea5fc4e6ab`.

- Change: CI: ECR layer cache and retry on agent loss for on-demand agents (#55)
- Source: [Centre-for-Open-Societal-Systems/da-registry@e275ed0fbe04](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e275ed0fbe0436f1d44d7348dc29d4da6f756b55)
- Changes since 0.0.0-develop.88: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/4cb243d9ef73d0dcb8ffe901e40be343cfad20d4...e275ed0fbe0436f1d44d7348dc29d4da6f756b55

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:e275ed0fbe04@sha256:dd1b8082e8c0ea1fab12193128de24e3e569ea77085804935ebfd85217725512` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:e275ed0fbe04@sha256:566fa0a79b27176a7a3a41b6051e58e92b6a7a87eb4b844bff45df07160e9a3b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:e275ed0fbe04@sha256:eca91f6bf149cb9449d6d0edffc9f0482d58c2632fbffc194653105e71a02503` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:e275ed0fbe04@sha256:eca91f6bf149cb9449d6d0edffc9f0482d58c2632fbffc194653105e71a02503` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:e275ed0fbe04@sha256:946f2e26232f6dcdae89f6e5f1949d3feb950a32c1d35882f202ca3ccb7c12dd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:e275ed0fbe04@sha256:7cab8477f7e9438bb5ab613f71524c179025f26d898298d1c34749f8fa65d467` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.89.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.88

<!-- source-commit: 4cb243d9ef73d0dcb8ffe901e40be343cfad20d4 version: 0.0.0-develop.88 -->
Published 2026-11-10. Archive SHA-256 `4c87cbd0a66c9d3bb9bde7bc14030eb384ba7fd70541ba12cbb628b9743ddbbd`.

- Change: Run deploy stages on the oan-ci-deploy label (#54)
- Source: [Centre-for-Open-Societal-Systems/da-registry@4cb243d9ef73](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/4cb243d9ef73d0dcb8ffe901e40be343cfad20d4)
- Changes since 0.0.0-develop.87: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b2eea8171fadc4c9dcb1c953e2511cc70ff87530...4cb243d9ef73d0dcb8ffe901e40be343cfad20d4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:4cb243d9ef73@sha256:7ce600adbf660147823e90bf5f340a26e09fb7273f266a1f07b3e32d46894c5d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:4cb243d9ef73@sha256:b4dabf064e520a2395e62ccd4a157d148fa82ffbbe0a11c3a33b8f96d219343d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:4cb243d9ef73@sha256:4851d0e0b9c83d1bcc6804d465ddaffba699f5ca6768549c450defe1be5c52a9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:4cb243d9ef73@sha256:4851d0e0b9c83d1bcc6804d465ddaffba699f5ca6768549c450defe1be5c52a9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:4cb243d9ef73@sha256:5bde406269eb28cb18e51f6d2afbb843e630d66a4908e6e002b02b8e1571276b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:4cb243d9ef73@sha256:7d191c315c4043bc68a0fd70bc387d9a1258f2eb1d753b5db61aebc350f31a50` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.88.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.87

<!-- source-commit: b2eea8171fadc4c9dcb1c953e2511cc70ff87530 version: 0.0.0-develop.87 -->
Published 2026-11-10. Archive SHA-256 `8612c8631803bbbfe5c67acae993b2642dbad1b0e13613430365bfdf11ad8627`.

- Change: Add a load sample data option to the staging build (#51)
- Source: [Centre-for-Open-Societal-Systems/da-registry@b2eea8171fad](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b2eea8171fadc4c9dcb1c953e2511cc70ff87530)
- Changes since 0.0.0-develop.86: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/ea2fa29f43af527d4a7d8345f8b62db413d93408...b2eea8171fadc4c9dcb1c953e2511cc70ff87530

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:b2eea8171fad@sha256:1e4f683b907e9c0293c1d28b6b4ff0dabecc12b7e53e83f30aa94e68c9625b51` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:b2eea8171fad@sha256:a1b549c78151990dd29e5b620e52489efd1f0052478bcf422e430305f8d47722` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:b2eea8171fad@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:b2eea8171fad@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:b2eea8171fad@sha256:cb8cfdc0dc07a826c089c9b33f6cc4f991d08c210a6f4022dff6413a5f20b6ef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:b2eea8171fad@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.87.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.86

<!-- source-commit: ea2fa29f43af527d4a7d8345f8b62db413d93408 version: 0.0.0-develop.86 -->
Published 2026-11-09. Archive SHA-256 `cfc18c4eb7e4b5db18f96e4a03ec97254a2aa66463f8902d7f2da0eeb71d2f74`.

- Change: Right-align and group every number widget in the DA register (#49)
- Source: [Centre-for-Open-Societal-Systems/da-registry@ea2fa29f43af](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/ea2fa29f43af527d4a7d8345f8b62db413d93408)
- Changes since 0.0.0-develop.85: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/acf5e374a852bf6fe634de6f100dc4e7f845f058...ea2fa29f43af527d4a7d8345f8b62db413d93408

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:ea2fa29f43af@sha256:1e4f683b907e9c0293c1d28b6b4ff0dabecc12b7e53e83f30aa94e68c9625b51` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:ea2fa29f43af@sha256:a1b549c78151990dd29e5b620e52489efd1f0052478bcf422e430305f8d47722` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:ea2fa29f43af@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:ea2fa29f43af@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:ea2fa29f43af@sha256:cb8cfdc0dc07a826c089c9b33f6cc4f991d08c210a6f4022dff6413a5f20b6ef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:ea2fa29f43af@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.86.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.85

<!-- source-commit: acf5e374a852bf6fe634de6f100dc4e7f845f058 version: 0.0.0-develop.85 -->
Published 2026-11-08. Archive SHA-256 `6f6115ba1c79faa0bb47152f320ebe4fb2e8da133bfd57ca405e9172870d7543`.

- Change: DA staging deploys on merge with no Build with Parameters (#47)
- Source: [Centre-for-Open-Societal-Systems/da-registry@acf5e374a852](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/acf5e374a852bf6fe634de6f100dc4e7f845f058)
- Changes since 0.0.0-develop.83: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/9dc1ebfea8706c5d2d5332c1220210e15c407be8...acf5e374a852bf6fe634de6f100dc4e7f845f058

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:acf5e374a852@sha256:0d67b3258027f84a36137a9c9303ff9b31148e8f6091d2f67d0fc17a5d8e53ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:acf5e374a852@sha256:82527bb1fe813d1055b1cec04a1228cebeed8523b330a9dfff754e575b682a60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:acf5e374a852@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:acf5e374a852@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:acf5e374a852@sha256:0bf44c81d90d5012ecdfcb6c7837c1b79c9af0fc8191183a52a19d0a2c56853c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:acf5e374a852@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.85.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.83

<!-- source-commit: 9dc1ebfea8706c5d2d5332c1220210e15c407be8 version: 0.0.0-develop.83 -->
Published 2026-11-05. Archive SHA-256 `a69fe54de600bd9883511de2bcf54dcc6edc4732508ae98bda3974e7fcf6da5e`.

- Change: Merge pull request #43 from asmitonweb/promote-staging-without-rebuilding
- Source: [Centre-for-Open-Societal-Systems/da-registry@9dc1ebfea870](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/9dc1ebfea8706c5d2d5332c1220210e15c407be8)
- Changes since 0.0.0-develop.81: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/4ad52ab0f37556383a0b51b32677e7237e710e1c...9dc1ebfea8706c5d2d5332c1220210e15c407be8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:9dc1ebfea870@sha256:0d67b3258027f84a36137a9c9303ff9b31148e8f6091d2f67d0fc17a5d8e53ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:9dc1ebfea870@sha256:82527bb1fe813d1055b1cec04a1228cebeed8523b330a9dfff754e575b682a60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:9dc1ebfea870@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:9dc1ebfea870@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:9dc1ebfea870@sha256:0bf44c81d90d5012ecdfcb6c7837c1b79c9af0fc8191183a52a19d0a2c56853c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:9dc1ebfea870@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.83.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

## 0.0.0-develop.81

<!-- source-commit: 4ad52ab0f37556383a0b51b32677e7237e710e1c version: 0.0.0-develop.81 -->
Published 2026-11-05. Archive SHA-256 `9b5e3c57d1256b571e15209c11232d32df0f27390f27750ed1a6e1c47aabdaa3`.

- Change: Move the DA chart into this repository and deploy the chart each build packages
- Source: [Centre-for-Open-Societal-Systems/da-registry@4ad52ab0f375](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/4ad52ab0f37556383a0b51b32677e7237e710e1c)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:4ad52ab0f375@sha256:0d67b3258027f84a36137a9c9303ff9b31148e8f6091d2f67d0fc17a5d8e53ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:4ad52ab0f375@sha256:82527bb1fe813d1055b1cec04a1228cebeed8523b330a9dfff754e575b682a60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:4ad52ab0f375@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:4ad52ab0f375@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:4ad52ab0f375@sha256:0bf44c81d90d5012ecdfcb6c7837c1b79c9af0fc8191183a52a19d0a2c56853c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:4ad52ab0f375@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-da-registry-0.0.0-develop.81.tgz -n da-registry --reset-values -f environments/dev/values/da.yaml --wait --timeout 15m
```

