# openg2p-cropsown-registry: develop history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.29-develop.199

<!-- source-commit: e1d110098af0e4d19b21432cf440a8d03f44d4f9 version: 1.0.29-develop.199 -->
Published 2027-01-01. Archive SHA-256 `1f0204dad95d40c54aba9bb113957398c8319aa08db38ec7ed92c6b41eec347e`.

- Change: Clear an old estimated age when a birth date arrives (#633)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e1d110098af0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e1d110098af0e4d19b21432cf440a8d03f44d4f9)
- Changes since 1.0.29-develop.198: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b24bbc76ca1c34e68caed63c1ee05d5b95e0e95c...e1d110098af0e4d19b21432cf440a8d03f44d4f9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.199@sha256:5a21e6e9786e158e68ba17d1f279fadac17e3f4ea1efc996bcd53fe956e27318` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.199@sha256:16431cf97859885cf220c650f426bc470f83c541f3487ffa64502b9baf6f3817` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.199@sha256:ebcd26e055b8fe5e4fb17e227dfe3474c7eafc60d3a1a6a8fba157fe70bfb5ae` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.199@sha256:ebcd26e055b8fe5e4fb17e227dfe3474c7eafc60d3a1a6a8fba157fe70bfb5ae` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.199@sha256:6cffb81804718dc4c609a3484794c7356e1e7dd1d0051ea517c8457a3d31482c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.199@sha256:cb5edfa7e5e237101be77cfd999d2460f1cecfec28482765f07ca1d89bee09a1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.199@sha256:82770f7995a1b054cbf5ebedee9d4ca581573b82c3ac4bdf4a3d0bb74eec7ebf` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.199@sha256:51bfb9dd946e6cb586cee08c6613a7fd8b7e5986a641bb3d6fd9cbf35da21252` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.199@sha256:1561611d4c636e1a796215d89b1ef4c9f1ba647594c5fcc39257bdb6c80bc223` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.199.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.29-develop.198

<!-- source-commit: b24bbc76ca1c34e68caed63c1ee05d5b95e0e95c version: 1.0.29-develop.198 -->
Published 2027-01-01. Archive SHA-256 `2a1003a541281f9d305da6e3148017da0e1d4cf6351fb2297799d06c93894c7b`.

- Change: Run the chart's own helper containers as a non-root user (#632)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b24bbc76ca1c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b24bbc76ca1c34e68caed63c1ee05d5b95e0e95c)
- Changes since 1.0.29-develop.197: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d94fdae8ab062446115eff5158609825c00094ca...b24bbc76ca1c34e68caed63c1ee05d5b95e0e95c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.198@sha256:8b6c7e03502321a1c30fa24e98d63e9bd384c040175f7ebde83f1651b5a043e8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.198@sha256:0db12db9ab23f6464c4c5cb3750925c2082b8e9bee27395022c93e8a93f4d0bf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.198@sha256:03c1523c224a04434a044babaae313c1671c955f26f81dbbf3f694dcdeb109c8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.198@sha256:03c1523c224a04434a044babaae313c1671c955f26f81dbbf3f694dcdeb109c8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.198@sha256:3187359afe597eef00c80cbc446fc34d4f3b71fe6f18d86db74cadc761996005` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.198@sha256:ef0cffa47986ad590d2138bc2b1b5e00084cf8c92bf86456432a906e8cdb3a6a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.198@sha256:2ff125d5c93e1cf3b007becd890a767408f50ec7e4f1212fdb439da50207b7e7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.198@sha256:1d9dfd1d430955bcc64f1e3abe34c67bf569b14072687328f2cc37721ee82953` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.198@sha256:3819facc31d1d20a205ef1aaf228a635a7edec0eeac305d7f66ef35ffa1eab48` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.198.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.29-develop.197

<!-- source-commit: d94fdae8ab062446115eff5158609825c00094ca version: 1.0.29-develop.197 -->
Published 2027-01-01. Archive SHA-256 `980a4338c6c589c8fb7e9bb278b01cc62b10a965e96729b73c65fec6823835c1`.

- Change: Fix the helper images of the chart to an exact version (#628)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d94fdae8ab06](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d94fdae8ab062446115eff5158609825c00094ca)
- Changes since 1.0.29-develop.196: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a8957c53fca2ee06373f6b44d4be61c2ba09eeba...d94fdae8ab062446115eff5158609825c00094ca

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.197@sha256:48d34c13eeea105bd8646a6f6ae08b329b8d639b7da855c2a3aa510abdc3dda1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.197@sha256:57ddbcd78fd0a1384660527cd3c487403cb65c09e39a8c5508fb6c97e7b92958` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.197@sha256:05f3cad7fee4d46a70a3f3a653d600382e1f51c94a219ded4b76fef9707a0add` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.197@sha256:05f3cad7fee4d46a70a3f3a653d600382e1f51c94a219ded4b76fef9707a0add` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.197@sha256:247e521a52d03a7a40c2592da6702708e05fd39a3fd20d316bdd1a64896fd93e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.197@sha256:2f30e3261a7e174ebd53403ed35b3cdd2c13a4c74e6af45e3de701c9f874e4cb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.197@sha256:41a4e04efc474e7f02dfbce445506904b1695d429a84e1a202bfa99a5eb240d0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.197@sha256:988b165d6455a882f24117f70cde18083fff67a7bfef84641ca406047ab95806` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.197@sha256:27c642e95325a8651f7e2da84ebfbca70b01dc11577dfcfbbdc0b172c92403c9` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.197.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.29-develop.196

<!-- source-commit: a8957c53fca2ee06373f6b44d4be61c2ba09eeba version: 1.0.29-develop.196 -->
Published 2027-01-01. Archive SHA-256 `f73c8e931ebdb81652826b10b29fef254eadd73a09c4cc965b203202e6e742d4`.

- Change: Restrict completed crop dates to today (#625)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a8957c53fca2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a8957c53fca2ee06373f6b44d4be61c2ba09eeba)
- Changes since 1.0.29-develop.195: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/954986ed8470e292a9285bc245e73decbd544248...a8957c53fca2ee06373f6b44d4be61c2ba09eeba

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.196@sha256:efe56c50df8a2ec78386f2ec7aa4c40a0ced99faf640555f4358b8525963424e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.196@sha256:8ff27f862e14b4c0fed52fb0ddc567fa04168825fe54058036ca3e10ab56620d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.196@sha256:e22306bec1d888e8016c95d3a6f481ddd9a8779ccf824d22b92cbb2298908336` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.196@sha256:e22306bec1d888e8016c95d3a6f481ddd9a8779ccf824d22b92cbb2298908336` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.196@sha256:1ee1321f31100f0a3725c8f5128e302a064fe8acd7192ebdced6cf5459d15492` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.196@sha256:ac3b3d67d7ca2472115381fd4d348ea6a876e9dd269e6090b7c845ab7a7d8f3c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.196@sha256:f187200008c0ed2c0b6eb0670067234a532a6a90c0df65f69eb3b33e13fe0f1d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.196@sha256:3355ab2a3360c64d19adde3667e4dca1377f3e9b3533000bc2f38d472ad00ee2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.196@sha256:c7b9cafe7891f503adc51ca33b96ede3c8fc5f5e6b440e538b3e9b538f827d9d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.196.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.29-develop.195

<!-- source-commit: 954986ed8470e292a9285bc245e73decbd544248 version: 1.0.29-develop.195 -->
Published 2027-01-01. Archive SHA-256 `f0959b9ff07b7b8198b039b507ddd9b7238d1e26b15e6d33e79267e6c28d779c`.

- Change: Use the New Dev values that switch sample data off (#627)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@954986ed8470](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/954986ed8470e292a9285bc245e73decbd544248)
- Changes since 1.0.29-develop.194: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/317fbd82a6a16e15feca321037f3dfafc4742c6f...954986ed8470e292a9285bc245e73decbd544248

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.195@sha256:d1a75de2f6e41bde1fae420a70d6e390933c41fe59f1bbd42968eda00b4446ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.195@sha256:877367f2de4d356056aaeb24da0271edc40563b70dcc941f60b902d0d9e18e1d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.195@sha256:3b0773b64f4d729e230c058ebc9b0bfe011643684a2985daa47910c3885a4d7a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.195@sha256:3b0773b64f4d729e230c058ebc9b0bfe011643684a2985daa47910c3885a4d7a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.195@sha256:b8819a99076cf70812c0aaad04ecbbce386a487a9f3862ca7dd7f07e1c573e91` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.195@sha256:71df9c92a11a26f53df97f2c56ea84fb1ea0e081feb6c8b0c030d3434ea23598` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.195@sha256:346cfe07a0208639be4fe0d189241117a047c8511585e636241de0a1d6efb0a4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.195@sha256:b287d41c3e111ee34c8504ff0d01d985dc6922bb234420d9c127bafe96ee1162` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.195@sha256:bdd54dc72f7208b498758b9daf8e3760455574316513e4e434df606b5e135a64` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.195.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.29-develop.194

<!-- source-commit: 317fbd82a6a16e15feca321037f3dfafc4742c6f version: 1.0.29-develop.194 -->
Published 2026-12-31. Archive SHA-256 `b94791e56a94366ba3b08e9328652581b1e6ee4f1801123c278374f3978b5aac`.

- Change: Keep idle connections to the staff and partner APIs open (#623)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@317fbd82a6a1](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/317fbd82a6a16e15feca321037f3dfafc4742c6f)
- Changes since 1.0.29-develop.193: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/da457bdb76d0dda6188725115a99a55c28898552...317fbd82a6a16e15feca321037f3dfafc4742c6f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.194@sha256:c6325e52b7e2a07f3a0cae658e506ac5f4b6a2ff2e85534c7565c68365fec1a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.194@sha256:b7159f3e7be55fa5b8e9c4e1623e5ba8188d6e2bc441fcc2e55c95ddce088b4b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.194@sha256:2a1b74a6fd35bb337b2d04c54285bcd3caf57f1387235649fdc0b034a05287ba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.194@sha256:2a1b74a6fd35bb337b2d04c54285bcd3caf57f1387235649fdc0b034a05287ba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.194@sha256:d1f1d5c3de15776cf25e47cfc0476c6e47631a1e5022d0b102efcb909679d49d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.194@sha256:006ea7c1ff6c2ee3b1afe4c0d4553e8d7ff6182e8410b2cbb1ca745dd1fd12bf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.194@sha256:84fc5b3094f410024b4774e2872f0b1b18e44381977f98e1e2b3c16f772d843d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.194@sha256:a35a1db5910909958f50cbc90bdc3b1a8eec9daabba038eaa8b3c679376ffa56` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.194@sha256:a61efd264c85ac1e892b7a45548e626d4305d448dd5fca6c179338b7c006e87c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.194.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.29-develop.193

<!-- source-commit: da457bdb76d0dda6188725115a99a55c28898552 version: 1.0.29-develop.193 -->
Published 2026-12-31. Archive SHA-256 `6b4379cfdcf3603452ad07649331427971459495eb8931c4033c879972900ca6`.

- Change: Promote a branch with one choice, without a pull request (#618)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@da457bdb76d0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/da457bdb76d0dda6188725115a99a55c28898552)
- Changes since 1.0.28-develop.191: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/12bc5e5f550907a94982f6e1ce55e13f4280d48d...da457bdb76d0dda6188725115a99a55c28898552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.29-develop.193@sha256:7a5816c5902491fed30aa71e7923ac4a18f255450ba8eb54ce385d07645b201a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.29-develop.193@sha256:1e278f685cf4ff02b44d624bcfaef4a8d820d7775dc078c83f18c44c627c98f0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.193@sha256:a328b7e243f4d9f7f15420999c9ed452ac9ef1ef0784b617237bc9937f960ff9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.29-develop.193@sha256:a328b7e243f4d9f7f15420999c9ed452ac9ef1ef0784b617237bc9937f960ff9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.29-develop.193@sha256:43ca7611dfa0b8e671bc25ca293857a3404ca3fd8bcdd754072e1eb59f3f0a38` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.29-develop.193@sha256:c0702d43f0d1fbdb9655a4f024ae3d01f2f9d844c9287f498268269a352d1c46` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.29-develop.193@sha256:d88b26a12a61430b7e711d4dbd0361e0803497624aa9ab44da150165439e28d4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.29-develop.193@sha256:bba10b6c26400758f61da2124e7ae80d82217299cdfc71edf4449a2ff48f8e9f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.29-develop.193@sha256:c41e7fdce30ad0f26b52e282dedecdef0653c6d3429b4c7635a202d7055d4fe2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.29-develop.193.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.191

<!-- source-commit: 12bc5e5f550907a94982f6e1ce55e13f4280d48d version: 1.0.28-develop.191 -->
Published 2026-12-31. Archive SHA-256 `e42a67d3e55a0e7468ba3de0004b19618b1abc9d5792d96b2f9debf425418d4a`.

- Change: Keep six decimals in areas, as the Farmer Registry does (#621)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@12bc5e5f5509](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/12bc5e5f550907a94982f6e1ce55e13f4280d48d)
- Changes since 1.0.28-develop.190: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/08373c943feebfa0909f81de70b4ca40db1780b2...12bc5e5f550907a94982f6e1ce55e13f4280d48d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.191@sha256:094a1aa9061fd1612f249b6b061b01314cd1800c160e2f151da11e8bc8d992a2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.191@sha256:2c6238c960fe871525bef2ac13f5fc5054663a1a7a87e4f1b9661d4c36dd5eff` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.191@sha256:079d230a095ed2913bd8522d3f03788871f79e897d18346a79dc32af27d4071f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.191@sha256:079d230a095ed2913bd8522d3f03788871f79e897d18346a79dc32af27d4071f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.191@sha256:055d114e18ce3dffeaabad65b4ad5df29a6de57fc9aa323da5a16b9555666acb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.191@sha256:72e9da84d95ed90439e00df17c2fa5e1b99284fd6bceca114f86cacabbcceacb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.191@sha256:958bcee5f4a786e215326c77a93f6f206f2e211e11df34406835c170bdfd08fb` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.191@sha256:282833455866a0b0ae63a96d70cd1d901fa7c6e2da481dbd892a50ba19b15ff7` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.191@sha256:ea74059a38e5e6fc92ec7e411977afbed91fca70bc987b9f5f281bb4bdfcbc61` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.191.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.190

<!-- source-commit: 08373c943feebfa0909f81de70b4ca40db1780b2 version: 1.0.28-develop.190 -->
Published 2026-12-31. Archive SHA-256 `843ba5ef5f0b16dd434f2a85a95f8cdd09a55f0ac080232ec3b706ac0314eed1`.

- Change: Name the sowing dates when a land has the same crop in several rows (#622)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@08373c943fee](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/08373c943feebfa0909f81de70b4ca40db1780b2)
- Changes since 1.0.28-develop.189: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/21d80e4f2439b9b747ea1be3ff430efbca51c3ed...08373c943feebfa0909f81de70b4ca40db1780b2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.190@sha256:b162dedda692dd47ae0f702be605593636d8af64a656a47e3b1c253ebca9374c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.190@sha256:1f33728044f2e4f8ba593ac9e73ec30d295b4354bc2e20ba9ad52f25bcdf98f5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.190@sha256:468840d792de7d1df9a8ee7abbe686d25b6abf44c6d463acf95ea460a5ab0593` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.190@sha256:468840d792de7d1df9a8ee7abbe686d25b6abf44c6d463acf95ea460a5ab0593` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.190@sha256:843ec81922adb35fd07eab482439c1d598670091df48662e48e421d9498a261c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.190@sha256:6ba7ec7d41af164799fb1edff47eadd223778ce55dd8dbf205f7b85e63cdd976` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.190@sha256:8c6c4b398597d4ff66e52f8efb04d2c5184bcb42297ab29908045a9ec49b3209` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.190@sha256:7c99b845837c04948527416518bbb2f13a45ecdf7c2b0620734eeeff173ed18c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.190@sha256:aaa8db60231369b2b519ee9415eb780fa3042f8d2b65a499138f4407db5f2ac7` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.190.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.189

<!-- source-commit: 21d80e4f2439b9b747ea1be3ff430efbca51c3ed version: 1.0.28-develop.189 -->
Published 2026-12-31. Archive SHA-256 `b27b8eaacd22f8fbdf38e59cb7139015d3b7a89f102aed5305c321e1b8368801`.

- Change: Stop an area larger than the land in the row window (#619)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@21d80e4f2439](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/21d80e4f2439b9b747ea1be3ff430efbca51c3ed)
- Changes since 1.0.28-develop.188: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f96184238c6d1db4c6c04cb61cd2b4918f1fbe15...21d80e4f2439b9b747ea1be3ff430efbca51c3ed

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.189@sha256:492df34b8472d726dd3296a4e904bd4116409a55a6871bd2c71010475b9e254c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.189@sha256:648e47aad0c753b3475913175cf661321bf9ddc4aa679d797b4b7162a1427e55` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.189@sha256:07f4a4283b79602f031d84c56e25c8f056152c54e74b1f7c278f94df65e3ba0f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.189@sha256:07f4a4283b79602f031d84c56e25c8f056152c54e74b1f7c278f94df65e3ba0f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.189@sha256:251c8e4fcd82b5de1da6427463f55bf150da6c633cfcbc01da67d4b03b8b8a14` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.189@sha256:d27f555fbd0335738144a4b23c0d26a5589d980bf411f5c146d12e00e31b529e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.189@sha256:0258767fb52b6b700eccc8c3d1bd31a9b5591a5221cd3e3e23ec3c401ee571b5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.189@sha256:eda969b0c5d0d309d4e248c22c9489150326fecfc8ec609b9aa9c5aa898dee0a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.189@sha256:ca5365ce7f349b8ac1d5061b49b4baa0c9e44373bddd523ad0a901de72d0bc94` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.189.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.188

<!-- source-commit: f96184238c6d1db4c6c04cb61cd2b4918f1fbe15 version: 1.0.28-develop.188 -->
Published 2026-12-30. Archive SHA-256 `61323e069dd7d4a9c100f16ac23476ac33f5dc94ddb186813974c6a35da1c693`.

- Change: Take an approved iFarm production record as a harvest intake (#519)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f96184238c6d](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f96184238c6d1db4c6c04cb61cd2b4918f1fbe15)
- Changes since 1.0.28-develop.187: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/14d674baed2aa18ccfc5cba82f32f59af7e09b52...f96184238c6d1db4c6c04cb61cd2b4918f1fbe15

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.188@sha256:a520a173c2aa2091ad1299b71fdffc0e3d3189afcf35cbc5e42eba216cb9c406` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.188@sha256:968a465c268ca2907bed771940caa03a5dccc3938887e92e1993eadbb4cadf7a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.188@sha256:e9dbf8dad13d57837aa76f187bd4b4ef9618e05706ee0061a024cbdf10d941ae` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.188@sha256:e9dbf8dad13d57837aa76f187bd4b4ef9618e05706ee0061a024cbdf10d941ae` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.188@sha256:6e165f2b0de68e5fa2760b374f0685898b52143430c82d3e7d1d2f083c1050ad` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.188@sha256:f9474357b45e75e311910713b42c455dea4f93314f1bb1a81421b5414acecc15` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.188@sha256:e677318f1caed4c68869b7f3d4d14a52630a59c790625ca46a098d7edce55e1c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.188@sha256:2ea55f5d6945ae10f1fab50c7c961dc6253dd3c96e9eb06a0277fdf2dc38ca6f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.188@sha256:91dcf8527362101caa79a38853c6be84e95c33cb8fb94ee59b28d8f98ba106aa` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.188.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.187

<!-- source-commit: 14d674baed2aa18ccfc5cba82f32f59af7e09b52 version: 1.0.28-develop.187 -->
Published 2026-12-30. Archive SHA-256 `6f4c3d7ecfb0abe2640316fe83e65bf26f9e68e249ffeb9789b0b33fdfd50cd1`.

- Change: Keep every key of a date typed after the date message (#615)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@14d674baed2a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/14d674baed2aa18ccfc5cba82f32f59af7e09b52)
- Changes since 1.0.28-develop.186: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/fd0158ee0be9610726d153d98e63d4dc7ab3f741...14d674baed2aa18ccfc5cba82f32f59af7e09b52

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.187@sha256:2218e2d458f8ed1e49fa889454df96354196f5202f91c7842a9c4c7fb3c69df1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.187@sha256:061c409c4b9223c6152809e873b5ef99f6d50ceec24cfa89e40fd3d840f6b413` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.187@sha256:6397d271c8ea327b0602889e14d128ea18b95f9311c56f5a5dd376eb683986f6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.187@sha256:6397d271c8ea327b0602889e14d128ea18b95f9311c56f5a5dd376eb683986f6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.187@sha256:e4906fea048f59d8da553c3da0a1aca59401185c56be696a3fd49e59dfca322c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.187@sha256:682eff89198f42ff9aa1f963c1033bb1b731fc97d2eb472a6cf0caf87bc1e544` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.187@sha256:53e97428404b76ad856619513a7503bffa612c7038ecc892eedd1deaf9bc8626` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.187@sha256:8eb18ed88b219eb0be7ac74f86aaa541d1056170545a04a7987fa9aae6d2ea2d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.187@sha256:b290a9da6c34ab185c813ee89c51add06690f7f48e05ad72df5865efd3caded8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.187.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.186

<!-- source-commit: fd0158ee0be9610726d153d98e63d4dc7ab3f741 version: 1.0.28-develop.186 -->
Published 2026-12-30. Archive SHA-256 `79b87c3855fa79af48988693b4abdf7a985646e03e0d16961826c8f63fdae396`.

- Change: Read the masking rules from a JSON file and fix the upgrade test
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@fd0158ee0be9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/fd0158ee0be9610726d153d98e63d4dc7ab3f741)
- Changes since 1.0.28-develop.185: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e038203b88acc35bddf0a712259c5eff7ebed83f...fd0158ee0be9610726d153d98e63d4dc7ab3f741

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.186@sha256:d22202cba49c14660d6b104caed7d0b2b33e04bcfe9c7a9b4a4a6fbf964b651f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.186@sha256:6fb981b3d7a27ed09f8a052ab88472dd40c73bd35984b912f829e46afc7fe98a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.186@sha256:74cf741c11777f480a4d555ab556d9881b599581418cf96bcbbcba8175675258` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.186@sha256:74cf741c11777f480a4d555ab556d9881b599581418cf96bcbbcba8175675258` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.186@sha256:a168c56043f65988442afe04ad2f45314d0a009de68e0dd4653eb33f2cefe134` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.186@sha256:522a1522304f85f28774721bdc13e329b6cf4b48ec368da83b89b6d257e7444d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.186@sha256:18b0343cd8d331cbd9f79e6863df57a481042eb87d02b7557300c832284ac273` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.186@sha256:3b18de0a7a17cd7fa53421442339cc595d7add807b0de41b83f1499ff142bd01` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.186@sha256:a34e18bbc91495c8888b9654342d30947cc2fa7305d65a43751e8dbf7e201385` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.186.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.185

<!-- source-commit: e038203b88acc35bddf0a712259c5eff7ebed83f version: 1.0.28-develop.185 -->
Published 2026-12-30. Archive SHA-256 `ba4c21d08e3b724cd14a3e4179aae0b174d7e2d1ff86b1457e2aebabf468398a`.

- Change: Keep the second click after a half typed date in an empty field (#613)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e038203b88ac](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e038203b88acc35bddf0a712259c5eff7ebed83f)
- Changes since 1.0.28-develop.184: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6389ad52daefb37ff319d7a1b77b1e7edd344e92...e038203b88acc35bddf0a712259c5eff7ebed83f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.185@sha256:3cfe5fb7b6364a980fe43e0f22b43517efb32dafd78d7fbb9c2b36dea5a2bec6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.185@sha256:b0032792cf3789a2847467d1d487d89881bf437be2c6df96461799795cca6a92` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.185@sha256:76c8b5c338d7c0b27b36ff142eb8c394001a0fb12a871a2fa35736337c72faef` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.185@sha256:76c8b5c338d7c0b27b36ff142eb8c394001a0fb12a871a2fa35736337c72faef` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.185@sha256:243cf6e2fc37119b4c5911a616c4d8cdab85cd5f6b89a7237e9939a1831723b2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.185@sha256:b50cff701ef357c54df3dc4d2dbdb7a957479c5eed6a1440d6720cdc146a412c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.185@sha256:f4d1e9e1f4cdcb2e6e743b86077a34986f3d850a2aae49f2b74c7b86062cb717` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.185@sha256:b4709b2efbdef3eefb76a07fe79df4141ab1a329f5330ad7c01a9c35112bc80a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.185@sha256:e24eeab2f14b4ff55e3bbed0ffec4bab5859d5809cbd7e68b422d90f6c2072cc` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.185.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.184

<!-- source-commit: 6389ad52daefb37ff319d7a1b77b1e7edd344e92 version: 1.0.28-develop.184 -->
Published 2026-12-30. Archive SHA-256 `d392f1e1cae219256abee15f425a709adca768c92ee2a0ae3cc21e29fa0d026b`.

- Change: Dates: never save a mixture of a stored and an unfinished date (#612)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6389ad52daef](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6389ad52daefb37ff319d7a1b77b1e7edd344e92)
- Changes since 1.0.28-develop.183: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/99f7651c9547b9c3abbdf175650bb2cbbb66963d...6389ad52daefb37ff319d7a1b77b1e7edd344e92

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.184@sha256:bb3a75e017a4b43f4580574d94e3238f7bf59331d6e07f5bf5d57e7d5851fa2c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.184@sha256:6c85d68c3ff29c8d2399ede3c0fc76fca8bc04ef87a724116fed71eac6350bcc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.184@sha256:13718df4a472d270696b42b732b9e4c81df2435196d8dc0447699e9f72e9ea0a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.184@sha256:13718df4a472d270696b42b732b9e4c81df2435196d8dc0447699e9f72e9ea0a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.184@sha256:429248ab1eeb0d080dbf83dacec0248c381db7a4b2bb2eaad073072d96d97457` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.184@sha256:c9fe23d4563653668deb5b267118c61b41309dc32b047e5bc39de9ba8da763ac` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.184@sha256:9ec8e6b352d47ab2e1fdaf7185af59401cae73c8da3f873415f1f4e250ba6730` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.184@sha256:ef1686ae92cb0ad1d7d86215a2918dcc7018df2a73765cf66f55d9c426fc6717` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.184@sha256:403d1a800a1400a5386194740bcdd994c86375140649737147ee5d6f408a8152` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.184.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.183

<!-- source-commit: 99f7651c9547b9c3abbdf175650bb2cbbb66963d version: 1.0.28-develop.183 -->
Published 2026-12-30. Archive SHA-256 `4a8425a7697a17d0ed75c21109f18b6dd673d5d426fe281c888c15c75d04cea0`.

- Change: Dates: a stored date can be removed again (#611)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@99f7651c9547](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/99f7651c9547b9c3abbdf175650bb2cbbb66963d)
- Changes since 1.0.28-develop.182: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6bd21b1ec167232a574bdc9b3dfe5021abb5846c...99f7651c9547b9c3abbdf175650bb2cbbb66963d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.183@sha256:12b693f5ff8e2bb925372799e3bf4aa0a0db8ba52f0b3619e54206fef4c9b8c6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.183@sha256:72881beabeae4d7e4d7a8626cbbdeb2d47c360f27ecd1c1dca8f740d346b4104` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.183@sha256:ea9036379b367956d25881ed6edd176c4b50cda2c36eeeb2eea415a4fa82118d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.183@sha256:ea9036379b367956d25881ed6edd176c4b50cda2c36eeeb2eea415a4fa82118d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.183@sha256:00b2e3af6fe18b22294131ed2a693a3279a5ffb624ece53d5161504c2070b08f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.183@sha256:56d8c3b0b57f6734f0a3e65cae4b5d16d55c26665e1f56cb0e4cdc76844367a5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.183@sha256:9feedc22ac7c222b873becc8d30dc7ee942dbc25b2b56e0251258e7bd8da0379` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.183@sha256:b89ea5d394d76f6ab65a4d78e954a032afed04fab4b30f7fb3b0cfd60e6b9ef2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.183@sha256:ffc87a05848a9701bc8c82fa123845599ff8cb1ed5973e39b0a5ac30c3e9cc6a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.183.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.182

<!-- source-commit: 6bd21b1ec167232a574bdc9b3dfe5021abb5846c version: 1.0.28-develop.182 -->
Published 2026-12-30. Archive SHA-256 `d43bf4b1d8856d562f169cc418c27d30315d07a21026b60d0d6ac9c3f852700b`.

- Change: Keep a stored date when a typed date is unfinished (#610)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6bd21b1ec167](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6bd21b1ec167232a574bdc9b3dfe5021abb5846c)
- Changes since 1.0.28-develop.181: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e840e22e57027673b3c63c6172a79023d9291c14...6bd21b1ec167232a574bdc9b3dfe5021abb5846c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.182@sha256:880c13ba7fffd1d67d6191fa2672815b5343d856cd846f791a33a6cfcd5da3ff` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.182@sha256:10b9bfb702ef9f7db25f72312f8f97c4ee3fb39711967125f0e5c65b4966cc00` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.182@sha256:17820d0cfb129467ac2d3f24b8638fa3f3226f0c8672d538d2c8c76f61d1c7a1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.182@sha256:17820d0cfb129467ac2d3f24b8638fa3f3226f0c8672d538d2c8c76f61d1c7a1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.182@sha256:bf12267ae3e7c454d2b6c7f495d50a5c331e6b49b80e192a31a73cce0980a394` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.182@sha256:997d39033f5bbdbc8b67660a58a1ead1d69bab5d134ee39fdc236bb401251fef` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.182@sha256:32d90889b152ce2dc410c12026934d53c0207b954a444010b1dad52c943ea1a9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.182@sha256:4d23ddf44535a17db6b03fa9e64c8ea9bc950a0f0e6aba5d784c953b4f4888a0` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.182@sha256:39dea4f5c40738f9976f696cbba63af49041e7c51960595d199c378608284e1f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.182.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.181

<!-- source-commit: e840e22e57027673b3c63c6172a79023d9291c14 version: 1.0.28-develop.181 -->
Published 2026-12-30. Archive SHA-256 `3710972bf2c37eae8706b1da0de18e42f9287b814c323d7c2512588f304bff87`.

- Change: Show an area sown or harvested above the land area at the field (#609)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e840e22e5702](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e840e22e57027673b3c63c6172a79023d9291c14)
- Changes since 1.0.28-develop.180: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/49e8737d63e5a23a965635e6607e2e99d412364f...e840e22e57027673b3c63c6172a79023d9291c14

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.181@sha256:192fc0717601cb9dbbcb7473df81ca76543fef3af3ad975546fbdf922f27e506` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.181@sha256:e616b4690340f5cc138264f506093e0435ee569f79c5d70869de162451daf4aa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.181@sha256:6db5bab9dbef804a21b50a4947c361d645c4a901e671a4265ee78fafd01d2375` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.181@sha256:6db5bab9dbef804a21b50a4947c361d645c4a901e671a4265ee78fafd01d2375` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.181@sha256:9890f585620db349ff8613a4a621b45f2208bf656e0c1496c839859175f79fe3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.181@sha256:eccb7bafa81d412e6b93757552dbbdbcf6090ec3a1c243be1730d25a8819deb9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.181@sha256:0eb2bf75b57d726f1877d58c083d5704091a36b61ca1a22169212a57f537942f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.181@sha256:0c0bb4b132d0f7aa4bba5ec749ec0e8e7ebb9b1b4e209339de31c18f1c242eb5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.181@sha256:c4266bdc456ac1f2f1674f9c9cc6a69c813d14a9a33b6abcd2113ae4e2183c2f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.181.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.180

<!-- source-commit: 49e8737d63e5a23a965635e6607e2e99d412364f version: 1.0.28-develop.180 -->
Published 2026-12-30. Archive SHA-256 `6fae89c36216dcfcbd2176fb3efa0e28e8255b1b1210ea80370c32095d8a2ab4`.

- Change: Estimated crop damage: accept the same numbers on the form as on the server (#607)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@49e8737d63e5](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/49e8737d63e5a23a965635e6607e2e99d412364f)
- Changes since 1.0.28-develop.179: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff...49e8737d63e5a23a965635e6607e2e99d412364f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.180@sha256:e3d494363f8ae886080fec3c95351b5dc3fb55d6293cc3fc7e3bae227b8a83fe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.180@sha256:4667795b7fda58c2431541494e40f0beaba512f929460eeeb7ab6d1b57872cc4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.180@sha256:a561558e23aca28ff5439a4051097511eb5b6f5b2b80945949088f4d288060ba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.180@sha256:a561558e23aca28ff5439a4051097511eb5b6f5b2b80945949088f4d288060ba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.180@sha256:fe39e60bb32331e1a085dfd9a479a5d7b1e0f8c13c21dc9ce2ee3bbe8a44e6f5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.180@sha256:fe78a74fd08bc45dfb83e7a267e003a148d1b63408297ac5279a87a7910248cd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.180@sha256:fba5bd919deee81b9b3f6212057c4137c0e96138bfb63b0a72c3d548683b761e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.180@sha256:2301205c69947f1c1c2b4f268a0d249ed5264f186f439d56e011b11a5bb69139` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.180@sha256:7fa2fb12cf837050339aae5f9e2e93b6418e8457e7d24e42eb6136dd512aeae3` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.180.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-develop.179

<!-- source-commit: 1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff version: 1.0.28-develop.179 -->
Published 2026-12-30. Archive SHA-256 `87e1a1db4b6c10be0f15d3d19fc34106fe1d61e20d1f937b5f0b6ef016c1495d`.

- Change: chore: bump release version to 1.0.28
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1f9f0602e1ce](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff)
- Changes since 1.0.27-develop.178: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/40c323809c77d9db63c13acd37c181129d63f51c...1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-develop.179@sha256:1de23128d3b353ff71ba2242205e374a49abe8f951bc12d9406ad789d234e0e5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-develop.179@sha256:0ba1c7eec3658bbd62676121f39b97dbcc507c12876d675e761c56ab5e05020f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.179@sha256:442950be263307b162aeea8bc716f4b0d135336270de82fc79fd4b06bbd2d8e7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-develop.179@sha256:442950be263307b162aeea8bc716f4b0d135336270de82fc79fd4b06bbd2d8e7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-develop.179@sha256:4636a3ff06da63035a97e2b86f33da755b3b01a40a7350ed4e62b6398b78ecf3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-develop.179@sha256:4591e2da9040f9ea8a8406e974ab48a51240754c3c2490fe5433c4b51f23c783` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-develop.179@sha256:a1da631bbbdc5d1b61fa25f2f0d0a0cd3a20699e5b9d79e0a350393d5fa2aa2a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-develop.179@sha256:3f3bea1c357d4f656d2d52246f5ed4468222f82f603c3e2b2f07124026d269aa` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-develop.179@sha256:c6b17113631d6f48c6f1264ec25ef90ef05de21347b19774f64fb92a32ba8d47` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.28-develop.179.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.178

<!-- source-commit: 40c323809c77d9db63c13acd37c181129d63f51c version: 1.0.27-develop.178 -->
Published 2026-12-29. Archive SHA-256 `a547631588c4dbd326abe260b1a2e9057be6580e9b4f0b43979c63fea371ba86`.

- Change: Answer the short farmer changed message with the reply template already seeded (#604)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@40c323809c77](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/40c323809c77d9db63c13acd37c181129d63f51c)
- Changes since 1.0.27-develop.177: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/46dfef8d9e0c4337495cc70bb9b8f881d35a311d...40c323809c77d9db63c13acd37c181129d63f51c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.178@sha256:91345bad40cc44c4e7f2659acb1e206c5b730eb826edce84e3efc921ec076d3a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.178@sha256:8aa2dca3f11553b6f2e58ea78f72a80e83b5a06c21ece09c83493cde75d36ac1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.178@sha256:f6179c7b6d77694b839e124b5651011b0fd3106f6c48f71341f7f48ec3bea0bb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.178@sha256:f6179c7b6d77694b839e124b5651011b0fd3106f6c48f71341f7f48ec3bea0bb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.178@sha256:eae8fc7401c2448424588e0a22dec45053d84b36944a9bbcf360207f527427b2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.178@sha256:6d5c17d9bccba5d4fb08cff47d4bc8b023609a63cd2c32514a776e612e894c6c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.178@sha256:ebe763d170b287fa190bbe50a2bebaaeec8f724761ab4622b4161d8eb87b7ec5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.178@sha256:0946506ee8401ca853bb0407e871fdce5c769ae3e6b8b1cb1cf84e9189d79c91` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.178@sha256:cfe9b4eb6bd5e4744bc9e2620a9b93f13e9a5f0e02e4b7ec3fe0dd00e6949e13` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.178.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.177

<!-- source-commit: 46dfef8d9e0c4337495cc70bb9b8f881d35a311d version: 1.0.27-develop.177 -->
Published 2026-12-29. Archive SHA-256 `f9135d1a52e4dfb61b5f48d27829a9695519124a96780526807bb27b892e9336`.

- Change: Show Start date and End date as columns in the crop tables (#603)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@46dfef8d9e0c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/46dfef8d9e0c4337495cc70bb9b8f881d35a311d)
- Changes since 1.0.27-develop.176: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/29c80fa1a2f293afd56587387fe5d40a992a9bc1...46dfef8d9e0c4337495cc70bb9b8f881d35a311d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.177@sha256:39f4b9748a9a511696f0509b3f0fac1a4d1928dc2143febf99291489497ae812` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.177@sha256:ff5574b9c1cbd94b706933409559d7b997985394b48b46ec8766cfd8f1b4b382` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.177@sha256:fb0b215163ce1b29ea224854c1cf9f5a1ead9a7cec6edc9817dc21da0b12352e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.177@sha256:fb0b215163ce1b29ea224854c1cf9f5a1ead9a7cec6edc9817dc21da0b12352e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.177@sha256:2c1e3967f895a5441a17807762b394af488a4f6ccac9b9866e10d5cedf264b3b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.177@sha256:2968a8e86ca6af509c72312cd9985850f22285d68c94247c9e50ace9a3a69ad4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.177@sha256:1e27f76a6b5f17d0900c9b2bde3eaf1f380aaf583fb837196073d317f5a13240` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.177@sha256:57990ddf95973fd2e2a564d2d138c588e8d915921bb15dfc2f2880bb0b42479b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.177@sha256:ac8aed2d23ee97d3d6a79adc8eec85692746c0ec2dab6cc5977dd9e2d4932680` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.177.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.176

<!-- source-commit: 29c80fa1a2f293afd56587387fe5d40a992a9bc1 version: 1.0.27-develop.176 -->
Published 2026-12-29. Archive SHA-256 `429e6dc8a7d877575b2c5a94b95079bafaf03299f96b3bbf7d4ddc7a8407ea38`.

- Change: Refuse negative quantities and losses above 100 percent in the row form (#602)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@29c80fa1a2f2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/29c80fa1a2f293afd56587387fe5d40a992a9bc1)
- Changes since 1.0.27-develop.175: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/83495d727270ecc7b83217ef5fa3b2a1a8056f07...29c80fa1a2f293afd56587387fe5d40a992a9bc1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.176@sha256:787adcb9fae9663f23065ac4548f789e45b5a71ac2d8602906f3eb836a64e566` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.176@sha256:cd3f7d40e43866c4dc141033530f98c704afb8d2532b0e80c40c646c4b5db3fa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.176@sha256:3b22abba5fabf9764bce4b7e2497538cf09964953c0e8dea37e211f917dac676` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.176@sha256:3b22abba5fabf9764bce4b7e2497538cf09964953c0e8dea37e211f917dac676` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.176@sha256:61ea5c77a058ef375daa3e66fe78bed31842e7c4aaed0a17da128dd15579e755` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.176@sha256:438d512d7bfbba0f6cf8c8a49a1b95f81d8128ae66624daa9b00229fb108666c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.176@sha256:ed25e0eed6a845947a6708b4c2e9cadd3cbf68a207cf6a70fca92214774024af` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.176@sha256:ac66fc1d8ab1b9b13dff0c4158d1a3a4894b28f68e8b431c9cc26908497aea24` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.176@sha256:bbb7cf7d4a8c84acd107358ec64f65bca52e6c0db8154a7036e4772bab204715` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.176.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.175

<!-- source-commit: 83495d727270ecc7b83217ef5fa3b2a1a8056f07 version: 1.0.27-develop.175 -->
Published 2026-12-29. Archive SHA-256 `d9ea1a1962902ff2df5941f0c8c02ccfca064c9fdfee545beb8c975b6c0361c5`.

- Change: Say in the heading that a Farmer ID or a FAN is required (#600)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@83495d727270](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/83495d727270ecc7b83217ef5fa3b2a1a8056f07)
- Changes since 1.0.27-develop.174: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e73097018e614344ecf0ce261d928048b4eb0b5c...83495d727270ecc7b83217ef5fa3b2a1a8056f07

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.175@sha256:b5997e945bcf3bd313c10b8a498096654eb436653605a16ee306012911a8109e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.175@sha256:9cfe8330984562501d9936419ba6e0b82a1e2f815d46ee0725057ec6b2f41108` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.175@sha256:2209a689656155e437785ecd8420ddabbc058cabc66d002fd2c9bd0cf7c7c86f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.175@sha256:2209a689656155e437785ecd8420ddabbc058cabc66d002fd2c9bd0cf7c7c86f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.175@sha256:9e855b665d6b6a2c91ae8cc0b8ef02a105515190a2d22d53216f681f8271d355` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.175@sha256:4f539bdb3ace887130c6a82f0927e6289866a7c0e4ed11b0c350b0e06af9fe50` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.175@sha256:6064d30dab8213f7434d714b60c4d7efd1e1cda18a5c3593b211d24ced4591da` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.175@sha256:151cfaced73f67fa3bb1e9ce9e146d64b92f5383e4c4e48afb7a22b528e0cf20` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.175@sha256:f00ff1e98d7a7f36e676c3596b3a49d61f3c47e11b99f1a6956ba84a363a7355` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.175.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.174

<!-- source-commit: e73097018e614344ecf0ce261d928048b4eb0b5c version: 1.0.27-develop.174 -->
Published 2026-12-29. Archive SHA-256 `e82cf975a404af298406f3f385fe2b61201709f64691872c2bfbfa40eb5b8839`.

- Change: Show the farmer's estimated age in the identity section (#599)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e73097018e61](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e73097018e614344ecf0ce261d928048b4eb0b5c)
- Changes since 1.0.27-develop.173: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d514ab3fc321627c2b53dacab29ec6bf8e8a007b...e73097018e614344ecf0ce261d928048b4eb0b5c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.174@sha256:24e4fef96d72c9b42aecc0eed33280fefd42dd7838163dc04a9a2a4b07d09ee8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.174@sha256:a25a964b7703a5b9a46a38e68991a3f1e27ec6b5bfa5389d19ba62a6e69aa432` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.174@sha256:908b4dd1fe12769c8383ae4aa046fec8bb52908fc28e1e6c93ab17bb12c56261` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.174@sha256:908b4dd1fe12769c8383ae4aa046fec8bb52908fc28e1e6c93ab17bb12c56261` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.174@sha256:2f01c86113eebdae5ce08022b1cc607f716de5e9eb92db386e474001c71e66b8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.174@sha256:407d109caf0ca3eedfde7ac7d7fb7a04edf503ea55c2862e0171c1cb02a528c7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.174@sha256:4b82d913887c15f01cfc4343197e4883c3d1c730c216efda06a2c06bbc790978` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.174@sha256:8c41bc7186f5178e79e48c986bb26043ef991800c12eed3479c30f2af4ca44ee` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.174@sha256:5b726093ad938138c9034268f610270d2c3337edf754d109704689383231fc50` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.174.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.173

<!-- source-commit: d514ab3fc321627c2b53dacab29ec6bf8e8a007b version: 1.0.27-develop.173 -->
Published 2026-12-29. Archive SHA-256 `259cb1ba04ac0708d28d66f8f7df0af86631f3e7cbfb77378df26fe3d98d1d5b`.

- Change: Run the language test in the checks (#597)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d514ab3fc321](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d514ab3fc321627c2b53dacab29ec6bf8e8a007b)
- Changes since 1.0.27-develop.172: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/79cb578c943c9772256c43ec50324c33e8f0c24b...d514ab3fc321627c2b53dacab29ec6bf8e8a007b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.173@sha256:7be3a8bc7ff8ffd2f8e484523331fa7f5bd4c4a8f934ff0641f5f7668c5cd73b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.173@sha256:52a07d551ccae5b1a73cceb04b5d71dbc93b7d3922263db60f8767eeea28b848` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.173@sha256:0077af01a88dbc6c082ca7fc72bd35d18a3eebbf7337cdf755a04518f51e3c11` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.173@sha256:0077af01a88dbc6c082ca7fc72bd35d18a3eebbf7337cdf755a04518f51e3c11` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.173@sha256:02fb9398132ae3a271cf056522decde66ce67d66e3e42092e9b43f2a3bce3c22` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.173@sha256:12274c5b21e654c860e032ea1f1e9c66511dedeab544bb196a5b7c19c8b57ea5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.173@sha256:88dca9980472b69f2f99481b5bf3c5f007f858ecbae3e77959fd698441613b8b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.173@sha256:14c43b443e3498609a4977d750093c8cb61d125b543189804f37f24f83b9bc1e` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.173@sha256:04c9d1e82fb05227c8239da065eb1df907eef912c806bf477afa768da07db007` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.173.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.172

<!-- source-commit: 79cb578c943c9772256c43ec50324c33e8f0c24b version: 1.0.27-develop.172 -->
Published 2026-12-29. Archive SHA-256 `852e502b9c067e923c684df5b51c53b483b4e58021ef90b607ee514dfcaae42a`.

- Change: Verify celery worker and beat import the intake hook in Images workflow (#468)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@79cb578c943c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/79cb578c943c9772256c43ec50324c33e8f0c24b)
- Changes since 1.0.27-develop.171: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5d5767c7ba361d85e507489b0d554b558fe353a0...79cb578c943c9772256c43ec50324c33e8f0c24b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.172@sha256:8c9e56dea68cdf39e99124bf743d2400c3f843d78da46ed3359066c6e9ccaaef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.172@sha256:aec532ccab268e47e974eb060d69e43ebd761ee3baaef188e027145e56ce25ef` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.172@sha256:a62919d9ca370ac389260b9fd9e008178938f9c5087cf010fd4b0290f7c8e038` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.172@sha256:a62919d9ca370ac389260b9fd9e008178938f9c5087cf010fd4b0290f7c8e038` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.172@sha256:400b3d28ccc70daaaa4aabb15cf77a067ffdedfa5366df2cee539d18f850e9b5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.172@sha256:5c2fe347cef5c50346350a0e69dc0bfb3e0167d8fbc067b33dc98554f8c7a4c7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.172@sha256:6a2df9f362d8cdf32957a8457e2d6fa715e176218698a06862e569a9ba9a3bed` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.172@sha256:e4262276b5abc478578e2c49069bbbe3b8931247eefc50874853a89b34c8903a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.172@sha256:41102da2856a7ef225eb72ce48f2d109f8f34c6ca867925f766840a7bfaeff02` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.172.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.171

<!-- source-commit: 5d5767c7ba361d85e507489b0d554b558fe353a0 version: 1.0.27-develop.171 -->
Published 2026-12-29. Archive SHA-256 `195d8107d1e72d842998eb07f4359798d8c3d151f7b48a7dc351e0a749beb6ec`.

- Change: Add the missing common words to the language file (#594)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5d5767c7ba36](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5d5767c7ba361d85e507489b0d554b558fe353a0)
- Changes since 1.0.27-develop.170: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/40c4ebec9e5b57f43e11c361e0de4ef1a8c1aa2b...5d5767c7ba361d85e507489b0d554b558fe353a0

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.171@sha256:90d057cd83118b1095b07470d5e8afcafc399391fba7e1a2216ea11c233f7bd6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.171@sha256:dd28e451dd1c237007e2d13af61c3c1d015e304a36a892d3db20e15554153ff5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.171@sha256:b13776dfb8e37db40be237cdc47e25c18c187c963090b2a73eef8cc365e6f0a5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.171@sha256:b13776dfb8e37db40be237cdc47e25c18c187c963090b2a73eef8cc365e6f0a5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.171@sha256:fde7dc266073c1ac3c4a22321fd86828ebf17fe14cf2e046e5edbe220364c8c1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.171@sha256:92d0b07d3dd65dd884567c07a3d9024c65cc432a1870e9c438d01a0d2f62ce93` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.171@sha256:1d2ddf88070766d7977d9b77f45a9538db3c5f626dfbdf02bd88b0bad9a172ef` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.171@sha256:2952bb6cc4dcc99ba4aaf229852f6bdfedf5a4de30e342187006b3bcbbbc1408` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.171@sha256:5fa6cfa1577a991ce298557622735bd3ef06423f7295dda20bf46fca811349f6` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.171.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.170

<!-- source-commit: 40c4ebec9e5b57f43e11c361e0de4ef1a8c1aa2b version: 1.0.27-develop.170 -->
Published 2026-12-29. Archive SHA-256 `9089275025708c0a4bb80cddb95f8031ace98587b03f828e028c7c0c443348a1`.

- Change: Farmer lookup: no required marks on the empty form, FAN help text, clearer import column (#591)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@40c4ebec9e5b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/40c4ebec9e5b57f43e11c361e0de4ef1a8c1aa2b)
- Changes since 1.0.27-develop.169: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/927331368a66e8a94b6951aa9538dd59dc1ab936...40c4ebec9e5b57f43e11c361e0de4ef1a8c1aa2b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.170@sha256:be6630ff35972cbe3b7e39fc4ea65df6abfd892cf02b7ed0527799ead60f708f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.170@sha256:8c53ed51df7b758092089a23fc0e45f83456d009df40f1abaf04fd32341f44d8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.170@sha256:8de88aae50ea2ad30e3457563c09d24f23eb7a49f57ae88f15e3a5a7246bf93f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.170@sha256:8de88aae50ea2ad30e3457563c09d24f23eb7a49f57ae88f15e3a5a7246bf93f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.170@sha256:64c55eef48b6177d744332822ae77a98464111075423c589da70022cda4849b5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.170@sha256:8cdef2d85b563c3180acacf7a44307bcd3f0385651fd0ab2e6544be3b2328c04` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.170@sha256:c5aaf28cfb93acb729b80c2259e21066fc1de9f42672008c8aaed634bf524482` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.170@sha256:1c73d3b8a56ec14b31b8c43f41cc6ad6e871213cc708e7ea551ad9deddcf6c52` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.170@sha256:1f719d3d7a7be7b77cd505f5ef13599053959b163b943ad44a20250a00e2f0a8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.170.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.169

<!-- source-commit: 927331368a66e8a94b6951aa9538dd59dc1ab936 version: 1.0.27-develop.169 -->
Published 2026-12-29. Archive SHA-256 `c808f743a7225cf48e696f2defd83912cb8ed596aba005082cfb11fc904fb179`.

- Change: Add a manual promotion workflow for develop, staging and main (#593)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@927331368a66](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/927331368a66e8a94b6951aa9538dd59dc1ab936)
- Changes since 1.0.27-develop.168: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/93e381fb8512d1265638288f122ba0bb8f93e5c2...927331368a66e8a94b6951aa9538dd59dc1ab936

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.169@sha256:839a092ba97066b620a3c615c027bdad4dd7f0bee4f9351e91f3192c5116017b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.169@sha256:00723491a76dca02bb3616c2c5b2c55a6f7743dbb2c93effcf2ae60400538fc0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.169@sha256:2d26e51de9de6e7e91f041c16d8e367309acc5f8c4f431a23ea7c5126d8d7988` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.169@sha256:2d26e51de9de6e7e91f041c16d8e367309acc5f8c4f431a23ea7c5126d8d7988` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.169@sha256:d9bc0787d83fc651ab9c34a85a327a404489d0620d77bdcd4a5d1d0c5d3448a7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.169@sha256:2e1356292ee51d5a6fce1b63edd1fd2c331d915ccfc22a158b9077084002e97c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.169@sha256:59806a01d138bade27f448e77907f3b95593c8be56d62a948472aabc48293e6d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.169@sha256:4068b7c8a1bb2a6a774303b2d348c099e74adfe1eb9666d8194d36dad193b9b5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.169@sha256:9224a7830da8469310a90b1bba9acba3967063d2e81803c04f6d88ca17130aa0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.169.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.168

<!-- source-commit: 93e381fb8512d1265638288f122ba0bb8f93e5c2 version: 1.0.27-develop.168 -->
Published 2026-12-29. Archive SHA-256 `5965148a66f349bb0e5561bab265414a1509ebf215edc5a1bea9321011a2bb26`.

- Change: Merge main into develop (#588)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@93e381fb8512](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/93e381fb8512d1265638288f122ba0bb8f93e5c2)
- Changes since 1.0.27-develop.167: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3c79f5c824ca9fae581dc4c7d8fd12d315dfdf1e...93e381fb8512d1265638288f122ba0bb8f93e5c2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.168@sha256:15efc89eea2d314df7291af5857aedf2e6bd8ecd6630b5218b02344632961850` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.168@sha256:73bee2d90a63394c5840e6199a38f82adf846e67aad1205d1983af6184fcb0ba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.168@sha256:0e0163f08430d553fbb33ae400a49a787ad62ddaf71c94b8753575eea4187086` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.168@sha256:0e0163f08430d553fbb33ae400a49a787ad62ddaf71c94b8753575eea4187086` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.168@sha256:cbc4565630255c84c501cc99d60c47d20db5d1f9277dff58e841237e300fa898` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.168@sha256:0b4ef18c72ec62b51d70a5a2e63001ad1c048733f58322d1f38588167302ed5a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.168@sha256:aee747c90a83de7911defd02f34c280bb110e55c4b868dba59bcc001357179e5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.168@sha256:c52aec2047102c37fb64c529a8aef38fda311dc93b914a9775299c4c8c6a05b1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.168@sha256:9cc4de1a2d4717c613f7e9b2e94a4d6a5cc0b5b5c9fd83e24398924b6715821c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.168.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.167

<!-- source-commit: 3c79f5c824ca9fae581dc4c7d8fd12d315dfdf1e version: 1.0.27-develop.167 -->
Published 2026-12-29. Archive SHA-256 `cf3fa26fecff320184a8cd658e1718367d1710941104bdda780112ccdc871421`.

- Change: Merge pull request #587 from Centre-for-Open-Societal-Systems/ci/rc-charts-main-channel
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3c79f5c824ca](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3c79f5c824ca9fae581dc4c7d8fd12d315dfdf1e)
- Changes since 1.0.27-develop.166: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d8e4f6f8fabaaffbac3583295a92d51a4d514638...3c79f5c824ca9fae581dc4c7d8fd12d315dfdf1e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.167@sha256:d7ff1291671edb04a37f5e0b4b26b6458e269a5184ed9c20c994787605cee9c2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.167@sha256:c8fd556ff39b1ab79babb920aec72723d28651229f2e5deeebcce32ebfa784a3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.167@sha256:33c017c89af908d493938bcdecf8d085e0816bbe791f22fdc3004da9d0952bef` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.167@sha256:33c017c89af908d493938bcdecf8d085e0816bbe791f22fdc3004da9d0952bef` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.167@sha256:4015c096ad030b76bbe06f7e07d1450e42f78b50c65b1d4a83f96ee0494b5275` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.167@sha256:dda125f6776da866fed76391f9f2fcb6309c2611df3cbf2ca05c09729607c2b2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.167@sha256:74dd2a2289a16c672c52987b7c25b8fbb6957f58e8e49478d5833f4075517163` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.167@sha256:b92e6e90a382824439534d2f6b70c82ef8690ea08ee5a86ef90a10edbb7c6b05` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.167@sha256:29c765965c97650005d0e63e196c06adfe251df19d7bab635f5910afdbd78e49` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.167.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.166

<!-- source-commit: d8e4f6f8fabaaffbac3583295a92d51a4d514638 version: 1.0.27-develop.166 -->
Published 2026-12-29. Archive SHA-256 `e56e196b24d57b841e4de50e458a29fa91d78556ccc4d4787f6717daf143cbd9`.

- Change: Merge pull request #582 from Centre-for-Open-Societal-Systems/ci/operator-groovy-quote
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d8e4f6f8faba](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d8e4f6f8fabaaffbac3583295a92d51a4d514638)
- Changes since 1.0.27-develop.165: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/27d3df1902c27ed06764c193f0247560f8587418...d8e4f6f8fabaaffbac3583295a92d51a4d514638

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.166@sha256:71cfad413d5c0587f41e67aa8a8f8e688980eb37e9dcdfa4bd6e77208fb179be` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.166@sha256:6b0a588506a2b522d0cb510292089a5e82f417d459328a1e6b6f6848e956c279` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.166@sha256:861ef7164b10db28cffae81dcee3af17008ef3bc45c4a1f8dec2035d1f0b4fbc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.166@sha256:861ef7164b10db28cffae81dcee3af17008ef3bc45c4a1f8dec2035d1f0b4fbc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.166@sha256:d88b2e700489d904ddcffe16cd86ccf3438597a48ec0f6b98f1b30ec44882e45` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.166@sha256:198d84c57efc9e12a2b0843ceb973766e5a4f2752b95fd54f8770fc92ee21ea0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.166@sha256:f1fab517ba687c167713442ded34e98c4a74ed59538ce2f8dd2f0fbbbd111f16` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.166@sha256:4415437b9b19fc721a4cb8ed82b4142d776eb1f2e028752c16e9379b89b0dc8c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.166@sha256:683fb9405b38b358917f6db462483c84d04d80ad8b94007a983dd06257692bf9` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.166.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.165

<!-- source-commit: 27d3df1902c27ed06764c193f0247560f8587418 version: 1.0.27-develop.165 -->
Published 2026-12-29. Archive SHA-256 `ce7ce47a1047a6c4416ae36816c5b4c71d0cb98369842755a1d6147c612ab273`.

- Change: Merge pull request #580 from Centre-for-Open-Societal-Systems/ci/prod-pin-1.0.26-rc.4
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@27d3df1902c2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/27d3df1902c27ed06764c193f0247560f8587418)
- Changes since 1.0.27-develop.164: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2b8c587348e008801f7e7d2b21b34cb65ffb657c...27d3df1902c27ed06764c193f0247560f8587418

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.165@sha256:b2fb45128b9de45dc4a9440bb348968492d2a8f0a981b39851bac5f5b9e1515d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.165@sha256:6989bc9dc1437ef2b97b9665c698caacade4426961690b6b92ffc6fda7870793` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.165@sha256:b488a97786521d3f5c3675f5a7bbe6d2f4f5a34c1870798ecb249975a1415022` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.165@sha256:b488a97786521d3f5c3675f5a7bbe6d2f4f5a34c1870798ecb249975a1415022` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.165@sha256:38f93a0dbf655d021c9da8e83bcba03290c7108a0537c744a1863f26c60e3420` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.165@sha256:81c41a9e9889835b296f35254c1701fdd2dbfe4cc3755e9577d23d7554f31d92` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.165@sha256:c40b5219649e03017d15a4a817d586d8ead3dbc0714f02c10cdbf726c023fb97` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.165@sha256:6b224b69ee87ed83ec9f02126092df648515c610d50423df257ea9f5e42a519a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.165@sha256:b32db908c7fc33cabee78505f930506815152de0298f10ae52a988225b02a953` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.165.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-develop.164

<!-- source-commit: 2b8c587348e008801f7e7d2b21b34cb65ffb657c version: 1.0.27-develop.164 -->
Published 2026-12-29. Archive SHA-256 `1d0e87b44a95285c53f4b0706450be0319315a09fe3002d29e8d02f529ece34f`.

- Change: chore: bump release version to 1.0.27
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2b8c587348e0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2b8c587348e008801f7e7d2b21b34cb65ffb657c)
- Changes since 1.0.26-develop.163: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/535765d76ee82db14a99bf10203eed47249fde3a...2b8c587348e008801f7e7d2b21b34cb65ffb657c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-develop.164@sha256:5c159508c8a4a77726c924d35ff8054ee812dffc0e6e7736c562928119ec678a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-develop.164@sha256:82bf61a3375fc8d1208a79c8a901d6d42b1e14c6839c35a53bf0955205079f0e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.164@sha256:de68b773873790d839792af1be07a2065dcebc8ef017aa836ff0046b3c9c3977` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-develop.164@sha256:de68b773873790d839792af1be07a2065dcebc8ef017aa836ff0046b3c9c3977` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-develop.164@sha256:e31db243e8ffc1e95c2b690f321f989d090ef308ed35f1b49adeedd57cad427c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-develop.164@sha256:2acf3f5194cef1fee91a40c3b383bfe1fcabbf85b39585727b1e36b0e65773e6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-develop.164@sha256:d8d37d2d753d13cb1bbb8b0461cae3a619afa75c32aec339f534159acf385dd7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-develop.164@sha256:43f080a855923b543dbca61db06deba27074ff7eba8f0b5ded357f69eccf41f9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-develop.164@sha256:dff88ebc7e147d3c358670b823ee90b2d48844e1396ed198c130d16a5371985f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.27-develop.164.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.26-develop.163

<!-- source-commit: 535765d76ee82db14a99bf10203eed47249fde3a version: 1.0.26-develop.163 -->
Published 2026-12-29. Archive SHA-256 `abd697bd8f4cc03b2323024e961416e346cb4b53fb0b977dd68efa06d72e30c4`.

- Change: Correct the note under the FAN and check current incident rows on Submit (#578)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@535765d76ee8](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/535765d76ee82db14a99bf10203eed47249fde3a)
- Changes since 1.0.26-develop.162: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6e3dca39fde00be89376501eefb073f3f47b9fe1...535765d76ee82db14a99bf10203eed47249fde3a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.26-develop.163@sha256:612bd31249eef68502fc94b2989ca8820f5f0a3c87a213cc00b22ac806ad321a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.26-develop.163@sha256:9219d4361d8bac03bbcd63726350c72fe9ae8dc2b94cad29bcce0603270b4baf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-develop.163@sha256:073a2c16fbb342dc3a958b968097e28f7f679dd5aa85aa7c7f251a060be6c1b4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-develop.163@sha256:073a2c16fbb342dc3a958b968097e28f7f679dd5aa85aa7c7f251a060be6c1b4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.26-develop.163@sha256:1dcfbab19f2a9437a9a77bdc6d2c6062664c9e9d8334e584c90b5d85abb7b66a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.26-develop.163@sha256:09aac445face05f323a0e3400e0a3c2ef5773d4c11b9fdb5b9f4a7500212fca6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.26-develop.163@sha256:d1b7763ff02cc9ad2167943149854c2f52f47ba4f9c73d514a0434835e9f9cb7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.26-develop.163@sha256:212dcec733d97d674bc57e340c564b846c1a58e077a734cf4e20e4210fc989d7` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.26-develop.163@sha256:b5154aa1baed839f2c01a10d64be5c5d2c8d321e0f88bab58db06e2c77ff25e8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.26-develop.163.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.26-develop.162

<!-- source-commit: 6e3dca39fde00be89376501eefb073f3f47b9fe1 version: 1.0.26-develop.162 -->
Published 2026-12-28. Archive SHA-256 `8a248b764515ccecd95deea0f167f8f29dd416dbd9fa6b800d57363d52b0ec50`.

- Change: Send farmer changes from other registries through review (#576)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6e3dca39fde0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6e3dca39fde00be89376501eefb073f3f47b9fe1)
- Changes since 1.0.26-develop.161: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/84b6ae2af3a306d837f5e7262c8721f1ed619fa7...6e3dca39fde00be89376501eefb073f3f47b9fe1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.26-develop.162@sha256:ff678bca1ace768679fd4a5594899e0d6b7521257d9e2eaa22487bba7c1c690d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.26-develop.162@sha256:bb6b3efb47a8539974c2c417f7d0a4e7b2c16db773e31ff8cb8c679554284555` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-develop.162@sha256:828327632818457f4f09b85bd13f23cd453666871293a7f192bf42a6daadce90` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-develop.162@sha256:828327632818457f4f09b85bd13f23cd453666871293a7f192bf42a6daadce90` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.26-develop.162@sha256:0be3922df979b2a5d7fc9952016247088c5ed51e292a5d9ad91136454221ea80` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.26-develop.162@sha256:e88ce7eb0e92def9bb607932dfe1da1fea0a95b7a099d027dda0681dfa23c84e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.26-develop.162@sha256:98dfe90f797d01624d94a3f313880bd6a9c93880827bc3da57a141530124bfa2` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.26-develop.162@sha256:2b68c7eb445c7e8ec44fbd56647894cca02a6be1b0200ef16e6f3470121ccd1d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.26-develop.162@sha256:8030289ec05c2ac7697993891d7659db6c3f3a7ffb4e68ef1ae41371d4206262` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.26-develop.162.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.26-develop.161

<!-- source-commit: 84b6ae2af3a306d837f5e7262c8721f1ed619fa7 version: 1.0.26-develop.161 -->
Published 2026-12-28. Archive SHA-256 `f65ae03a553ef3f3317cf6c2d69dfd0818509d1a2aaaee501d87e77d5228ef07`.

- Change: chore: bump release version to 1.0.26
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@84b6ae2af3a3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/84b6ae2af3a306d837f5e7262c8721f1ed619fa7)
- Changes since 1.0.25-develop.160: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/fc2720dcd4b5fe69970ea89cff0361824797315e...84b6ae2af3a306d837f5e7262c8721f1ed619fa7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.26-develop.161@sha256:146e775a33682b25cf0a09f714b913d1a126e6bcda60b6eae61678a9d702e844` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.26-develop.161@sha256:746b3000cf88c7dc8df96362ef2abc0c13d5591270ca4add65d813309abc9027` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-develop.161@sha256:08e82dc5d06aab19f123d4c94504f708a8a421559cba37d95307e1c9bd44acd4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-develop.161@sha256:08e82dc5d06aab19f123d4c94504f708a8a421559cba37d95307e1c9bd44acd4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.26-develop.161@sha256:ca706bda2e941ae30217b1a0a1dc1e0317f12404352b1d49086f1d8aa97220ab` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.26-develop.161@sha256:f4f674309937ee9d5d6e2633ecea3193bf2f4131a49a20e0780f64d1ac6b33fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.26-develop.161@sha256:94315af23c822eb722276c9d870a526fc0420f9670846e6fd7f8ff2729808f50` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.26-develop.161@sha256:d135d002bfa7ad32aaf3d6ea72e316435ca7884117c3e0319e99b9d2f7ca3b83` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.26-develop.161@sha256:8092c7704e9adf2e427813e2680a73d45b725d5b76f102b0d334051d8084ac3f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.26-develop.161.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.25-develop.160

<!-- source-commit: fc2720dcd4b5fe69970ea89cff0361824797315e version: 1.0.25-develop.160 -->
Published 2026-12-28. Archive SHA-256 `e0d3ec7756367eb6df604eb0485964cbf55decd9e8278d886d5980376a1ab3da`.

- Change: Merge pull request #572 from Centre-for-Open-Societal-Systems/ci/main-release-candidate
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@fc2720dcd4b5](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/fc2720dcd4b5fe69970ea89cff0361824797315e)
- Changes since 1.0.25-develop.159: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0480370a61535e46d7967dd078462751717f4f48...fc2720dcd4b5fe69970ea89cff0361824797315e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.25-develop.160@sha256:1cccc39be94da59f50048dfc5ee0825bbbcc761d3d6867b32f006b889776cee1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.25-develop.160@sha256:3deb6db0af1b125e36c2a6c3f4750799d8b2dd95068095eb44cc50afa9c28b46` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-develop.160@sha256:1a12ebb29f095441af3180385d69989fc38627174a756e641ea27ac90949c4dc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-develop.160@sha256:1a12ebb29f095441af3180385d69989fc38627174a756e641ea27ac90949c4dc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.25-develop.160@sha256:608fb96891e94bf81532430623b63c1de257a777d870c125afd7f99009fdf388` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.25-develop.160@sha256:d6225a6e83a5d79a4fbbe1cca101c6b43f33773c2d014f3cd2aa91afa5ec8bf0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.25-develop.160@sha256:beb342f270660af7fa6aeed7602c6b600b1eb7d2f9793469b7d097676db43673` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.25-develop.160@sha256:bd6a1dec417005556efd4fcd3cf2b9c50f7a08f162a6b8f1cd4ac639f3d65262` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.25-develop.160@sha256:7fde1f49aee1d0b461e55e38abe05c10abfa1305b59403a3a23d582c444c116d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.25-develop.160.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.25-develop.159

<!-- source-commit: 0480370a61535e46d7967dd078462751717f4f48 version: 1.0.25-develop.159 -->
Published 2026-12-28. Archive SHA-256 `baba968a912e90cf0b8bb39a3e930ab9f866c02f24602bcf1c19d863522407f2`.

- Change: Wait for the edit window in the date of birth screen test (#571)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0480370a6153](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0480370a61535e46d7967dd078462751717f4f48)
- Changes since 1.0.25-develop.158: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/161fb95b7a430d3d26dbbe5b8ac69163e923f1a6...0480370a61535e46d7967dd078462751717f4f48

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.25-develop.159@sha256:44dce50dc64b3fb85bdde0b9349951f0eebc09102f57699c8f2cd1d92ed2b9e2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.25-develop.159@sha256:f46df60ffc6b77d98b1ad9945e81850925613ece89b4413be860c44fc0f1fdbd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-develop.159@sha256:9ecc241e3cb2e7cc7f20f18a49839521b2e6159ac0613dec15da1d4ed83353e9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-develop.159@sha256:9ecc241e3cb2e7cc7f20f18a49839521b2e6159ac0613dec15da1d4ed83353e9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.25-develop.159@sha256:0a75678cb8ebea6d4532ef7f0c7263efea5179f74be87fc0afba7ff52836014b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.25-develop.159@sha256:29e2cb379f825be687a72afe08585c73b599510723549351636bcae7e1d5e970` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.25-develop.159@sha256:d6709045b0f40872e58c1ef05b9bc5d1ec240f6d14137ec113cbec4977fe1123` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.25-develop.159@sha256:5cfe6e4f3a4bfdaf8fe9a24488b83a1c63340586dc23591896fbdab9ef66f5b0` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.25-develop.159@sha256:dc95a68313ec3e3ac68b270d8c42e0be0bf376deaefa3beeaa7a6f327d6114c8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.25-develop.159.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.25-develop.158

<!-- source-commit: 161fb95b7a430d3d26dbbe5b8ac69163e923f1a6 version: 1.0.25-develop.158 -->
Published 2026-12-28. Archive SHA-256 `7dab411fb60383415d590c0f022dd8c0610898eb151ef3815446c4754aaecba0`.

- Change: chore: bump release version to 1.0.25
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@161fb95b7a43](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/161fb95b7a430d3d26dbbe5b8ac69163e923f1a6)
- Changes since 1.0.24-develop.156: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6b063d45283342d4e8fb3e6455c144c2ae927c8d...161fb95b7a430d3d26dbbe5b8ac69163e923f1a6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.25-develop.158@sha256:5e6565c3bb5f8bbd2891fd903c162e46cec81b219184b9edfa6247f29d30c55c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.25-develop.158@sha256:7e40caa962b4cfec0c195ec16a7727d9952aa968584d54dc4ca86152a27af7fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-develop.158@sha256:9ec2442f83fa46ca45dddf3dff4c5c99558fd71bdbeab49a053017a3bf90c8d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-develop.158@sha256:9ec2442f83fa46ca45dddf3dff4c5c99558fd71bdbeab49a053017a3bf90c8d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.25-develop.158@sha256:0ae171d32c0f9f4b294800e1090253593520bbff845880d0ef2e48b763ff0227` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.25-develop.158@sha256:db3a2b43da6ada0bab64b7fa79ada296006be57d34b835b31697b9ccba24616a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.25-develop.158@sha256:9dfa9bad97539c8f4246ba3a323f1c18c0d3f31e7228f51cf8d9e13fbb75247d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.25-develop.158@sha256:4f76c6f5f29e19b41a9a5c2dd8fe05fe12cbc31719383806777220c1859a3b5b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.25-develop.158@sha256:c1388655c3c5814d9d00eea83c68bf78f15075a4e542b3cb983b259aee25df67` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.25-develop.158.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.24-develop.156

<!-- source-commit: 6b063d45283342d4e8fb3e6455c144c2ae927c8d version: 1.0.24-develop.156 -->
Published 2026-12-28. Archive SHA-256 `9eaaf669540540a44d08423aebb9e13a2dc879162e578f1da3d56c229ada8d46`.

- Change: Check Farmer ID and FAN during crop intake (#564)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6b063d452833](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6b063d45283342d4e8fb3e6455c144c2ae927c8d)
- Changes since 1.0.24-develop.154: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8670b3279dde498e6faf232ab1b5bded21aa5fac...6b063d45283342d4e8fb3e6455c144c2ae927c8d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.24-develop.156@sha256:c75339ac4571a2ac749be9b5b03fd28a30065f43950d141e21ba9ed146a0ea1e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.24-develop.156@sha256:94e0afb89b267b834e33c063648fcdbe8b2175cf4c6dc0ada8dbd6e35991d5de` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.24-develop.156@sha256:29fadb1ca85f26076c11b59ffa1bf97058f18768eeb9fe771c868918ace9a810` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.24-develop.156@sha256:29fadb1ca85f26076c11b59ffa1bf97058f18768eeb9fe771c868918ace9a810` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.24-develop.156@sha256:a5ae9591350f40e0394a39c2ef2d43a37895eee20d6bf9cdc739f0d1e2887dc8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.24-develop.156@sha256:74e62a01aeae1d28cfa87d891b210005e90b632484dd31d63cb9ddfad64ee8b4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.24-develop.156@sha256:0bcbb4ee5ea07535e1b9592f4436c1fabfe6e45358f0b3c338f9b3556490cb60` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.24-develop.156@sha256:f965f7695f8a700e205a8a80c218a0b3b5a7b0007f992e65313ff0ca1fbf5556` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.24-develop.156@sha256:ab198ed88326b9cf1e82bd623d4f3a31361a057f1e817861d7cb57b14be09eaa` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.24-develop.156.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.24-develop.154

<!-- source-commit: 8670b3279dde498e6faf232ab1b5bded21aa5fac version: 1.0.24-develop.154 -->
Published 2026-12-28. Archive SHA-256 `4565431b9f51b3468831de3b914b76f269cd00be661d0f53544b02e75181b784`.

- Change: chore: bump release version to 1.0.24
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8670b3279dde](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8670b3279dde498e6faf232ab1b5bded21aa5fac)
- Changes since 1.0.23-develop.152: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f5ce938908bc801e521bc90f8ad811a1ae4822f3...8670b3279dde498e6faf232ab1b5bded21aa5fac

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.24-develop.154@sha256:e8a474358c1cb2577f8ba93f2f276f50d4b521f310073f77093431bd61b53eb4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.24-develop.154@sha256:783c68510e893229c3ca48cac1fa21d166279658b2903a52a90984eb656ef2cb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.24-develop.154@sha256:087340a1fa1cd1602234f3121dcaace8ba8a13688e8e1293b274b39aedb3325f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.24-develop.154@sha256:087340a1fa1cd1602234f3121dcaace8ba8a13688e8e1293b274b39aedb3325f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.24-develop.154@sha256:735ca0a318d09eff9cf4110e5114496c4749a36f46bca0a9371b4454b5d5d6f1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.24-develop.154@sha256:9e6eac0622d66e1c74b32059a63d1c748478438af230750520d61d193b17bafc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.24-develop.154@sha256:cd16af4cd277a03068ae981cf67388b8551838a14a9cd9e797c513c086c8f605` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.24-develop.154@sha256:d8b4aba440e64aed7efd9a5685a7a887504b62036ae7a0faeaf77e0d4658bbef` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.24-develop.154@sha256:6b4bb83eba0cc19dbdbbac2826aac4f982c152b452148928d0bd87c1080088fb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.24-develop.154.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.23-develop.152

<!-- source-commit: f5ce938908bc801e521bc90f8ad811a1ae4822f3 version: 1.0.23-develop.152 -->
Published 2026-12-28. Archive SHA-256 `95bb7f547770fdb02542c79353b13b03f38f8813eeb227443e3c5a96c03b614a`.

- Change: Repeat image build downloads that fail for a moment (#562)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f5ce938908bc](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f5ce938908bc801e521bc90f8ad811a1ae4822f3)
- Changes since 1.0.23-develop.151: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2618486f51309d76bd285a8841f56e161bd8fb0d...f5ce938908bc801e521bc90f8ad811a1ae4822f3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.23-develop.152@sha256:3179f71b72d418f5f25a1b36255461eb15f2efe1403556af43e3692a1337e2a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.23-develop.152@sha256:2e997504e0366c14f56c437ff56e888b1046b5476515ab83029c73731bd3a0f1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.23-develop.152@sha256:116140634ba5d076b3f46a31c1e6a3524eee82db3e7579b19c58d2be955e53f4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.23-develop.152@sha256:116140634ba5d076b3f46a31c1e6a3524eee82db3e7579b19c58d2be955e53f4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.23-develop.152@sha256:038a8756d79c091abf5b70ef81ac768c45da53c249df9f57c1fe487d8ecc0974` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.23-develop.152@sha256:1de18863a490ebbb049410c0da7e80170e36df843621534a4622431ae8e04967` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.23-develop.152@sha256:a3bf1a9ad5e20b22905495bf63ac62fc1ff556616bfc6aefd0bde4e4faa4b8df` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.23-develop.152@sha256:ec9704a003f14ab2fac95e26ffdbc716dcd8798e006043d09ff6e1bb764780f6` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.23-develop.152@sha256:77c254a757309ab035850748b163f086cc51ae299295b043e5e8261df2772c9f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.23-develop.152.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.23-develop.151

<!-- source-commit: 2618486f51309d76bd285a8841f56e161bd8fb0d version: 1.0.23-develop.151 -->
Published 2026-12-27. Archive SHA-256 `c4d5fb70599ad90fef25ab834cfe0619c8acdffbdae9cd3a0d13f10b95cfc578`.

- Change: chore: bump release version to 1.0.23
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2618486f5130](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2618486f51309d76bd285a8841f56e161bd8fb0d)
- Changes since 1.0.22-develop.148: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1128dcc36a7cf0ca67b395abc4dc8a012de71287...2618486f51309d76bd285a8841f56e161bd8fb0d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.23-develop.151@sha256:13530d2949a553c68a2c7ecf4387c094ee026f01ac2939961f3512961bb454e1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.23-develop.151@sha256:76d6fc97f2cb8cd65df57efca5f9f301c2ae1d4d4c277cc2a2aefb463fbc2975` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.23-develop.151@sha256:02e9a585b116fca9a3aa7935b0c1fde641dccf8f10d5d70339950f1a44301200` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.23-develop.151@sha256:02e9a585b116fca9a3aa7935b0c1fde641dccf8f10d5d70339950f1a44301200` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.23-develop.151@sha256:d4a4c5be750db98b430e978496a0d09863582a68be6dd5ea491d5d61889dd798` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.23-develop.151@sha256:f639daaa908e5856842b97f6da18caf7f95d3b318e934aa13af2ae9646771228` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.23-develop.151@sha256:3ff9694da8691d27deda6c005935a3d168119b55af68c23e477adea5a54445a5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.23-develop.151@sha256:d89d2f67434476e77ce81fe0d39e444473c516a6f1da4027e0c9f33c92311a0c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.23-develop.151@sha256:8a26868d59c3470a5c6f86be2151d23abdb6bc98dc73f7562ac041923d74e843` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.23-develop.151.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.22-develop.148

<!-- source-commit: 1128dcc36a7cf0ca67b395abc4dc8a012de71287 version: 1.0.22-develop.148 -->
Published 2026-12-27. Archive SHA-256 `a58689db3ccd4bc49fbd301d61740ef5721285abadd4ccc428ce7c374726690b`.

- Change: Keep idle staff portal connections open longer (#559)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1128dcc36a7c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1128dcc36a7cf0ca67b395abc4dc8a012de71287)
- Changes since 1.0.22-develop.147: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1128dcc36a7cf0ca67b395abc4dc8a012de71287...1128dcc36a7cf0ca67b395abc4dc8a012de71287

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.22-develop.148@sha256:9fc05e19732366d3bb899275ec96f2115f04b46a00a0244ef6af728add535934` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.22-develop.148@sha256:017d1e15cbcb646a698376f6e61c786dc3c9a8b6fc5b5da5f05096ce7b92663a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-develop.148@sha256:e909d94462522a8a715a0de4d12df609d0d13ebeba1bdf6fcc6f6da1e7e5728e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-develop.148@sha256:e909d94462522a8a715a0de4d12df609d0d13ebeba1bdf6fcc6f6da1e7e5728e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.22-develop.148@sha256:55d8672425ded87fa09d8da782e2d2bed33f3794f1cc67320886114daa084acf` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.22-develop.148@sha256:15a081b82c9cd17d828019a5f14490d5c0078fe2fc68b657b85a134423566abf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.22-develop.148@sha256:c9263e8f35683ddb17ee31174dae62e2694f65fa06db562010b970c42b527d5d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.22-develop.148@sha256:c6807a19c4147273042e93e63350f346d3e3f4f39aa2573309af4381ae7a7701` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.22-develop.148@sha256:02022ede152bc418c793f7fb8be469cd395f83cc5edce65972d60da42cbc82c8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.22-develop.148.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.22-develop.147

<!-- source-commit: 1128dcc36a7cf0ca67b395abc4dc8a012de71287 version: 1.0.22-develop.147 -->
Published 2026-12-27. Archive SHA-256 `d7272199e44742df02c9504ddb7db84d764c00d2c8a33993a12fd03437e8d84b`.

- Change: Keep idle staff portal connections open longer (#559)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1128dcc36a7c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1128dcc36a7cf0ca67b395abc4dc8a012de71287)
- Changes since 1.0.22-develop.146: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1fb606115fe6952ea9cd4815def21d16c19892e3...1128dcc36a7cf0ca67b395abc4dc8a012de71287

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.22-develop.147@sha256:85ef5c2cc23c837399f3d2fd8e06add943222dc03422067c9832a96e6a59865b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.22-develop.147@sha256:ff515f73470d1643a612891e78776bab5930f6f4f18f34696aadf61586d14827` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-develop.147@sha256:2f39680c2a804ecbd2e98e68117be096a9f052cc36234650b649171e760e3ffd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-develop.147@sha256:2f39680c2a804ecbd2e98e68117be096a9f052cc36234650b649171e760e3ffd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.22-develop.147@sha256:c9e446ccbad5f47ee325806c6340ef451af5b98e7f2a0c4983f9ad8312217be7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.22-develop.147@sha256:d7100ca0afaa824a5b83b1d5c24617371185e8baa9da9d3a13c83491870cd466` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.22-develop.147@sha256:b9a6099b7b0d27b01d000b751420a48064f875d303a57c6b23da793f15710170` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.22-develop.147@sha256:d023ad6ccffd543f52008cd3f9876993c6e767e668abc75dbe17d01f36bed2af` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.22-develop.147@sha256:9186fef333a195948856fa3e26cd474e60de5be0922073e92174c0bd5ce5fd01` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.22-develop.147.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.22-develop.146

<!-- source-commit: 1fb606115fe6952ea9cd4815def21d16c19892e3 version: 1.0.22-develop.146 -->
Published 2026-12-27. Archive SHA-256 `6208297b357ec778fa22aa270c401dedeeeb305b9fd4870f330460458c83f082`.

- Change: chore: bump release version to 1.0.22
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1fb606115fe6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1fb606115fe6952ea9cd4815def21d16c19892e3)
- Changes since 1.0.21-develop.144: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d308417e15f623b3776a46b316cde6250d575d50...1fb606115fe6952ea9cd4815def21d16c19892e3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.22-develop.146@sha256:ef5859a7a1be90a6f5f462e918475c804473ae625bc298d02bc985931321635a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.22-develop.146@sha256:f1ff09d79d01489a799899453316fafce14880db040c67514c251610bf1c335e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-develop.146@sha256:7bedddcc5954410e68d25b9505da30d691e705c0df72583f9b621d2c6252412b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-develop.146@sha256:7bedddcc5954410e68d25b9505da30d691e705c0df72583f9b621d2c6252412b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.22-develop.146@sha256:80eed29a9480e1ba283277c07a3a658c069eac6e5bdce4e53c4b68d8786b29d9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.22-develop.146@sha256:050242369657a5fc06374c48527346f1860d681fca82ee8b29636bdb462b5a91` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.22-develop.146@sha256:1b3bdc1975a1ababd77d93173f70ff487995f62904243326d748061993566264` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.22-develop.146@sha256:245d21a304c4d9d362193668806f2a0055d573701aedfa73afe2c493055cac3d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.22-develop.146@sha256:4830f8d3e6930ab16ba61e4d1026f12ef39f740c16cf3bb3b39dc508ac65daf8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.22-develop.146.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.21-develop.144

<!-- source-commit: d308417e15f623b3776a46b316cde6250d575d50 version: 1.0.21-develop.144 -->
Published 2026-12-27. Archive SHA-256 `f988d2c3a6989230197e66f56d129e3ec0a755ebeb8515c0ca555bc5986a94f1`.

- Change: Pin openg2p-data 7c216d4 (#119): ARTI logo and tab icon (#527)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d308417e15f6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d308417e15f623b3776a46b316cde6250d575d50)
- Changes since 1.0.21-develop.143: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d0b6693f6067e50fe444387b68fc235962682bf8...d308417e15f623b3776a46b316cde6250d575d50

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.21-develop.144@sha256:4c67bc456e4b7567bb065f9a71035a9d09089be1f2ef6889b4371c390c27102b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.21-develop.144@sha256:837d6e1534a5a7f9f386f353e85851cc3a369bfe968adbd29efcb6a29862b6f3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-develop.144@sha256:c9825cfed3dd13ba0c2de2d34d9ab2450480b28288f8d9ebe37d71a38ed2768c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-develop.144@sha256:c9825cfed3dd13ba0c2de2d34d9ab2450480b28288f8d9ebe37d71a38ed2768c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.21-develop.144@sha256:3bea7b99af2adf78a6ba89b6fb6bb8097b47f351491ba2092a995012c76240b5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.21-develop.144@sha256:4d2f6c111fc6c3bed7ed89b83afaeb9abc41549f2e7ed9a3001bd03bf7abf6cf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.21-develop.144@sha256:61ccd06c894e884c390bde85f6e93027cf324b5aa1a1ea25f95025153b209e7c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.21-develop.144@sha256:3581a67fb2c82fa3aa502077402ab0ded4d898ddca332f51a284c91f103f5595` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.21-develop.144@sha256:5147f6e60b59b579f96b877c7dbd6be446604e18f463bd59136d83897ea291f8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.21-develop.144.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.21-develop.143

<!-- source-commit: d0b6693f6067e50fe444387b68fc235962682bf8 version: 1.0.21-develop.143 -->
Published 2026-12-27. Archive SHA-256 `9dd798a40dc7f434743c71f907b7e953cfcea399e495961f923db5dcc98cf10c`.

- Change: Take the place of a crop record from the kebele name of its land (#551)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d0b6693f6067](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d0b6693f6067e50fe444387b68fc235962682bf8)
- Changes since 1.0.21-develop.142: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7a234b34d7753a01aab3c1380eae1aa280a8181a...d0b6693f6067e50fe444387b68fc235962682bf8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.21-develop.143@sha256:27126b43e758d9ab6b0204c2cd6212c08894db03ce4ee021f4e1ff351e9b90fe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.21-develop.143@sha256:40f1de36d443d3c2fe892aa14f89b77874596cbb600eb8188cfdc5bdfb6ba687` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-develop.143@sha256:24d332f12b408dd08e8b483945f3077c05cff47f82f4d212e9bbdd52fff48ab6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-develop.143@sha256:24d332f12b408dd08e8b483945f3077c05cff47f82f4d212e9bbdd52fff48ab6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.21-develop.143@sha256:556563ed2c7e6c511218a9ee92c40667975f13193d4e80df4c20f756c925fc1e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.21-develop.143@sha256:a300ec29807f32d0845889615369141c5f6a20bcda269b8977d2660f453f70ec` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.21-develop.143@sha256:0a64e98d594fc96938971b3af2066b87a579a0d7852ab28918a6ce85d21552ea` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.21-develop.143@sha256:5dbc32232178278d46bffe374943964eec13502f9d14e549e8e617a399c8e9fb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.21-develop.143@sha256:22b26f4815c07949eff6af47c1d942fa50d80257970225a7cbb6b66157f24841` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.21-develop.143.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.21-develop.142

<!-- source-commit: 7a234b34d7753a01aab3c1380eae1aa280a8181a version: 1.0.21-develop.142 -->
Published 2026-12-27. Archive SHA-256 `802eb805494cbd0cd1f0f2e1fe9aa722965f14c91eff40ef452385f7930f1d16`.

- Change: chore: bump release version to 1.0.21
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7a234b34d775](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7a234b34d7753a01aab3c1380eae1aa280a8181a)
- Changes since 1.0.20-develop.138: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/81c2ae82e389a1c8cd6ed768442965fb8f93eb41...7a234b34d7753a01aab3c1380eae1aa280a8181a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.21-develop.142@sha256:9d7014ca43f61e493e283806ceaae632ebad0b0ceba41f7d046cb17a19d4b473` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.21-develop.142@sha256:9871b499d7667bcc8d0b01b6e8667a4815f73b805fe17d3b27ac767999450c60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-develop.142@sha256:0187cf3a696f111d2d80800886de6e029b8c08a1334d6f0f0c9678f73e52aa4f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-develop.142@sha256:0187cf3a696f111d2d80800886de6e029b8c08a1334d6f0f0c9678f73e52aa4f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.21-develop.142@sha256:e7000db4786622255bf0d203e26125c3b033b6104aa0ae1de7e48493c4a3f647` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.21-develop.142@sha256:0be5a32f99af18d3f2755618488ff7daaec496e6766605f3f28a2bf3b7ae2c5c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.21-develop.142@sha256:2e680527db401cc0dffe9c0c607a924725382d6a296376bafa56cbeb866d14c9` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.21-develop.142@sha256:111e6d787c8fce5c404ae1f4bcad5e01277d8a1361f99ba7986a81fe4e2738cb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.21-develop.142@sha256:a70064538049720501ff10c3c3e17dd7ea989d0b161439a6e970705761b351ee` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.21-develop.142.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.20-develop.138

<!-- source-commit: 81c2ae82e389a1c8cd6ed768442965fb8f93eb41 version: 1.0.20-develop.138 -->
Published 2026-12-27. Archive SHA-256 `b262f86af917333ed90a5b78ae777b925d9f6e4196fb3697b9eeaf14c2deee22`.

- Change: Fill the cluster details of Cultivation from the approved plan (#544)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@81c2ae82e389](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/81c2ae82e389a1c8cd6ed768442965fb8f93eb41)
- Changes since 1.0.20-develop.137: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3a307a264dda74e2e5dc83bb23b47f9155e24091...81c2ae82e389a1c8cd6ed768442965fb8f93eb41

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.20-develop.138@sha256:1725abd025d87413138c4384aa2830f64fa556fdba43edda084c8b1ba83961d0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.20-develop.138@sha256:6793b439f42e19803e4819d596f4a44519362562475460e6addaf73598e94249` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.20-develop.138@sha256:1dfed12b53c259c49ff82acae67e8c3b6c3544317db1c9e191bf3fb8d5837432` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.20-develop.138@sha256:1dfed12b53c259c49ff82acae67e8c3b6c3544317db1c9e191bf3fb8d5837432` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.20-develop.138@sha256:b0dea3d493d0924a32e044259e0a69d7dfb7a5c22a8add6e47ee163a8ddd88f0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.20-develop.138@sha256:025c67ca009103715a7bd6b98cd90ab0d8b31e736468bc7d2fe9109381331bdd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.20-develop.138@sha256:a0430ad17ea1d61b7239ecb3a5d3805eeeb74a2b51804a5e005e0bc4df23536c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.20-develop.138@sha256:a2951c6b5265e88d002323684bb88a0efc8052746e890e33c7d48e54d7778827` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.20-develop.138@sha256:f9e461e5811fae50262a8d584638249131229d47e85cba6d038424ba2d32113d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.20-develop.138.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.20-develop.137

<!-- source-commit: 3a307a264dda74e2e5dc83bb23b47f9155e24091 version: 1.0.20-develop.137 -->
Published 2026-12-27. Archive SHA-256 `fff99b8d2f9908af65a89bbdbba389fcf4b100b70a514a7a8c877ff69f09903c`.

- Change: chore: bump release version to 1.0.20
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3a307a264dda](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3a307a264dda74e2e5dc83bb23b47f9155e24091)
- Changes since 1.0.19-develop.136: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a8daf7f592e5930f973853cd970bc9680786e5e1...3a307a264dda74e2e5dc83bb23b47f9155e24091

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.20-develop.137@sha256:a3a793788a2a752c392394410ed6c1f8bddf8596d12dde11b4fbd4e043319400` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.20-develop.137@sha256:b3147c2205790857fe315cc72029addb7ff06b9bd670046bfc49350af30458eb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.20-develop.137@sha256:0a95b5774bc96cc3e572f40bbe8413fdb235c3c5ca05688d2995e630b0333746` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.20-develop.137@sha256:0a95b5774bc96cc3e572f40bbe8413fdb235c3c5ca05688d2995e630b0333746` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.20-develop.137@sha256:3afb04ffcb9c6167b5c4e1f1a03bb338332f9125e3b3ea4a88028483a8d41349` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.20-develop.137@sha256:0a602ff2aa00bf9de65442978595f1536abe3939703d6627979e65259c90111f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.20-develop.137@sha256:2d796690d1b9311af85ba38b8c3a43b5baaba25f6abe4dd1bcc7d3f8c1a05ebe` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.20-develop.137@sha256:0dae2c7e5cf78b83a619c8282da3595f548364a04213276ebbef839d2f0b114f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.20-develop.137@sha256:c53475e87f5291cb68a71417963e74501600db0f4ac2e279b2c52fa18166d27a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.20-develop.137.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.19-develop.136

<!-- source-commit: a8daf7f592e5930f973853cd970bc9680786e5e1 version: 1.0.19-develop.136 -->
Published 2026-12-27. Archive SHA-256 `79075138ca1410a093b07114c0016f9afb74b16bc77c34c8c5ff92df870b59a9`.

- Change: Accept the crop names of the list in Planning and Cultivation (#540)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a8daf7f592e5](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a8daf7f592e5930f973853cd970bc9680786e5e1)
- Changes since 1.0.19-develop.135: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4086776ff7cc74d488c4fd6e63ca78b35d937b47...a8daf7f592e5930f973853cd970bc9680786e5e1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.19-develop.136@sha256:4baeaed3b50122b17e8cc1d4896efb797937b29c77cd9d7e4f68984cdd3c9d91` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.19-develop.136@sha256:cc171c4b86f956f1eda27219d2d6ff5ecaca2b15ae47b5a55a6cc23414fbc517` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.136@sha256:898a05954a12741396f007e0aa3794a18d1261705591779ab34e67a4a3fc895f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.136@sha256:898a05954a12741396f007e0aa3794a18d1261705591779ab34e67a4a3fc895f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.19-develop.136@sha256:01a4cd4baae38bd4fecb3f500823a73b8ee0c82c9ad8ef7d6d7f394181e0a518` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.136@sha256:17ba0beac9270b8e1ccee0553effc420f55f3622a86f6e81080a18e52832007e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.136@sha256:d6cfb63d0fa4f00ca120d27d3a84f9e95f124b4d7f0d7508ab43f031c4275834` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.19-develop.136@sha256:633ff1054910e0156a333a6bd15fca1dc41ab1abfa922c58bd6d5beed3216855` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.19-develop.136@sha256:e9e760d7ebd2c46f1d3bd54e012abb1f757f41f46052c38ec2ca3b15b68c15b6` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.19-develop.136.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.19-develop.135

<!-- source-commit: 4086776ff7cc74d488c4fd6e63ca78b35d937b47 version: 1.0.19-develop.135 -->
Published 2026-12-27. Archive SHA-256 `66be164e0fbb719a19227ee1b8562ad47563a3a8f57f5845b779483c4366f8cf`.

- Change: Serialize startup column conversion (#537)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4086776ff7cc](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4086776ff7cc74d488c4fd6e63ca78b35d937b47)
- Changes since 1.0.19-develop.134: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5803e8c1ef152548bd9229cf71f2dcbb0b1f1eec...4086776ff7cc74d488c4fd6e63ca78b35d937b47

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.19-develop.135@sha256:72cfd64e7709ae8bffb806d7124d558cffb30f42905d3297d7b2be57699ef33e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.19-develop.135@sha256:51ef0d5602d3295c55dab0be6548d2b6d73cf710c37c2a616c320aa0b33a2c5d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.135@sha256:7b324ba6ed46e07b3ac9ae57dd85bec90352c527a5005badd7080dcf48e8d5db` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.135@sha256:7b324ba6ed46e07b3ac9ae57dd85bec90352c527a5005badd7080dcf48e8d5db` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.19-develop.135@sha256:efa87ffc64c2008db19ac99c2c82f25b5157def1ee59ac894986049b3f52a8a5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.135@sha256:8438a390efa86e1c29c2df0337ff19aee9521f7eebf5b76162d42c99e0a7c5dd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.135@sha256:e2932e3f2f34d467f9724426003e04623290b52a6a239c0fc3fa661dcb600e57` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.19-develop.135@sha256:edb7a299d92f659731266a68a7f168baa9d86378e862109fe23b68bdd7b34fd1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.19-develop.135@sha256:dcd9ca709928cd782197863b946e7841c306edcb6e33052082f499d4f895dcf0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.19-develop.135.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.19-develop.134

<!-- source-commit: 5803e8c1ef152548bd9229cf71f2dcbb0b1f1eec version: 1.0.19-develop.134 -->
Published 2026-12-26. Archive SHA-256 `bed9d348e861bebfb53c4be9fe357b15d8d4d5e2efb3e73fbc2421b339fe54fa`.

- Change: Keep each intake row its own fields and stop Submit with outdated incidents (#539)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5803e8c1ef15](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5803e8c1ef152548bd9229cf71f2dcbb0b1f1eec)
- Changes since 1.0.19-develop.133: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3be3669a7d4de8cb968c4dfa22fe32240dc832a1...5803e8c1ef152548bd9229cf71f2dcbb0b1f1eec

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.19-develop.134@sha256:f92294e4726cd7404e202dfa5a8491c5708bff451cbd40c8c970e48d94888f63` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.19-develop.134@sha256:7ecb50533b13dcf7886548802f46c53b74f20f695308b05f6e7683fcb20da0c4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.134@sha256:b27a7f6d453c80d8304b81908f8355c29ab5e99a9f701ce99e5358bbea755bb0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.134@sha256:b27a7f6d453c80d8304b81908f8355c29ab5e99a9f701ce99e5358bbea755bb0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.19-develop.134@sha256:cae532b447ebaaa833d63e0c42a787d4ce673c9e722aff0b8e20265932ea4da0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.134@sha256:012141f953b933ab1b577f5a388675b93c97636f07291843573949a0bca7f361` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.134@sha256:4a81ccd8ebad7861154f373ecc5a9d66d5966d8bdad9dfcc740e0827263fb524` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.19-develop.134@sha256:c69cf8d949b2310353e0e4a5dcca73db00adc47c2924d434808b0b9847958b5c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.19-develop.134@sha256:eda6273a4f30e3f23da6254d96beadf44bbb84dc9b035159af3598b83b99aceb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.19-develop.134.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.19-develop.133

<!-- source-commit: 3be3669a7d4de8cb968c4dfa22fe32240dc832a1 version: 1.0.19-develop.133 -->
Published 2026-12-26. Archive SHA-256 `a2949a928d6a8e9bcce7f3565f5776708953fc42ab2032e40fee8267ef581e65`.

- Change: chore: bump release version to 1.0.19
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3be3669a7d4d](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3be3669a7d4de8cb968c4dfa22fe32240dc832a1)
- Changes since 1.0.18-develop.132: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0a06e94d2bb5ac039e9ac47a612a0346fead465f...3be3669a7d4de8cb968c4dfa22fe32240dc832a1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.19-develop.133@sha256:c8638b2115b65d4fd2a02fe628f13fb013601ea1b46353ef9560840b0cbc83ef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.19-develop.133@sha256:7429d9104e098caffc05ef096eeef50042a44ffc1b368caaf161a7a9268a1fe3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.133@sha256:b69b8ea47bcce5123cd1220aa2bbc2ac7594d596421333dc9696c477db19e22a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-develop.133@sha256:b69b8ea47bcce5123cd1220aa2bbc2ac7594d596421333dc9696c477db19e22a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.19-develop.133@sha256:e33c457146dc60a2358bf4560120dac323f7134b304e523719a50028b16cfff5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.19-develop.133@sha256:cc89cf523c787a748f13bd26e79982d098f89f67a6135a641a77266ed87ba571` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.19-develop.133@sha256:54c1b9821ce3b5d93af3b7b2061c1e200f511800d3e0d9b01479c6342df00c8e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.19-develop.133@sha256:7fafa343dba58c0f170173480daec3339c75e18037d966691afea967713218a3` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.19-develop.133@sha256:8c95721a6ea6538588727aa4fe5bd225a9d2dea6599d5305df1a3acedf7b31bc` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.19-develop.133.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.18-develop.132

<!-- source-commit: 0a06e94d2bb5ac039e9ac47a612a0346fead465f version: 1.0.18-develop.132 -->
Published 2026-12-26. Archive SHA-256 `3f0bc948d4e164afd374526a646e1073d7a54ef7646a4dc05fc8f93283910042`.

- Change: Pick the land of infestation incidents from Sowing and show who entered them in the Enumeration tab (#536)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0a06e94d2bb5](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0a06e94d2bb5ac039e9ac47a612a0346fead465f)
- Changes since 1.0.18-develop.131: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ca1076e4d49c438d1986b0b8c43d37297290f2c8...0a06e94d2bb5ac039e9ac47a612a0346fead465f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.18-develop.132@sha256:bc951d6dff108639e241f1165f99ce8944dc18f5299b8b3e837802b463dfc244` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.18-develop.132@sha256:1fbcc014575802a7ce62230fbfa5fdb48117d800837b608c6656ee0ded49d7eb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.132@sha256:669dd290f685f807c95736b016e781a440f43b64398df774faa9f6eb7fc8cbc4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.132@sha256:669dd290f685f807c95736b016e781a440f43b64398df774faa9f6eb7fc8cbc4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.18-develop.132@sha256:79f561fe9a884d29a59198b93dfdd78f08764bce8555db9b1aa31c87316c5055` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.132@sha256:10eb64949a3187d27f1562b5f2786cfc465f6078c7d467d6452a280b57347f84` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.132@sha256:c75a1a69358717cb396a173e3749798e9e92b38102c9d81c01298c9fc8f8e38f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.18-develop.132@sha256:f3b270293a3e3e2c5dcc1902d34638d46a27447b526248abe7860975ee302fdd` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.18-develop.132@sha256:5881eccc006db102be075150c9662ce1e8a6b9bd05784e1442cba4176bd5a185` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.18-develop.132.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.18-develop.131

<!-- source-commit: ca1076e4d49c438d1986b0b8c43d37297290f2c8 version: 1.0.18-develop.131 -->
Published 2026-12-26. Archive SHA-256 `464b15514b7e83103fd88860807568286bc65c97245e63fc4a393576c4d707fd`.

- Change: Let clustered-only rows of Sowing and Harvest be submitted and corrected (#535)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ca1076e4d49c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ca1076e4d49c438d1986b0b8c43d37297290f2c8)
- Changes since 1.0.18-develop.130: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/975a6e5bd3960b165339a63e21b9a72e587fe8f5...ca1076e4d49c438d1986b0b8c43d37297290f2c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.18-develop.131@sha256:3ff7d51d6f10e726c957553d72a78f4ba073fdad9297f13ed5d25c1210d64902` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.18-develop.131@sha256:49ea5da8b2e32f5d9d40a5aabead9ecaf1d24fcee668647169d09d289bc3a8c4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.131@sha256:90e79d0e0f96055ed30619b207cd34fc40832b874968bbb52dbcbf04a379c493` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.131@sha256:90e79d0e0f96055ed30619b207cd34fc40832b874968bbb52dbcbf04a379c493` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.18-develop.131@sha256:f7797eeda433dd7a04a9da178c9b5c77ef824e63cc5c3017dfc646e9c872c9c0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.131@sha256:6191548e23dcb2558fe997b47e52c0517b9e306822f5b03ef6231b10c65d47cd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.131@sha256:aa154d7eeaca11699c873e15f3d748984c8377453d6135d566c0ed1c553b191e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.18-develop.131@sha256:b2f7833e1307a2413760a1e5f63655822dcb7d2673af560b73be10acd83a67f3` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.18-develop.131@sha256:44e6e98ece7313b80fdc37034e8e073721af9cee1176280f3217fbfcef0ebdf8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.18-develop.131.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.18-develop.130

<!-- source-commit: 975a6e5bd3960b165339a63e21b9a72e587fe8f5 version: 1.0.18-develop.130 -->
Published 2026-12-26. Archive SHA-256 `79491854dbccf6cfd949a8d505bc518c517d4332d4326bbfd8de74fb437b5656`.

- Change: Remove the read-only land map from the crop intake forms (#533)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@975a6e5bd396](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/975a6e5bd3960b165339a63e21b9a72e587fe8f5)
- Changes since 1.0.18-develop.129: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4506b0ab0792ddc2d15c0878447bf1c01e025f83...975a6e5bd3960b165339a63e21b9a72e587fe8f5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.18-develop.130@sha256:e3b8e3f0db27a20cc839d34c00397a838f18ba7e4b61ce6393f366bbd3f84571` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.18-develop.130@sha256:d73fb835a3f8da9f8461783373233bb8a24a71455b3e20434223ffb8cb1c61a3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.130@sha256:0435ea022f453c6ff7ced686e10657597a222a541c9e3ded663b204efec56d1c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.130@sha256:0435ea022f453c6ff7ced686e10657597a222a541c9e3ded663b204efec56d1c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.18-develop.130@sha256:993a78476984ca4e13f2589d739467d9c1f7deebc0b9adb59eb1954ba2a18203` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.130@sha256:81e798a9e8195d3937e642b81c9bc6ce1e3473469f28a4c4a518712bd340d059` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.130@sha256:3b7e6729adf687deafffd122443ecd1358dacc3d54d118dced1f422932f1101f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.18-develop.130@sha256:7ba36dafa63607bdf1a6cfa9da3b882d799bdcb01238fb5d012d2e00dc28840e` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.18-develop.130@sha256:78c99970a235228f8b900b4d02da929c86fc277b21985d9dab77861ec461ce09` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.18-develop.130.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.18-develop.129

<!-- source-commit: 4506b0ab0792ddc2d15c0878447bf1c01e025f83 version: 1.0.18-develop.129 -->
Published 2026-12-26. Archive SHA-256 `085f65091e9816ea4a1379f5c19ee10683d0b80464c77625cc38d68bd223cfcc`.

- Change: chore: bump release version to 1.0.18
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4506b0ab0792](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4506b0ab0792ddc2d15c0878447bf1c01e025f83)
- Changes since 1.0.17-develop.128: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9647ed291a666f0ef2454aaa3d98d4e3fd86c140...4506b0ab0792ddc2d15c0878447bf1c01e025f83

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.18-develop.129@sha256:31da54a30aa6b69da36eb0b2b4e3231684edf14eaa060360a5ecac11ed6cd743` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.18-develop.129@sha256:b7e66102bdbb363b6a471ef6c524b46ec4cfc399d4eb8fea95e8f9feb14ecad0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.129@sha256:e1b473bfdd2c5d5a6f0b32d0fe3297ee936d07bdb246805ab6fc165ce49a5053` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-develop.129@sha256:e1b473bfdd2c5d5a6f0b32d0fe3297ee936d07bdb246805ab6fc165ce49a5053` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.18-develop.129@sha256:81aa8bcd67755e238325845e096d4c38ae5b715fcc455bf0822762a9f8b8f6de` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.18-develop.129@sha256:7d241969df4be88606ee8394829f7653adef1bf846c76f27fd63218b83c4dffa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.18-develop.129@sha256:d536ae36539a9d3ee255ce413ac2d00d34a1067a1c8ea02d8ee44938daa3907a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.18-develop.129@sha256:99daf7acff03e3481a7df4d03078cdce946592e609e61ac5b89148f789ddc68c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.18-develop.129@sha256:8578d9d8ee020542ec682a5f25cef89c7cdede2babefc566defd9ac5e230117d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.18-develop.129.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.128

<!-- source-commit: 9647ed291a666f0ef2454aaa3d98d4e3fd86c140 version: 1.0.17-develop.128 -->
Published 2026-12-26. Archive SHA-256 `7843e00d5a801c5876aac8806884180a6526e696f17006481ca50ab891c51029`.

- Change: Merge pull request #530 from Centre-for-Open-Societal-Systems/fix/add-missing-columns-on-upgrade
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9647ed291a66](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9647ed291a666f0ef2454aaa3d98d4e3fd86c140)
- Changes since 1.0.17-develop.127: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/efc2fa711efe9d35b2f72dc15505ad34db557585...9647ed291a666f0ef2454aaa3d98d4e3fd86c140

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.128@sha256:0d624d261f818f2b383e57e3e5121826bbcf88de636ecec03d8c4a6bf6202d13` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.128@sha256:ae79a029b100896c585fa2a8d069ff0ddb3de71c1804e6f2086d0e1163a0ea05` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.128@sha256:329490312a1b81aece4b38dca7d9e6a5bb96077511ed29e216f56a719f781a66` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.128@sha256:329490312a1b81aece4b38dca7d9e6a5bb96077511ed29e216f56a719f781a66` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.128@sha256:55e27c6a327fe8ee6642e74223c02f9b93471f247d39c444e208b0fd00fe8cbd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.128@sha256:8e5057e0cd951a23919fe6d5d1841331b262d6eb106e491a6e2b768e39ffe56e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.128@sha256:d8ce11b6816ed16ddc925187520da4ede75814ea1db584c91ca74ba19c5ee875` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.128@sha256:6762e2de6fbd6a9d24396469b4d93a310a65a894abb5ceed65c3d9daaaae57fe` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.128@sha256:4869297a0bbca03deb7e2420054d40e1dc2b59f4baf4e0bc2c63324a4216e3ea` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.128.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.127

<!-- source-commit: efc2fa711efe9d35b2f72dc15505ad34db557585 version: 1.0.17-develop.127 -->
Published 2026-12-26. Archive SHA-256 `e3a139ac548004c77652e440423181465d16f33a0a005b74955614def56c195e`.

- Change: Add Kebele (other) to the four crop forms and the lands route (#528)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@efc2fa711efe](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/efc2fa711efe9d35b2f72dc15505ad34db557585)
- Changes since 1.0.17-develop.126: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0f5e2045a776cfb1f0b80b5a0a68c0c980305904...efc2fa711efe9d35b2f72dc15505ad34db557585

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.127@sha256:a083953af6684cfc98ce1f2153f77118d10d9644eb43bfac0473cfa9c765de0a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.127@sha256:fa543cc05dc2e5748b465e69fb48dd14e290a435e0ac6be95b9d12dab187a44f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.127@sha256:6763ff32ad86278f49b848f0bf3d4c3c4e5219a9201d344def4bdc6d22701a9e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.127@sha256:6763ff32ad86278f49b848f0bf3d4c3c4e5219a9201d344def4bdc6d22701a9e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.127@sha256:4b204f612428cdd396ad6be6329567c29ad2534c27dc535ff69d93f1a45a3453` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.127@sha256:35a1aea715e0fbfa359b03b624e370f36e893588c9482891419e12f202a00f04` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.127@sha256:93b84f4404f01c3a76ecde48a41749f9de7e9b80a64d0c595d423316c20c1901` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.127@sha256:1b46953f91c3ae6318260a3dee8b347f52dc82ff627da428df661ef39d8fe6a3` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.127@sha256:8e22422652957e1a05a85be0ff9ed67760521d7798bc942b1cf5441239337e04` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.127.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.126

<!-- source-commit: 0f5e2045a776cfb1f0b80b5a0a68c0c980305904 version: 1.0.17-develop.126 -->
Published 2026-12-25. Archive SHA-256 `0e643cf47a731ea15893865b68f20238cb9b50968d8f41a2be088ed8499f80da`.

- Change: Close the multi-select list after a tick and keep it under its field (#529)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0f5e2045a776](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0f5e2045a776cfb1f0b80b5a0a68c0c980305904)
- Changes since 1.0.17-develop.125: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a095c99cad42d18de1f341fcf0c5217487b2a8ae...0f5e2045a776cfb1f0b80b5a0a68c0c980305904

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.126@sha256:ddbe70925c3b60d9277a45a240818c62e8d9dbccc3eb42ec86e6071315fd3bc2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.126@sha256:90c36ab7a06bd922b7defe0714ad1fa3a1e3f705ce79f89c0a3d3fd4950aeba5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.126@sha256:bca33c8ba482065b9227e64fa797b422d5b651c8a38441e95749c533c2e84956` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.126@sha256:bca33c8ba482065b9227e64fa797b422d5b651c8a38441e95749c533c2e84956` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.126@sha256:0b9b67794eb9597193bdcad67204c63ced5d6cf6080bd57bfb799376bc7af0dd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.126@sha256:9c00409a7ba8a768a4f7fd68351a51fe96f0a84687c3e6f435234426a94188e6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.126@sha256:ff747eda4d515732a6aa01ca6088a896f6d7c34681bccc6fdc40e1ac81e35714` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.126@sha256:dca54f4909d075d015ae4ffc8d5580de74b9663f6ee0b08e54d0688f4eb725d3` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.126@sha256:13cca1ab99494ce5db040415021e5efcb136a4c2d9a752f133489b7d2d07e519` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.126.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.125

<!-- source-commit: a095c99cad42d18de1f341fcf0c5217487b2a8ae version: 1.0.17-develop.125 -->
Published 2026-12-25. Archive SHA-256 `1ac7da6c4bebd57452b250ec107cb5ac88f12b696be5ab583b324dde053a8c1c`.

- Change: Show who entered and approved each crop stage (#523)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a095c99cad42](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a095c99cad42d18de1f341fcf0c5217487b2a8ae)
- Changes since 1.0.17-develop.123: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ff2ce23aca155e9920dbdfb5bf031fed90ed2769...a095c99cad42d18de1f341fcf0c5217487b2a8ae

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.125@sha256:6cbd4e9286aa6f64cfe561f7eceee7ed9b94bd561abebb03e25dc461bfe51624` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.125@sha256:0b43ef1dd41be3c1d518f49aaa6318e3a3c09fb16ec3a8f8f0e386818ba8c97c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.125@sha256:23b82d9a2d077512588703a7f737bab93fb0f3a88bf9665e25f1d0baf6403a11` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.125@sha256:23b82d9a2d077512588703a7f737bab93fb0f3a88bf9665e25f1d0baf6403a11` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.125@sha256:4adf650916d3e9de474fe55096987d8549deba9582625ce80db5e694db6fb978` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.125@sha256:6e8cacb083e0491e4ec4b3f96e4a9e1bef0cb2f2a39c7f97e8fb1c8e2fdf5c22` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.125@sha256:ca0295b89bcc2c30a3ce87537a149a02e57320531bd02a88ab935dc54ce73090` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.125@sha256:f18a73f093f37a604cbdf0d84019bf2ed88f76b1de5497675bc14a1dcf569497` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.125@sha256:61bc9e585bd84d2f18073aa70a6373ccf364285488123fbb02fed8a04002850f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.125.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.123

<!-- source-commit: ff2ce23aca155e9920dbdfb5bf031fed90ed2769 version: 1.0.17-develop.123 -->
Published 2026-12-25. Archive SHA-256 `51ae5b44a411bf08f3a8220ce47fce293315d4d1935d6c6ed8ac90515d25221a`.

- Change: Fix the farmer look-up and plan pick on screen (#520)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ff2ce23aca15](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ff2ce23aca155e9920dbdfb5bf031fed90ed2769)
- Changes since 1.0.17-develop.122: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5cbaf28283d3a4caadeaf79ad7e8c63b6d24ab53...ff2ce23aca155e9920dbdfb5bf031fed90ed2769

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.123@sha256:18c9d5e4a565bf2ce2d638a0912be6034d382467405006974d1d6c391aba1528` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.123@sha256:dbe7211f596325668108640cbf74275572ec0ed54c8ffcb874c951e43962d5a0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.123@sha256:01082a85898cf5c4bebd8e39f939e6eb061a0ec305a71e9264d4e92f83ef4518` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.123@sha256:01082a85898cf5c4bebd8e39f939e6eb061a0ec305a71e9264d4e92f83ef4518` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.123@sha256:762e6f9bc0ca4af5aa0a46e448fa4066dd30c4a16a3bce0a1a6a8f6be0f2ac70` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.123@sha256:b8d7e11c080a2acb6015f0b946421c78e70ea98456ca042695d9d38d6477c8d0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.123@sha256:1434ed707bea26d65d0a27dab65cef3d9f8ac04bc5b8474cef09b59e2adfe46f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.123@sha256:5ff022b7d2f52fa867a960829fb3ef14f9b1bf6bb760166ffb4a52934328492a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.123@sha256:0eea6bbded671dd7e295a3cff045556af3abc9f552f7c03262be51e6d3ecbc5f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.123.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.122

<!-- source-commit: 5cbaf28283d3a4caadeaf79ad7e8c63b6d24ab53 version: 1.0.17-develop.122 -->
Published 2026-12-25. Archive SHA-256 `a72bb9e28510cd2812ef04702ba8cd68c9a180afc29428f0abe577ef1572f186`.

- Change: Add a staff portal route for a farmer's lands (#522)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5cbaf28283d3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5cbaf28283d3a4caadeaf79ad7e8c63b6d24ab53)
- Changes since 1.0.17-develop.121: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a4008848370992f24acd1996b4f4d123812c5637...5cbaf28283d3a4caadeaf79ad7e8c63b6d24ab53

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.122@sha256:c92fc63eececca965aad6fdcc9b408da0bfe4a2f62d215823d688b44c7af51d0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.122@sha256:e982fb39792b8f32231ba4fd4e6e047c94519b41fded5f6d93c50e79effda228` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.122@sha256:62be11ffa927bb3c93e9beb1999cd4b2fbd55b988330f86ec938c7141f9ed212` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.122@sha256:62be11ffa927bb3c93e9beb1999cd4b2fbd55b988330f86ec938c7141f9ed212` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.122@sha256:0f8765b4d7e6ec578f380f2b3d9099527a3d6874b3a4fed9854dce0e1ba42901` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.122@sha256:94d596f41f2b90f907aac3a1d049557c646c532cdf7baab17cfd0161f9cc7438` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.122@sha256:b74a72a5151d7df9be0e0ba10f6426912193c1c657bed32ee304673ba549b824` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.122@sha256:a69eb095f89ec0c1810bfa11e220e0a11c3401ef1fac58a301af1b89ffb99f76` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.122@sha256:a011339c3e3496287c382ea0c6790b1eac236d9af439a0b6098ece01ef69322d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.122.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.121

<!-- source-commit: a4008848370992f24acd1996b4f4d123812c5637 version: 1.0.17-develop.121 -->
Published 2026-12-24. Archive SHA-256 `68b35cdff92d9615181427842e7497d3bbc63836b5614e206313568db336c133`.

- Change: Leave out the empty cluster row iFarm sends for a farmer in no cluster (#518)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a40088483709](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a4008848370992f24acd1996b4f4d123812c5637)
- Changes since 1.0.17-develop.120: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/298dd060393f4a035a6c786c31598987a20d4792...a4008848370992f24acd1996b4f4d123812c5637

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.121@sha256:5a957f0950af8eb7e45604ff1b72248ceb35914e0101621f662d561dcb9bd936` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.121@sha256:bfdc9bb7b7b9f9583ee58df3b680f3738bc19023fb6e4db8016b2e40704d9b83` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.121@sha256:c168dec666eee0e39ab263dcf88212e14bc3833ca45c5c8ea5983a5dbabde292` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.121@sha256:c168dec666eee0e39ab263dcf88212e14bc3833ca45c5c8ea5983a5dbabde292` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.121@sha256:bc941ce5e598a6dc9ec99a591112f5e323616160ec47440c4b03f66412fc1e00` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.121@sha256:d38a9538df856d98d6da6f34b9814290b691d7fda3d09bd099ee60962be5a4b4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.121@sha256:8ef56678dbbb644ae751df149dcd1eff80989fc383f76426fa9db815638020a1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.121@sha256:ba33fe9991c406939adbab41314ae6abb9dfd8522d0dc6b4af890ff59ee97030` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.121@sha256:7364e084aa2a3905187941446b1ab5732a2097d1af6a383ea18af1ce0dc4953d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.121.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.120

<!-- source-commit: 298dd060393f4a035a6c786c31598987a20d4792 version: 1.0.17-develop.120 -->
Published 2026-12-24. Archive SHA-256 `230d4f5f9510f7167914258c03e4d71d7fa5f670d71ac2c0f58029f183beba98`.

- Change: Look up the farmer and pick one of the farmer's plans on screen (#511)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@298dd060393f](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/298dd060393f4a035a6c786c31598987a20d4792)
- Changes since 1.0.17-develop.119: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5b391a446f9a7934ed6d9b7c0eec6a7c34caf8e8...298dd060393f4a035a6c786c31598987a20d4792

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.120@sha256:9790e63918a9b673089b91019a7bf64e534ceb6ec64456af50409bc857acb60d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.120@sha256:971375dad77da38e03f1ad21354082ef77f9c278d3210243d86879ca5f8f17b7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.120@sha256:34826feb50067e122d26086f9f26d306337cf4efd0bcfc779cef015b2caa6e6e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.120@sha256:34826feb50067e122d26086f9f26d306337cf4efd0bcfc779cef015b2caa6e6e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.120@sha256:f4ab4a4ed2a6c49fb7b4247eed941983a5aac0ff73f8cbd82555818b1e1560c4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.120@sha256:7ef2e444d907f661b7d0a4709861da94c7776661a59cc27d3a22ea05ef6bee0b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.120@sha256:a9dad05c9a188f6da7c27e3ed21b575c65b58a7033162f640981b060478e0803` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.120@sha256:14d0a1a9d000b09fca67a8cef1e188539476185f0947d1e8c4f7aa715597535c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.120@sha256:a45f71db9fd3696b118f3557638ee583e4d26f58dca220786f28f1bed1442a74` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.120.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.119

<!-- source-commit: 5b391a446f9a7934ed6d9b7c0eec6a7c34caf8e8 version: 1.0.17-develop.119 -->
Published 2026-12-24. Archive SHA-256 `eaea5e511ca2f07a72cc6a5882f5741ae7682871d38c2bb4a1866529fd0450eb`.

- Change: Open a crop record from its number on the farmer's page (#515)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5b391a446f9a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5b391a446f9a7934ed6d9b7c0eec6a7c34caf8e8)
- Changes since 1.0.17-develop.118: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0c4b408ac5df1d631f20d0e3a61f737202ab2e17...5b391a446f9a7934ed6d9b7c0eec6a7c34caf8e8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.119@sha256:65dc51f3590e9929d1707c053c597dd113bfa5b9492b1dc2b7298f1ca443b565` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.119@sha256:e09bc4924e9672e3c66ea537674b275af4e5a8c83c3c1af8e50c04f55d20d3fa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.119@sha256:de3aed28473a834d74c9d1d9bdac79f10524c7fba52651496c856e1533fdeaa8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.119@sha256:de3aed28473a834d74c9d1d9bdac79f10524c7fba52651496c856e1533fdeaa8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.119@sha256:cf096b83f377db4de5f3282bce2284b8cf2e7611350606430cd3451d36bfe2b1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.119@sha256:a5b6a16abe5020704639e8329f9eae107e0c1b65326269da0a013ddeb716e437` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.119@sha256:0b19e78f71c0e51763c55be13849689bba424db72b2d94b0a14d31e605af3273` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.119@sha256:cb54a9219cbc638e3da549b389c6c733ebeea63bc0c3db0df06a87c9106b4092` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.119@sha256:1f1ade2fd823e18c9f2b8e421477a7122ef38c4517673d35e98f974f2a16d045` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.119.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.118

<!-- source-commit: 0c4b408ac5df1d631f20d0e3a61f737202ab2e17 version: 1.0.17-develop.118 -->
Published 2026-12-24. Archive SHA-256 `25e1e3703029f2d4e33866ffcf64131b6eb9dc23bf330a93f99ae78cedcf7ef7`.

- Change: Keep a farmer's name and status right when the Farmer Registry sends an update (#514)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0c4b408ac5df](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0c4b408ac5df1d631f20d0e3a61f737202ab2e17)
- Changes since 1.0.17-develop.117: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1ee3d5eced0346e5a38adc90554fc9f0eae8923b...0c4b408ac5df1d631f20d0e3a61f737202ab2e17

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.118@sha256:f6722065466683cc8c6e9e443e6abe8935aba3d452f851d279d961d55fdc6e5b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.118@sha256:0c5ae6b6b2e6649d6c8be8d991b5875dd85c981b0da5111b319bb2b8f234ad2e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.118@sha256:1a1744bff7b61013d6fec76d95da660666515df5a6886c091627dd73181cddc9` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.118@sha256:1a1744bff7b61013d6fec76d95da660666515df5a6886c091627dd73181cddc9` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.118@sha256:564c91a3dbaaf4ac3e8fb6dc5c068358a44295baa79737b0a9a9a262367bb848` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.118@sha256:f7cc0a1520f5a1dfc1cbf487dd29b7705b449c5901d4c44b4cc6449dfdaa03c6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.118@sha256:b7593d429e61e8823fcfd10f0ea99a360da71d40fc08d9479d693f7227515cfb` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.118@sha256:c7eeb95b8c281ed532e954a36a17ce59721912ce4933dc0e20f53c6794a60164` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.118@sha256:054a546cb399dbcea5ccf84b6ee272a34f5fcfcdd52fd41b67da0b1a61ce658f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.118.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.117

<!-- source-commit: 1ee3d5eced0346e5a38adc90554fc9f0eae8923b version: 1.0.17-develop.117 -->
Published 2026-12-24. Archive SHA-256 `040a96be147827fc89b9783085f08afefa4f3ee3138f696092eaec561bc6f35f`.

- Change: List the crops of the chosen category and fill the crop's details (#509)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1ee3d5eced03](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1ee3d5eced0346e5a38adc90554fc9f0eae8923b)
- Changes since 1.0.17-develop.116: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3cddcd6b9136061eb6b987aeaa6d4a6d2cae3bb7...1ee3d5eced0346e5a38adc90554fc9f0eae8923b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.117@sha256:0cc58e9d51b4b86ccdce59b52da0c96ccefd43b52f89165949e37b6e34744e77` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.117@sha256:0fb92fc8bfdfc8df7dad3ca53afa5e273a3c283706f4f08cce0ff3a9b6ebd4d6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.117@sha256:62cce6b3e9fcca44baaf5320e190c78ddf0c653bd1cf7520b7b85472da402664` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.117@sha256:62cce6b3e9fcca44baaf5320e190c78ddf0c653bd1cf7520b7b85472da402664` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.117@sha256:c2744547ed6cd4dd5e130b33a28e71f6d4c01bbe449264c4f90c672cd192ec7c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.117@sha256:53d366f56ef9caf2e59faa533ee8323b444f94403da2a88825adca4c818b1670` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.117@sha256:0f3ff09d8836423633de0c49730b315a8a3e414f7afb230070e576acd2f1578c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.117@sha256:5c88f61c9978aef4be161979dafc92ebef11446fbe9819ab28fe16835e52aa4c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.117@sha256:f600ed4eaa22e0fe12788c2d7aaf46d9a316408b60249afd420dc51446e2b8de` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.117.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.116

<!-- source-commit: 3cddcd6b9136061eb6b987aeaa6d4a6d2cae3bb7 version: 1.0.17-develop.116 -->
Published 2026-12-24. Archive SHA-256 `d7fb0fb7560e537392d88980099f17ee81714c6844949d11db8ea75a652c5f0a`.

- Change: Fill the season's Start and End date on the screen when the Season is picked (#504)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3cddcd6b9136](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3cddcd6b9136061eb6b987aeaa6d4a6d2cae3bb7)
- Changes since 1.0.17-develop.115: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/cc61ba4edc3e0063960961a1ffc019bc540ae4d5...3cddcd6b9136061eb6b987aeaa6d4a6d2cae3bb7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.116@sha256:e3dffcce326673e17d0f4fb49ae32d385d4cb77cdc02b5a8c2c4ae692bb839dc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.116@sha256:204d4960d554ca431a1480c90091866f0e691bca98adde6c2b75b18d618b488f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.116@sha256:af6c4545ceb409a38b05b81c9f03bb9495132fc2420146802d979b929229b910` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.116@sha256:af6c4545ceb409a38b05b81c9f03bb9495132fc2420146802d979b929229b910` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.116@sha256:35bed140ec31c3d7be896d401a4506d66e4991b3bb5362501b0c797bf85ba57d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.116@sha256:fcc19f480524113d7c4c1bbd1770b5936d582f7bb96d58eb7f21080ce1fa7e00` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.116@sha256:9570e353660023e32bbae600d520d6749b2a1803981754819988f2cf6a942e04` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.116@sha256:dc70cb1e5b229a61eff43bffdb388ac3b58cb405e5c91bd91b3a59c133ac4ece` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.116@sha256:9d7b624eab4a638f64618752eaab4d0f26875abd163f361f5592b3a5e25cb8c1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.116.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.115

<!-- source-commit: cc61ba4edc3e0063960961a1ffc019bc540ae4d5 version: 1.0.17-develop.115 -->
Published 2026-12-24. Archive SHA-256 `d696f0b097ee661b32c3847c4f2f3eeff087d768708dd1b81439a5f6f1722a19`.

- Change: List the intake forms in crop stage order (#505)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@cc61ba4edc3e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/cc61ba4edc3e0063960961a1ffc019bc540ae4d5)
- Changes since 1.0.17-develop.114: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d7edd730ee4d0263b0cb346462d41a03defdebb9...cc61ba4edc3e0063960961a1ffc019bc540ae4d5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.115@sha256:aedb9a2c7eb5ebd5e5fd64f90c34f93b797ca74fabb437e06809d9d41e475095` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.115@sha256:d3ac77aa06bc0e6d406455655c50c04e3a930268efb9f8a2feaf699a2b7594a2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.115@sha256:5d260409ca831034001454567065d9fd718cd109e9e9727bce97a55499aa9d29` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.115@sha256:5d260409ca831034001454567065d9fd718cd109e9e9727bce97a55499aa9d29` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.115@sha256:a5e266236cc28fb04e9a4feb330eb8cd8c243cd4d2889c82b197b19c3d2ab007` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.115@sha256:d58116e1598e38ecb814d832913bd5ddf6d292aab9819b9071d0be949cc5d259` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.115@sha256:ae2c1f84f3cc1fdbcaead2a8c8cf5477942a9aefb8811c8fc8508120a669b0e4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.115@sha256:029a5f9c3f8200ce103321b1ee759d06c53b8f209d051a88f0fa98dad164d079` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.115@sha256:8d19bc94073522f86334bc295a101b70974b22353fdfab01b6a80f46574f5a91` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.115.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.114

<!-- source-commit: d7edd730ee4d0263b0cb346462d41a03defdebb9 version: 1.0.17-develop.114 -->
Published 2026-12-24. Archive SHA-256 `39386bfb1ee5542e9053e9702319a185f9ad5d8ab056c728f7635c2579cba98c`.

- Change: Pick dates in the Gregorian calendar (#510)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d7edd730ee4d](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d7edd730ee4d0263b0cb346462d41a03defdebb9)
- Changes since 1.0.17-develop.113: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f0759ca7cba413a836107acee640df45cb782827...d7edd730ee4d0263b0cb346462d41a03defdebb9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.114@sha256:cd7978ac79a4486c3dc4f6a3d1352b4e8063be81864dec4aa8faa59a230f99d6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.114@sha256:a40a22969f2e04670a93d7c5c42ef31f55135068a9baae9c2b58efcd9dcf9e9a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.114@sha256:29f58266eeafba835bd91a3b6a62e5e0e89b389edec6e250570c9c1eb90129ec` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.114@sha256:29f58266eeafba835bd91a3b6a62e5e0e89b389edec6e250570c9c1eb90129ec` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.114@sha256:a9248e163226245c28e1cc6f22105824b4d5666d80c9e9a48332ee147edb94c4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.114@sha256:07f3656dd983ff8e7e68312f638012283816921a777b3b00496cf15eae83f17c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.114@sha256:d9b2430225d4ac99f85f1f1bb6f48cd265dc2ad2c75ef4bc5b6396eaece6a21f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.114@sha256:0172dedf270dbd8bcd56a39c8277f7e38141ed6947f7bb0e25d8951dc6665359` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.114@sha256:80334cc77f0cc5726152f15c311950611dd532715e6d6bbabc990238445afea8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.114.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.113

<!-- source-commit: f0759ca7cba413a836107acee640df45cb782827 version: 1.0.17-develop.113 -->
Published 2026-12-23. Archive SHA-256 `052b5f48a74095daf81f797a8b08cf3f8cc2a70b39763316f1d38cdcb287531f`.

- Change: Add the registry developer guide and shared team skills (#503)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f0759ca7cba4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f0759ca7cba413a836107acee640df45cb782827)
- Changes since 1.0.17-develop.112: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/cfeb5b6cbbce2a372f87b3c1df7174a2a7840710...f0759ca7cba413a836107acee640df45cb782827

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.113@sha256:045b52e3a9768e5d4609342f8e9da772904f2d33adc8294c479dc9100e7ebd63` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.113@sha256:d8b0e01267ea62408125e6334a7f60dce5e8faed621c2ad2e24ca75f6bde99ed` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.113@sha256:ca2c1b1d93e0ad732f50c0879249d4a00949a0753831bcc7f28f2cf5b2d457d2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.113@sha256:ca2c1b1d93e0ad732f50c0879249d4a00949a0753831bcc7f28f2cf5b2d457d2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.113@sha256:66603c6456d9b1d67af0fcb450e2d938f18ec87c79836a94473df3f1eee7aa79` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.113@sha256:c870f6d7e8182ad94ad2c2282ed7bfa624b1b324f7cf97e28f67c0c8f82af4b7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.113@sha256:af081e0877c90e8fdc21e8061e2f9376a5546d7c19a9588a25b7f846f2610482` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.113@sha256:f54693f5e8ab10b7bc2b112ceb29a09d86b9d78311db448e3fbfa52e51bb5a5a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.113@sha256:5eb81d9399fc0b576967dc20d9cf49fecd405100e256e68711d8adce4f0d1a02` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.113.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.112

<!-- source-commit: cfeb5b6cbbce2a372f87b3c1df7174a2a7840710 version: 1.0.17-develop.112 -->
Published 2026-12-23. Archive SHA-256 `b488a309c742489d70b21fc2ee80d16213357fcdcd3ea6756146909fbd5ec699`.

- Change: Turn a completed iFarm activity sent to the Partner API into a crop intake (IFARM_TO_CROP_INTAKE) (#496)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@cfeb5b6cbbce](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/cfeb5b6cbbce2a372f87b3c1df7174a2a7840710)
- Changes since 1.0.17-develop.111: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7a602a88df22e8a5995dae5e710b39febfa83cee...cfeb5b6cbbce2a372f87b3c1df7174a2a7840710

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.112@sha256:47025a570ff462fb0619497848de41b22b1631af69bcb69b275203692b7ea738` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.112@sha256:01725d26ca7cd6fc364dd9bbe783a6d5f788aa1c606d126d007020891f3b5a7e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.112@sha256:812d089f0d286273c4b7f78cefc0b9c462ead8d8e1954365efea9a6590c84dea` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.112@sha256:812d089f0d286273c4b7f78cefc0b9c462ead8d8e1954365efea9a6590c84dea` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.112@sha256:8408f6a0cc6e72d33a107b3cba7cdd0009ab683dbb9cbdebc88d11e15709b08e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.112@sha256:adb2148f1ca122c06dd0ac8ffc6cb76563429bef80b3211670b7ecc437a775bc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.112@sha256:e8a760dfaa743c7ece1abb52abe04ab21c18e8e6cd02fd3262dcb1281ae11216` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.112@sha256:3a9e1922effa5b9392af7c72deb255e19f939446bbc9ba2bd0c132fa82727998` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.112@sha256:7a8894521c1d75beab06640be93dcc11b5b2db721087735dbce012cd76fb39f0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.112.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.111

<!-- source-commit: 7a602a88df22e8a5995dae5e710b39febfa83cee version: 1.0.17-develop.111 -->
Published 2026-12-23. Archive SHA-256 `9eed2ab3a3cca140744ca36c5a1a858ef16df8efe285705a2ea2834ad4bde453`.

- Change: Show the Farmer ID, or the FAN when there is none, as the Submissions ID (#499)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7a602a88df22](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7a602a88df22e8a5995dae5e710b39febfa83cee)
- Changes since 1.0.17-develop.110: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b403ea14c4e041318565f6b0e0a1a9391e113cce...7a602a88df22e8a5995dae5e710b39febfa83cee

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.111@sha256:f76e3380dd28fc9bff39c00a5ad0fcf7cb9a49576ad94ba51ca688b3fa61c13f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.111@sha256:803824ab5a7f774d4cea399d9e43d55dc96bb5b47602ab87ac49d195cb660004` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.111@sha256:2c8375f495e064fec1134a0beacd448b3f8703e0f093feab6ae3ad85c78e648d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.111@sha256:2c8375f495e064fec1134a0beacd448b3f8703e0f093feab6ae3ad85c78e648d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.111@sha256:d1f489addbb67e2bb71d0cdc74388f2d21834b04626d1ecf884cc667c8a7d6e3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.111@sha256:8afaab38569c13b75cb4aa8e51fe2219abb50d4bac5cc436f6f0d15fc32dff89` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.111@sha256:b041949345dce3a6dc713378e025e23716b2a17e5bf5db0f1550d7df91048664` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.111@sha256:3349958f1cef7b6d8c13d8b36882cd720defd01c59c0e63ab102e574b86d6ce4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.111@sha256:7a9e8db5c3a262bc13685a669b8503c04e912e73debc1e229df77bf1d6593a8c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.111.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.110

<!-- source-commit: b403ea14c4e041318565f6b0e0a1a9391e113cce version: 1.0.17-develop.110 -->
Published 2026-12-23. Archive SHA-256 `32740b52f5e14e0955c96fdfc54159ef7eef2a14aea2e44c1780ce00a429a50a`.

- Change: Remove the farmer_reference package; fetch an unknown farmer through OpenG2P's enrichment step (#488)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b403ea14c4e0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b403ea14c4e041318565f6b0e0a1a9391e113cce)
- Changes since 1.0.17-develop.109: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/199dda6b4c85252e37d899188f8d22c7c98eb71b...b403ea14c4e041318565f6b0e0a1a9391e113cce

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.110@sha256:aede1d8bf0209665b16a0724872b34b1aca3fecc1652d1226cb8963474ba33f7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.110@sha256:7ff1e4ed0659bdd79126faec4ba09c0f73f0e21e5116870527aa2c0d7590f561` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.110@sha256:3c9f0584014296e7b5a2ceca634055cb004d26e96c387baa156a01718898cfa0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.110@sha256:3c9f0584014296e7b5a2ceca634055cb004d26e96c387baa156a01718898cfa0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.110@sha256:68a633d591feee1dc015bc286191a46574b3f21b3b4fca2e07a868a54d382a39` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.110@sha256:a8781d9b4a0b8e5ea75c977cb84625629fa2789d631b9d002e637a30a08738bb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.110@sha256:aa915472952020642cdc32dafe22bd1253bcb6499b9c4005adfbea038bc9b297` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.110@sha256:a24703ef95e84772aa07fc7bb2a204e1b7b755f1f9173b20dbbf0ba4f94069c7` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.110@sha256:814cc87856914ecd4d90040fde439e107345b4f3f46a8af1dd333830b758613b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.110.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.109

<!-- source-commit: 199dda6b4c85252e37d899188f8d22c7c98eb71b version: 1.0.17-develop.109 -->
Published 2026-12-23. Archive SHA-256 `27261c5ca1a326ed919016516038e5fd77b2f1f2f8326617e127509e812ea6f9`.

- Change: Refuse file import rows with missing values or location names (#498)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@199dda6b4c85](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/199dda6b4c85252e37d899188f8d22c7c98eb71b)
- Changes since 1.0.17-develop.108: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/40fae59dceb94c732764448cecc6cb9f640fdf12...199dda6b4c85252e37d899188f8d22c7c98eb71b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.109@sha256:4085ab489d832a469dd8f28e237be8a515a79293afcdb71a49067f6afe7e4a54` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.109@sha256:53b5ac367fcb810d819c52a92c04516796d77eeda1054a89491a5a390b685d59` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.109@sha256:5d273f579e624effbf5bb5ecb8be7d1e84ca9d3a36fb96926b9cd4534fcfed2e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.109@sha256:5d273f579e624effbf5bb5ecb8be7d1e84ca9d3a36fb96926b9cd4534fcfed2e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.109@sha256:94e8ab31ab6a9d6dd225afa1176c16f58ef2d2ad6fed65a370b38053ce4aa484` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.109@sha256:02a555d15d206ec625489e4e95cce9977168c1cbbe27af6c7a6efef77ddc6899` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.109@sha256:7fad703ddb45d0ca09b39d5f772be286b03071649244e4f8861903d7ec044184` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.109@sha256:39688fb107b40ba40f094d12e2a0da667eff59f71f024c35e3f95fa5dbfb9366` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.109@sha256:209249ac6c6949b8adefe45754751113b5c87d5dcd411cb040319a1d024173bb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.109.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.108

<!-- source-commit: 40fae59dceb94c732764448cecc6cb9f640fdf12 version: 1.0.17-develop.108 -->
Published 2026-12-22. Archive SHA-256 `acdcf45d3e2195aae19f274c0738337882a83ad8d3b240be363c5b405aaf9e1b`.

- Change: Let the Crop ODK forms upload again: require only the FAN when Farmer ID is empty (#494)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@40fae59dceb9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/40fae59dceb94c732764448cecc6cb9f640fdf12)
- Changes since 1.0.17-develop.107: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8c79ab448577566ea4249fefcc8b0ecc8dfd47be...40fae59dceb94c732764448cecc6cb9f640fdf12

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.108@sha256:4876c373e1be1af01566a47c7b8984721d2a22f3330fc70224f1e61ac2fa6536` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.108@sha256:95dd590ddb89cf46f15edd474913f3599f9079e25b88bdcbe660a701f1d0a0ea` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.108@sha256:beb5c199df2f4d6b6013a77bd5b2f6dd1821eab87edbe1a1d34db2face3eee16` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.108@sha256:beb5c199df2f4d6b6013a77bd5b2f6dd1821eab87edbe1a1d34db2face3eee16` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.108@sha256:957cbab59f1d0e202cb9e54e426301c9ac4d168f1fd0b7124b683e13a93067f1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.108@sha256:e0847e76f9be2d26e768c50721f2bf9bb5a05030ddf4504f533480d441559915` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.108@sha256:7c422a0127809c11a56798e2bccaa95ac767400535a574fc598bb0ae644c81b3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.108@sha256:0e33c53bc07d18b0f7e5ef8f628f80e20276ebff0a1f20addf3eedb07384c043` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.108@sha256:6ceafe09df55202f55e3c20628978401fc79ccd8fbebf9304b941181f1a490fb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.108.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.107

<!-- source-commit: 8c79ab448577566ea4249fefcc8b0ecc8dfd47be version: 1.0.17-develop.107 -->
Published 2026-12-22. Archive SHA-256 `9a3d306a9d9a8613fb183d2b28b2d284cb2b6796de2e5efa082c66cf3e9fb041`.

- Change: Take the season window only from Planning of the same crop year and season (#493)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8c79ab448577](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8c79ab448577566ea4249fefcc8b0ecc8dfd47be)
- Changes since 1.0.17-develop.106: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9304aad2624469c9cd7ccfc2a8a645c17bde6476...8c79ab448577566ea4249fefcc8b0ecc8dfd47be

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.107@sha256:0e7173b1de972b4be3f9b6229308b772ba2b5db71017d535a474b3e1340d2918` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.107@sha256:47cbdb95001f7823131a9a851d38f8d543c9232d6ecb16501a3db98a6bd493e1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.107@sha256:8f1be0be3ae215e500319305262619fa27418e11635defa87041659c0e2807f5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.107@sha256:8f1be0be3ae215e500319305262619fa27418e11635defa87041659c0e2807f5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.107@sha256:ee0c83f8aa6a7cca76ac2dfdce94f410727b4b086dc8f51458596aacf38d79eb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.107@sha256:2522026abc98e132e1bb077b014519915ce50ebd16ab6e14885a4902660be64b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.107@sha256:4e80fc996876c5352e16a3c8941718d2b65153b9d204f05cad6fa9e649cef65b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.107@sha256:7b0d42589aa4966a61f47dc17b545bfdb54297a907396484a2bc441c4bc9cf97` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.107@sha256:d0c8b85a4e1b010d5765d568699f1a6ca423c9a6b273a7e6ea1b737e15a697e6` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.107.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.106

<!-- source-commit: 9304aad2624469c9cd7ccfc2a8a645c17bde6476 version: 1.0.17-develop.106 -->
Published 2026-12-22. Archive SHA-256 `aa6a3ad2eb90c6b2a877fee03ee4a87999846ad0e3265fc38edef98c1957d0ef`.

- Change: Use only the farmer's own records for the season window and land location (#491)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9304aad26244](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9304aad2624469c9cd7ccfc2a8a645c17bde6476)
- Changes since 1.0.17-develop.105: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/528ff1b1ce4cd4d51b0cbe9d8c139da3f8395b5a...9304aad2624469c9cd7ccfc2a8a645c17bde6476

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.106@sha256:cfa2f7ea8cc8bfdd5795d22d6d1a9f5f04272a124f2087e285e4a5a2722d4b9b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.106@sha256:0d450be4096d142c5e4f2dea8e104de2f9b1c0c9f1031a652bf9e9e359f140e7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.106@sha256:3ab5344ca8e817904ed8253a1f995e80ca2a7d44775058719b1e00bbf3690c6a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.106@sha256:3ab5344ca8e817904ed8253a1f995e80ca2a7d44775058719b1e00bbf3690c6a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.106@sha256:1e065cbcde7c18b20b69303c7d242b80a7489850339db2e41b67a942394782e4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.106@sha256:23913c6247904f5818797e55b01efe871694f8d59a6f127392212b6c38572950` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.106@sha256:407a1846494846eae2e8fd41532337a5ecdf182af122dd1fef04b9650fc13571` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.106@sha256:e976fdef4d9cceeec6a8f4776e2e7b15010f2521a4efe278fafcb453a1bead70` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.106@sha256:ce07c3f18c5c3ee6c2d17c5fd40bf51b1dfe89eee65d277255358808ca3e389e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.106.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.105

<!-- source-commit: 528ff1b1ce4cd4d51b0cbe9d8c139da3f8395b5a version: 1.0.17-develop.105 -->
Published 2026-12-22. Archive SHA-256 `b097a849744735909948dad50211872ac52363aaefd5528e33306454703b9c2e`.

- Change: Refuse ODK answers that do not fit and keep error text out of logs (#490)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@528ff1b1ce4c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/528ff1b1ce4cd4d51b0cbe9d8c139da3f8395b5a)
- Changes since 1.0.17-develop.104: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b8d0bd51e25a754e93302b39727c31e38432b610...528ff1b1ce4cd4d51b0cbe9d8c139da3f8395b5a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.105@sha256:8c3987630efeb1dbb1252054e16e00f20acd8bc117ac9dc73764f96b5a5efb24` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.105@sha256:76270fd79e23823f175e5324562970c70fca4bd82c74d761d1629b04a117fc40` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.105@sha256:c9999fc5e7accd8473b1b182121220a7225541c4fd489fff4fd0a473f93540db` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.105@sha256:c9999fc5e7accd8473b1b182121220a7225541c4fd489fff4fd0a473f93540db` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.105@sha256:2972d41edd0050b866717c6cd76ab205dcf734a9b46e5ecb2e119e824d460ac0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.105@sha256:4bce43f7234d49563e7ccf4a18ef082729ee91d5646a4a338b937fe6c86254a0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.105@sha256:6de73c046268a3a8ba1c62cd1a6d384c0c24bca5d22a72af03d1e1640a24b6b1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.105@sha256:17624c689bfe524a0494591c3a0fd48c9632f39365975be5d196d4d75c602863` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.105@sha256:4eac66eb5bbbf7c8f96efc423e55fb6c17b1d1bf6e59a20c1b44dd7f948d7de4` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.105.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.104

<!-- source-commit: b8d0bd51e25a754e93302b39727c31e38432b610 version: 1.0.17-develop.104 -->
Published 2026-12-22. Archive SHA-256 `4ff837ae70351d43ac53b304e97233e4ecacb647dcbbad5c6c171fafa06e8f6c`.

- Change: Ask for either the Farmer ID or the FAN, and name the number Fayda Alias Number (#484)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b8d0bd51e25a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b8d0bd51e25a754e93302b39727c31e38432b610)
- Changes since 1.0.17-develop.103: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c1de09ae2f1e26f88ce5ed5b526af6620ec50e86...b8d0bd51e25a754e93302b39727c31e38432b610

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.104@sha256:dc30c912300e9726ce3f6bbfac8682bc1d699bc196223c7634def9c3eadecc74` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.104@sha256:7ac1ef8fd92b1b0bb77cc29caefc57c85e3e28dd257d36025407995d55a42ac1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.104@sha256:920dc622c20422f06b6d486d7f322a76e4583cb4a2374b90631672e0f7ec2524` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.104@sha256:920dc622c20422f06b6d486d7f322a76e4583cb4a2374b90631672e0f7ec2524` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.104@sha256:3419dc51a3ebf77072ec1cf12eb32709edfe794f245f63354b356a2718a52104` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.104@sha256:611df1b447bd8a0c60f65466cd23d70f16a829aad4f2621317788c14b59dc139` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.104@sha256:3a7a87e2f481eaeeb864b27075f9380d52e635551f5ec587492fe9becb590d99` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.104@sha256:8bf13a476ff46f82f13c9e0eba8a8de78858df6b6f9a6761170a7afe32f418f0` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.104@sha256:6c4ae50d73cc1e3e7abae0be78062386ae3fe7ff8cef6b34916efcd914415827` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.104.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.103

<!-- source-commit: c1de09ae2f1e26f88ce5ed5b526af6620ec50e86 version: 1.0.17-develop.103 -->
Published 2026-12-22. Archive SHA-256 `0b99917a8b952f444ad2eb75d8dfe83c9b9fbedd52df6bdf3726c06facb6908d`.

- Change: Stop the worker reusing database connections across its event loops (#489)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c1de09ae2f1e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c1de09ae2f1e26f88ce5ed5b526af6620ec50e86)
- Changes since 1.0.17-develop.102: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f0da297c0b97a8297aa9ed9a0ab4d5f492c4982f...c1de09ae2f1e26f88ce5ed5b526af6620ec50e86

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.103@sha256:b2f15c10691277d4b4d010f381cd6684a98d9e03466f91679be6085d4815f8d2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.103@sha256:7909fa10c4416f0558459cc9fa2a265f40f0495569c8070132839864930c4395` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.103@sha256:e863bce9ec96452e384c0ef3d21735debc9e731a1cfd877dfaba28fd9cd17408` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.103@sha256:e863bce9ec96452e384c0ef3d21735debc9e731a1cfd877dfaba28fd9cd17408` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.103@sha256:5fa831a4535a92e1deac19cbbf9a615edd84565393a8cbf5048100af9328d733` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.103@sha256:d1773e7219d20ebf9a01919eca21f399dff2ed7d4f45431a21fc5959c0db5ab3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.103@sha256:9990244fd14987e03472c433f4fa67d1b1fad60fbc50ee9355c4d256ab6a9980` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.103@sha256:7a25342281342edb3becccfe17c028e87bb76379e70fddcd7e4118cfc645f427` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.103@sha256:3f8e2b730757a6f6a6ea8c77489ed19cd082effb7cb9ce230ccf42d0de1c59cb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.103.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.102

<!-- source-commit: f0da297c0b97a8297aa9ed9a0ab4d5f492c4982f version: 1.0.17-develop.102 -->
Published 2026-12-22. Archive SHA-256 `b58f740734d5bb32e95ef7523282f42d4cce7ba7912689e4288f148856f2ef1a`.

- Change: Keep blank ODK answers blank and show refusal messages as written (#487)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f0da297c0b97](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f0da297c0b97a8297aa9ed9a0ab4d5f492c4982f)
- Changes since 1.0.17-develop.101: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6b3f7c77e85ea404030fbec2c711869aa37bc452...f0da297c0b97a8297aa9ed9a0ab4d5f492c4982f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.102@sha256:39f46f81858e69609c790b3f3bc0a5da295fc0317fbcc9e36d81f128d4f52894` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.102@sha256:1869500a58bee1c9f10c7326481753cf8ae2a2ac77cfa18305e64bce7176acc0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.102@sha256:57e94363a3f5458531b2346546e65c50997452bb6e4e9e902f1e66913e43ecc0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.102@sha256:57e94363a3f5458531b2346546e65c50997452bb6e4e9e902f1e66913e43ecc0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.102@sha256:3cec09b4f893657d03cac987d1426b189607f075b0f46f7ad8158e4c458274b3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.102@sha256:38169a4b9b0735078c45dcb6a963607082449643faaab5779fcc0367b579116e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.102@sha256:cb802cc4649589a5a424ca19e9a0878d75b63c66a138e699482b57fe1df025af` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.102@sha256:fdd7d6e2f29d6a136c7cb48a54ec9908b645554621ba040327085e0a54fd5df1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.102@sha256:53dc833b5541b5542c1aa4c4ccda618cdaec40a3bc82ef987e81176861f17d75` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.102.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.101

<!-- source-commit: 6b3f7c77e85ea404030fbec2c711869aa37bc452 version: 1.0.17-develop.101 -->
Published 2026-12-22. Archive SHA-256 `2c3039ebe7e0be362e6810fcb6dd8388fa2dc62c262694a5926644bed7f4c9ab`.

- Change: Log the error type, not its text, in two intake and ingestion warnings (#486)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6b3f7c77e85e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6b3f7c77e85ea404030fbec2c711869aa37bc452)
- Changes since 1.0.17-develop.100: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0740830974a04c0aac31272846ccaa0be7314d54...6b3f7c77e85ea404030fbec2c711869aa37bc452

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.101@sha256:baf8f2eb7192cf908b6cfabe031fac83685a9404d93494115e6fbe1e4dfdb195` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.101@sha256:23654a18ab06065f1e566c5ec8502e1ceb1be393322b42f1234cd711660360eb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.101@sha256:cae15e131030d16957aed9cfc31641679216562292028a4634a0579ad7502340` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.101@sha256:cae15e131030d16957aed9cfc31641679216562292028a4634a0579ad7502340` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.101@sha256:03c7099cc3b039b1aa27cdc0147cd1d6003695b182542cf6047f0aeba1a9a408` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.101@sha256:2f3bc52db8c3928832849aa3b0766bd4c8ff764c2e23bdda16d2ff3d0a7b0c72` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.101@sha256:59b4dbe752244a82ec9298973e8487fb8f3b5083d3c9df9c1d5b9b94f2364550` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.101@sha256:5fa6a12ffa0075297afe9906be9aca9378942e9bce2ab6369889b2c861e6f8a2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.101@sha256:9ad9f1f999c6615b00399f5b5638df9e7b91ef9962b2927d20667602123f005e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.101.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.100

<!-- source-commit: 0740830974a04c0aac31272846ccaa0be7314d54 version: 1.0.17-develop.100 -->
Published 2026-12-22. Archive SHA-256 `7a6eaf6ed4f75d9799237385a3c8951444beb56da9c4ae0a847c1707ebebfa3a`.

- Change: Remove dead crop domain code and stop logging planning rows (#485)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0740830974a0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0740830974a04c0aac31272846ccaa0be7314d54)
- Changes since 1.0.17-develop.98: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9e6495772a80cf69ab28ae5e033ab851c35c6cd5...0740830974a04c0aac31272846ccaa0be7314d54

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.100@sha256:3586d171838558cb27729a650db6751d8c199cfb1bbd0cc8d3d6e933f837b3a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.100@sha256:05a536a5b297b731e21c9b1a247aba87ed546870083eba876faf192d2df8837d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.100@sha256:2f3eb32d17ab3057ea700ada79d3dfe0780b517869adffc6b322741e322110cd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.100@sha256:2f3eb32d17ab3057ea700ada79d3dfe0780b517869adffc6b322741e322110cd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.100@sha256:e01d451dad52d1aa9ba825256d3116e63358e05d37993dbc49d9871c98095b33` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.100@sha256:bddb366e4caf9428d77f65ea373c073de5c9f07f5da2deb0c93391109bbb53e4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.100@sha256:9f418bc3f93249710f7592e193cbf191c3bfbc2462475b03af3c81707b1408b4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.100@sha256:3ffa70e2aaf0704700659613895a9321a2c4be10842f7fd502873557e9531f49` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.100@sha256:e6050e142dc740503e28175f435a8070d92babbe8ce12d57b641d5575e82416f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.100.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.98

<!-- source-commit: 9e6495772a80cf69ab28ae5e033ab851c35c6cd5 version: 1.0.17-develop.98 -->
Published 2026-12-22. Archive SHA-256 `f5830282ac72ec577c18a975949749c666238b0e2413607c91ff587e8f899424`.

- Change: Pin openg2p-data to the crop category lists and rebuild the Crop ODK forms (#483)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9e6495772a80](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9e6495772a80cf69ab28ae5e033ab851c35c6cd5)
- Changes since 1.0.17-develop.97: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/acdddf3d2f77b75c8d210a6d71de06ab4b69f01f...9e6495772a80cf69ab28ae5e033ab851c35c6cd5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.98@sha256:7db581da20183982f9bb83e7da36ef338a7f156600138d5e821f37c8eb2456b0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.98@sha256:4f42e23550a96186c409a989ed2814631d73c608ec7d1657ebf334c24f9b33f2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.98@sha256:19dde4a3f93c6111a125e5d19141673627354138c6ccf88d95afaeee8d1180c2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.98@sha256:19dde4a3f93c6111a125e5d19141673627354138c6ccf88d95afaeee8d1180c2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.98@sha256:7dad69ac6acde955e2e2472149124ebfba9b04be42748ec37289935554f3bab5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.98@sha256:35d0115e24c46fe6f06220176c3aee46b3e52b75a7a145d6c855662b085ca898` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.98@sha256:8f4c9803ec21166345d99060153ed0713adff1f6bceeb09b56a9c2fcde47fa2e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.98@sha256:f77389e90dee15230e2746e25bfa5e81c25550ce21bfddc4e5fef81cbb41d033` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.98@sha256:69ed763914b45defde835f990d12daada961ad85497fc0c58eac89819a0b3dcc` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.98.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.97

<!-- source-commit: acdddf3d2f77b75c8d210a6d71de06ab4b69f01f version: 1.0.17-develop.97 -->
Published 2026-12-22. Archive SHA-256 `18876dbfeca4bfae553ca4f88a80eea1325bbc896c7d4873f38e15b2575a966e`.

- Change: Ask the crop category before the crop; Cultivation copies the crop location from the plan (#479)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@acdddf3d2f77](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/acdddf3d2f77b75c8d210a6d71de06ab4b69f01f)
- Changes since 1.0.17-develop.96: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1f559de8608c470ab99d495bd1ef80ee92b961eb...acdddf3d2f77b75c8d210a6d71de06ab4b69f01f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.97@sha256:841a919fe6242fb7f4612d7940e676f75b5dba15c8c925da8691034938d7f6b3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.97@sha256:dff08a1b3aa349b07ec729b6158e7f984fcfa07ab00af8f4f40257aa6d6455d1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.97@sha256:2f7bba976bc7dd68bf9e8b886920d455d840fcef64f132b8cd30ce5e0b8872d3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.97@sha256:2f7bba976bc7dd68bf9e8b886920d455d840fcef64f132b8cd30ce5e0b8872d3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.97@sha256:18ab6f2e7faf7861f8504ac08f40e984c43f2106c81cab93c8bca8ab2f5d846c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.97@sha256:6b3993d000978b715f694e3131e49c7644f2f8acb19ca8a6d01da14ba42a7c8d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.97@sha256:de8adc8571d4df91fa0961f69bdf9d938adda04b5f33d18f6cf8947c29b73b75` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.97@sha256:c4a6263410d1ca290fcc520d0df2bbbac7c8ccec1699207933497204daf6539d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.97@sha256:b0c900ccd9e76675409665930503d37b560f695fa640d878eaf5db051915faa6` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.97.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-develop.96

<!-- source-commit: 1f559de8608c470ab99d495bd1ef80ee92b961eb version: 1.0.17-develop.96 -->
Published 2026-12-22. Archive SHA-256 `faecb55e75c52cbacfcfe54ce1efdd0be8599b3e7484fcdc97fd9223570a88b6`.

- Change: Open submissions in List view; make Crop location read-only and fix negative coordinates in file import (#481)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1f559de8608c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1f559de8608c470ab99d495bd1ef80ee92b961eb)
- Changes since 1.0.16-develop.95: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/282bcf83e30d5b9cdb9d60b3dbedc29921e3964c...1f559de8608c470ab99d495bd1ef80ee92b961eb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-develop.96@sha256:d20f2766804229f811f106f468ff2a822d7c93e3e104748673e6de2702aea093` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-develop.96@sha256:4c29eb5c85a812fba7318dfe34ff5049f007369ba52cb416b345b9af3b28023e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.96@sha256:5926560329f308d764c5cb31570070037c033750ae6594e948605d4f709bd3e4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-develop.96@sha256:5926560329f308d764c5cb31570070037c033750ae6594e948605d4f709bd3e4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-develop.96@sha256:1ce4df57dd512afdccc4d0c1f32acb2600c4fb7cbb760aae37652b8d3bf87c58` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-develop.96@sha256:246ed8833365226bfc96321fc7c4aeb548d916319a3e9d66dd412cf772e17576` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-develop.96@sha256:a34fb196e7461ab6b70765ab6e138b4d9ddfcb989fcd1228eefa8678e72e43c4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-develop.96@sha256:8ff86fb84ee35d0c89f21463f36a011fc362edb17d44aa38e7ca0c5c32fb1e95` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-develop.96@sha256:723b0d396ea1ea7a5391e2cc53e25d64efc9d3bb5b43e65734faad9239094188` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.17-develop.96.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.16-develop.95

<!-- source-commit: 282bcf83e30d5b9cdb9d60b3dbedc29921e3964c version: 1.0.16-develop.95 -->
Published 2026-12-22. Archive SHA-256 `cc989b0f0ca883967c9d0b351155552203d86e1d6215c380694f69c862aa776c`.

- Change: Ignore registration date when deciding a Farmer notice is status-only (#478)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@282bcf83e30d](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/282bcf83e30d5b9cdb9d60b3dbedc29921e3964c)
- Changes since 1.0.16-develop.94: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/95d8403d332a47de7c58656f323fa50464a79129...282bcf83e30d5b9cdb9d60b3dbedc29921e3964c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.16-develop.95@sha256:ce9e6636a75e3332ab00a3a35b4528451e0c4c194be0082256107596e15fbba2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.16-develop.95@sha256:a408da15a937e2b86fa05d33ea5c2bad1a75ba44afde6252badd48fbc6631d72` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-develop.95@sha256:6013406c41264d6a560dbd3d6c3c0f35a1763a3f77a44ea84915f346af17bc0e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-develop.95@sha256:6013406c41264d6a560dbd3d6c3c0f35a1763a3f77a44ea84915f346af17bc0e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.16-develop.95@sha256:921c4f4bf381475f040c25b93a3e542f1ea900a1594b9ff3731bfc0e51d6a29f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.95@sha256:aed20b2c267c33f30be071b9f026df7b68a0083cdb90e990af07bdbb488a5b9d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.95@sha256:6514ef23ca587b3f058adf378063e148077add0174a0969f64923ec8578eb938` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.16-develop.95@sha256:d13f09be7cd29ccac361113f0bbbf2a83971c8a4c056ac328deca2c07cb354b3` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.16-develop.95@sha256:fab72abafe690d9c42d035b56a2b0e2b9ff50ec653e622c34520c70b003a3bf0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.16-develop.95.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.16-develop.94

<!-- source-commit: 95d8403d332a47de7c58656f323fa50464a79129 version: 1.0.16-develop.94 -->
Published 2026-12-21. Archive SHA-256 `889ce15fb1c3847f17b5ff970409ee9862c37a44a2aad021b399d61a30959b4c`.

- Change: Remove fayda_fin from CropSown search results and search text (#477)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@95d8403d332a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/95d8403d332a47de7c58656f323fa50464a79129)
- Changes since 1.0.16-develop.93: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1c6976a86063012d2d873b0a39bf572d2d9332bd...95d8403d332a47de7c58656f323fa50464a79129

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.16-develop.94@sha256:26e92fb46d8f3c14ad90d3644bfbacb83e3642b67969aa396c9e2d5d5a9da708` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.16-develop.94@sha256:89d0c4cf2c05f118ba38af08aef5d750463ec6b04fd04d86e538b9623666de43` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-develop.94@sha256:ae25e1b15ea3523e0bf375283a341b5bf50e32b4abf6a2d7bad38242c4f6b970` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-develop.94@sha256:ae25e1b15ea3523e0bf375283a341b5bf50e32b4abf6a2d7bad38242c4f6b970` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.16-develop.94@sha256:869321be96801668856913e14efcaef85e171e9b970a8cf86d5d0f516e39352e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.94@sha256:349d613b83453f5386f31ab3100dd9027d91e1887d64fd488184fd7ed8cd026f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.94@sha256:5622bc7bc6f57d611d99e1a3fcb9279fe6be9b7d2f7a935fd75e073f68a5d83c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.16-develop.94@sha256:79f8ead7e01a39a8415caf214af88040ce4cc5c78f88f37187c7cce8e843454b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.16-develop.94@sha256:d3c3340c7cf7d0ce688c796e06f78fe4d2b37d74d28fd309f2a4972d1d55538f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.16-develop.94.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.16-develop.93

<!-- source-commit: 1c6976a86063012d2d873b0a39bf572d2d9332bd version: 1.0.16-develop.93 -->
Published 2026-12-21. Archive SHA-256 `0e40174e110b260d279c844391ac2caf53356c198a5087a1d1b1f72519a72017`.

- Change: chore: bump release version to 1.0.16
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1c6976a86063](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1c6976a86063012d2d873b0a39bf572d2d9332bd)
- Changes since 1.0.15-develop.92: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5779b46b37e0f319b11922531a2a722ae5eae46f...1c6976a86063012d2d873b0a39bf572d2d9332bd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.16-develop.93@sha256:98cfe7d9782c3caee39ab5ae93cbe6707c2b759b25427757d9ea29bc91f7e279` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.16-develop.93@sha256:1b6c408c4461bb8b9c2c7ee55c126a26ed7a14f1b1fdc38e66321e2a07b981c4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-develop.93@sha256:75e5270859727b9354e27f79c38f96fe854beb569f018601dd374db26f78a3f2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-develop.93@sha256:75e5270859727b9354e27f79c38f96fe854beb569f018601dd374db26f78a3f2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.16-develop.93@sha256:03613c69a1efed9c1cf7e9dceac38aa41dc4cd533c2d5b7dc950929ad66c47ea` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.16-develop.93@sha256:628d8fb532ff623e01a73c95604028aa5e4a5054a03fa027c20cdd601e2d456a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.16-develop.93@sha256:602d98e71558c281d9ac9d3d6c07d81b9dfa41a65ba8919c836209ceaa2e6392` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.16-develop.93@sha256:7f74c5f51c85e92f606d474928df8ec126321acb133a0307a10660cc733ac9fa` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.16-develop.93@sha256:5f5d7fa9e69e93c33c59ca6fbec79e2356829fdabd064aa48f8858548a88987e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.16-develop.93.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.15-develop.92

<!-- source-commit: 5779b46b37e0f319b11922531a2a722ae5eae46f version: 1.0.15-develop.92 -->
Published 2026-12-21. Archive SHA-256 `054ca1ac692610d399bcb885b6386f05a98e1b62a8eec2e473d17b9aad440a04`.

- Change: Raise only the Record status request on Farmer status-only notices (#475)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5779b46b37e0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5779b46b37e0f319b11922531a2a722ae5eae46f)
- Changes since 1.0.15-develop.91: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58...5779b46b37e0f319b11922531a2a722ae5eae46f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.15-develop.92@sha256:6adaa3432cfcde9d776599405a8bde0272898ed8f2d2f0b3ceb6922d944b298b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.15-develop.92@sha256:a9964857c0091e44a387128ab9f8ef6443addfdfd69260c58679427b7e8bb736` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.15-develop.92@sha256:aea7e55c762d087e0ec12e68e9541310e7be4a53e3c8f3b86b9aae5dcaf9b393` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.15-develop.92@sha256:aea7e55c762d087e0ec12e68e9541310e7be4a53e3c8f3b86b9aae5dcaf9b393` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.15-develop.92@sha256:684deb979e72f1866d3242057dde7dfc69e4efb48cd7782aa1861906b3354ecf` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.92@sha256:82faceab4eb0180b342cd618b17378de26f4e3c994095175b4ddce3467c73a55` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.92@sha256:775c0db395a0ad846d35afaeb3b6e03500378e7bdb4a6667a2ada6e1c7d29b2d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.15-develop.92@sha256:bc88043268307c2d7bc4f659ffb98a1b8e5a39fc86a95cf56862cf2d23346e61` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.15-develop.92@sha256:9a0be990650440455cfc18646f9a6a41e50118efcb9145c3b033c4f86e045811` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.15-develop.92.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.15-develop.91

<!-- source-commit: bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58 version: 1.0.15-develop.91 -->
Published 2026-12-21. Archive SHA-256 `e106342ba3fd2cbec782753d0c6f365410208161066e40a698de804574acbc7d`.

- Change: Include fayda_fin in CropSown and Farmer construct_search_text (#473)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@bee60ddb0dd3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58)
- Changes since 1.0.14-develop.90: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9fe198a753382a999ae81562df707123f19fcf34...bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.15-develop.91@sha256:ea724afd86b87f0c98a0c575de49160444b5ec9993437ac93c525b2bc13be32e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.15-develop.91@sha256:28196a4f4b0bfeac21257a6caf43d3c41d915c759decdad2cfa7e22c58520e2e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.15-develop.91@sha256:2822d97b3efaa471e35a625c988e03ecce1c9f748f63e7efa58d4a71ec1e3278` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.15-develop.91@sha256:2822d97b3efaa471e35a625c988e03ecce1c9f748f63e7efa58d4a71ec1e3278` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.15-develop.91@sha256:4e2bc2a91d4e3c7bdc8847407c2888a2b5eae43eb7bea2f3ed77050c594b139c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.15-develop.91@sha256:d5a88037e038eda401e53e11143a50654b0b6174d3548379378fa38127b8e360` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.15-develop.91@sha256:76998afc0a221140ec192ed8e7f0324e605ba446fddbffc0232c479d677a93a6` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.15-develop.91@sha256:c0e0c08e40e58c74145b19ab83073e185c2f18b3f7e60798a8f0007115eb69cb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.15-develop.91@sha256:55d3bbf7cbcd50b4bfbbd69318f34efe95f5508a2e739812a52d0e6a72f2632b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.15-develop.91.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.14-develop.90

<!-- source-commit: 9fe198a753382a999ae81562df707123f19fcf34 version: 1.0.14-develop.90 -->
Published 2026-12-21. Archive SHA-256 `971507b5a87aee0be31325d44080dc75f3f0f75d10181e7e50f5ccfdba6f8f50`.

- Change: Keep what a Planning row fills into a Cultivation row when the staff portal saves it (#472)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9fe198a75338](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9fe198a753382a999ae81562df707123f19fcf34)
- Changes since 1.0.14-develop.89: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/766c3778a830e866e42cf74c96d0cf2a560419c8...9fe198a753382a999ae81562df707123f19fcf34

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.14-develop.90@sha256:83022dd84c21fd161463f136aa361b91948eb04be76383f226058c6cd0c1364c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.14-develop.90@sha256:be44ff65d3269cbcd1e0494840ac90f98a23cc0b893695adb02e6d547528d00f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.14-develop.90@sha256:a11089959818cfce8e1e87e8f8ada22cce78ebce0aada684288bd110a1aee080` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.14-develop.90@sha256:a11089959818cfce8e1e87e8f8ada22cce78ebce0aada684288bd110a1aee080` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.14-develop.90@sha256:0e5c6eaf0b8a05d5318fc4a9104981d19f6ee5ae178f3f7ab4c1c8aa9658f35c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.14-develop.90@sha256:32d02403e566011cda95837e12d8633b99faf9541bf7bb85d86fe5df6e738ec7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.14-develop.90@sha256:b83da6a61bc37099766df0151144438ea8e1879e26cd11dde103a7a642d4e029` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.14-develop.90@sha256:65e278133e9d0e8c8f60ee5d80cdd44e629281d6f80ebfd3239be3c2fa2822d6` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.14-develop.90@sha256:c8ac781da43a82cfc9a0aba6858d8d4e70aea184bfb9a984da6ea87eff294c1f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.14-develop.90.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.14-develop.89

<!-- source-commit: 766c3778a830e866e42cf74c96d0cf2a560419c8 version: 1.0.14-develop.89 -->
Published 2026-12-21. Archive SHA-256 `86c28d39138db3962341be323d462860ce5c4dc10c6a6b1f1f77f0f75478f7dc`.

- Change: Sync staging into develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@766c3778a830](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/766c3778a830e866e42cf74c96d0cf2a560419c8)
- Changes since 1.0.13-develop.87: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d...766c3778a830e866e42cf74c96d0cf2a560419c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.14-develop.89@sha256:130e3c9aef5cab066ac3d98efce32d770065cb6090f34b9bb712214ed49ec5b1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.14-develop.89@sha256:437978b657578a9cfb7011961558ae049ccb33c96c775f0299e45a6a296fe93a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.14-develop.89@sha256:ac7f61692d1b3e63744e09bf09e7183d6abc73c26b7f190c3b30aeefc5905901` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.14-develop.89@sha256:ac7f61692d1b3e63744e09bf09e7183d6abc73c26b7f190c3b30aeefc5905901` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.14-develop.89@sha256:88c3ca11a6c8b90eba12fa6c3fc73351edee0788a3f6438ac3b0be3443345588` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.14-develop.89@sha256:5777e78df91873f1eec50db6b7afce0c0b8189de5a8baa595d2ae0f59fd06e85` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.14-develop.89@sha256:fbfa756dfb6eb3d98c0ec25ec9dd5ed9d30acbbdbb91f6189e77a119dbffa95f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.14-develop.89@sha256:3e2c490b76cf26b8278aa5b64ea8105a1f61000b328207470dd2cfa46ff688d4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.14-develop.89@sha256:9a36405cb9ff9c41dcfe618fcb77323bf9bd4b894b18e93027ee67bf29c3c73a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.14-develop.89.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.13-develop.87

<!-- source-commit: ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d version: 1.0.13-develop.87 -->
Published 2026-12-21. Archive SHA-256 `f315a4747e99cde82715deba41986330c4a374e204d0e05de9e51ab31dd06357`.

- Change: chore: bump release version to 1.0.13
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ca3c2dcb6771](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d)
- Changes since 1.0.12-develop.86: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8cb530105401eed16ba6ea40d490f4a572cf023d...ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.13-develop.87@sha256:d5bffbd03e97819d884bbfcd15be1635a1241d3424fa047a28af358bf477362b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.13-develop.87@sha256:a1dcfbc25275697cf119696045d7cbf24326d1eab1853b579a48bebead84c0e1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.13-develop.87@sha256:fc1428f7a950b15274185887024e5db66d839ba38295587a6d2acf4b5f2e1116` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.13-develop.87@sha256:fc1428f7a950b15274185887024e5db66d839ba38295587a6d2acf4b5f2e1116` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.13-develop.87@sha256:b6c76d11057990fb9642fb2149a36b5729ffe40dabeaee0df3f55a85cd1f9b94` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.13-develop.87@sha256:aa2595dad8e8bd2250723006e27f6145b222c19fe4e4bd8efab3c6976f018c1a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.13-develop.87@sha256:0870f4a24662b8d543b743dba306ca27ecce0dfb5735f0a8db88f656a3b85089` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.13-develop.87@sha256:0541a40306a17204f29ade3622bd4db7508b1a4f05c0b728a8cfe56fbacacf47` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.13-develop.87@sha256:1b99cacf3cf39e9fb116b917fdb20653f88fe8b99ff1d3d7c3f5529272d0cdf1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.13-develop.87.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.12-develop.86

<!-- source-commit: 8cb530105401eed16ba6ea40d490f4a572cf023d version: 1.0.12-develop.86 -->
Published 2026-12-21. Archive SHA-256 `3e7a638db01c3cad66ae8394f9b6e36dbc9e14d1385831398b70f0168276fa5b`.

- Change: Raise Farmer status change requests from the Celery worker and preserve registration date (#465)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8cb530105401](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8cb530105401eed16ba6ea40d490f4a572cf023d)
- Changes since 1.0.12-develop.85: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7b73829bc80eaacd41990e6fcd3fc63b1a06b729...8cb530105401eed16ba6ea40d490f4a572cf023d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.12-develop.86@sha256:c20e2e2d87d9d1747745bea740e8bef046829caabc434a5acf7b0e2e4412c698` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.12-develop.86@sha256:cd151121fa4b59fc933c3d7e2730df69f2e6f5008b7141eb42a1e85be42fd823` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.12-develop.86@sha256:0a038ef21c7e2c22f067f3e6ab6f04d87a4254904401218b7291285b1df101c8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.12-develop.86@sha256:0a038ef21c7e2c22f067f3e6ab6f04d87a4254904401218b7291285b1df101c8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.12-develop.86@sha256:30237ec8aba0df8e2067919b01ff1e3b8feddececcf26b33fd4d43d422ff95e6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.86@sha256:ed8c56b06f090804babb66f7c350dd3112d533d1ae8c8c2e7adbe255ca66ad82` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.86@sha256:a0cb751e7d12e804e9f8ef137b7194d9d4ff6fa5035be168cb2bd16ede6d9334` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.12-develop.86@sha256:9394c68d9f5a6266aad9fc894d02c4e3cbff4f2f18f5a2852cc555cbc4bf65c5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.12-develop.86@sha256:b7345c75878a1d3f25e179e3233911cc8ace5d918ccd87b6c22e54a522b60618` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.12-develop.86.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.12-develop.85

<!-- source-commit: 7b73829bc80eaacd41990e6fcd3fc63b1a06b729 version: 1.0.12-develop.85 -->
Published 2026-12-21. Archive SHA-256 `6935494a2ebaa8e8252c5a589928c3e692f3144b6d0d1571b2457784e6f1e4ca`.

- Change: Show Ethiopian calendar labels for Crop year (#463)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7b73829bc80e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7b73829bc80eaacd41990e6fcd3fc63b1a06b729)
- Changes since 1.0.11-develop.84: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/aa8727cd31a18ff083a5c453fe29dc17216d343b...7b73829bc80eaacd41990e6fcd3fc63b1a06b729

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.12-develop.85@sha256:f2bf41e6c642973314b914f3c1f15a2369457f2162559b2f7195bf29ab88336c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.12-develop.85@sha256:9f204b52df174d7664dc1d526394de0e8631776d459ca120767282fa2b00794c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.12-develop.85@sha256:3bb9c73ba4f4ca1d396bb1f6e41b8de12e6574a6d77cd5bb8ebe615bc29d2b70` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.12-develop.85@sha256:3bb9c73ba4f4ca1d396bb1f6e41b8de12e6574a6d77cd5bb8ebe615bc29d2b70` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.12-develop.85@sha256:a9cdaaa3c5f3aa1b21d72e3195530d4cf287c65226172a345fdfba1fd93c70e0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.12-develop.85@sha256:7fd006e21a2bbd81b9bfe58d5940acac3b98d461b6e5ab6d3d345d78ccbbbc14` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.12-develop.85@sha256:a57683da549edf0da4dae47121abf2e2e05894ed7253fa249fd9f8c3cb26b20f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.12-develop.85@sha256:05648874e1dee4d8d53f1b3c892d2c228bf393b1f57559571cc252ec84f8770f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.12-develop.85@sha256:7982fae86e46c329c362375471f1d0a255182a264f93d32a38abd37d08ee7736` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.12-develop.85.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.11-develop.84

<!-- source-commit: aa8727cd31a18ff083a5c453fe29dc17216d343b version: 1.0.11-develop.84 -->
Published 2026-12-21. Archive SHA-256 `e0663e48b3c6a22b20ac20b4a85b9b68721dc7f4242299c8cf49cdab9149b7bf`.

- Change: Require verified TLS for registry seed and connector requests (#462)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@aa8727cd31a1](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/aa8727cd31a18ff083a5c453fe29dc17216d343b)
- Changes since 1.0.11-develop.82: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/878fdfc8999ad1c30c39ac34ebddb1cb9feb1fbf...aa8727cd31a18ff083a5c453fe29dc17216d343b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.11-develop.84@sha256:e388f71c5a9975e0def755ebbb9625aff127081622aac33896e7efcd2ce8b011` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.11-develop.84@sha256:ac42a482879c2b644e4e9377b50cf0e9d01b01ca4e563c57c26d9db506cba425` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-develop.84@sha256:a79521ec99ea1d45698e3eca6c950f05abebaef5e38f2e495e39fb361c3181a2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-develop.84@sha256:a79521ec99ea1d45698e3eca6c950f05abebaef5e38f2e495e39fb361c3181a2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.11-develop.84@sha256:627d231007a232c3cdd46183b3c42983f073c3fb47b4754eedcc29763219da13` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.84@sha256:b34b990b807ba3662ab975dadc1313ba2c65d0b0ccdfb8a1441996f699dc01b7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.84@sha256:655c030329633bb70442ce8b5522e02ac3f9f51e67536497e3bccd149b78759d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.11-develop.84@sha256:6db4488d8e3dc7806939f64d40bd610cee49d8cf25acacb1f0995eee26b3ea16` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.11-develop.84@sha256:be0e7d57e75bd633de73a0ab81050bc2833c6d173e3e8469a83548737451fa09` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.11-develop.84.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.11-develop.82

<!-- source-commit: 878fdfc8999ad1c30c39ac34ebddb1cb9feb1fbf version: 1.0.11-develop.82 -->
Published 2026-12-21. Archive SHA-256 `15425852806cabed9011db4d18a414a866b296f476082b0191ab4e82ec54ecd3`.

- Change: Crop location: show Latitude and Longitude once
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@878fdfc8999a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/878fdfc8999ad1c30c39ac34ebddb1cb9feb1fbf)
- Changes since 1.0.11-develop.81: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40...878fdfc8999ad1c30c39ac34ebddb1cb9feb1fbf

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.11-develop.82@sha256:6181b3f0dc458ebc026c417739cad79bcdb3ae7e2fe9ceaab2bfa85cf9d39db8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.11-develop.82@sha256:b187a1f6134aabb24ae5f8d2c6aac2f07bd0a86e71a5fceffde4b30a3ba8679d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-develop.82@sha256:b18b010482f7fef130f2885e006a7cd42f680b7406fd24ae447591b61af89169` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-develop.82@sha256:b18b010482f7fef130f2885e006a7cd42f680b7406fd24ae447591b61af89169` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.11-develop.82@sha256:f2714a759862e273c4d462db37f713ccc6ea223e568736d42e92bb1e735c7e4f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.82@sha256:001675f6e7f61993aeaf2b1d4f90efebf5f419df2ee4abcae78ec63af58c0919` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.82@sha256:8501c83603e257d0aa856f9c559053143d536a8ee74dd9b90b25bd0869789bb1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.11-develop.82@sha256:89a577a5c7a04ea9f038756bffc99c09d4d748009ede6e9a59f638fa42e99a5d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.11-develop.82@sha256:e02089d5bd5fa1e72c3bb90ab5107eb6e257b7787e5990fc85f32ecb961fd9ff` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.11-develop.82.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.11-develop.81

<!-- source-commit: ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40 version: 1.0.11-develop.81 -->
Published 2026-12-19. Archive SHA-256 `ddeb4b2d14b4f8274335d4469fbd55a83a66756238c9a448a1bd696be3601add`.

- Change: Test Sowing and Harvest date checks for every Clustered and Independent pairing (#459)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ddc7d3ccddf9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40)
- Changes since 1.0.10-develop.80: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f556a8cfc8e4420d8dcd3797e771d65ffa490699...ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.11-develop.81@sha256:f7c11ac7c46e3e8c1ce5ebeceac353592b7edc66ccfca2a2f62e559a45223d91` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.11-develop.81@sha256:b608e9d476a507091901bded672824954d04c8210f1dc5c5e710162de15e32fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-develop.81@sha256:f7d28bc7f85d70448d3178c4c8ff99a2ba75e04d02ac0877a4fcfac266e9cdba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-develop.81@sha256:f7d28bc7f85d70448d3178c4c8ff99a2ba75e04d02ac0877a4fcfac266e9cdba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.11-develop.81@sha256:ba0f64807cd6f1a1e1c70ce465a9eb12583e7d192817356aa79e8fb9f5f8f5a3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.11-develop.81@sha256:26c2a3d369fe8e0eb6c3b75d29602e76cc86578ef721405ab146f6f45fdaf20b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.11-develop.81@sha256:27b958afb13cb7c9a189e2765f698a3411d516fe3eb13d9961f60b356a699055` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.11-develop.81@sha256:0d6e5c5413721e8019d3b9798921a798bd8174ddf462936bf90ffc12f827cab9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.11-develop.81@sha256:6d9937128bf7bd01edb92a59754b9f2aadb7590671296864c2a7b221a9e8a1c7` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.11-develop.81.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.10-develop.80

<!-- source-commit: f556a8cfc8e4420d8dcd3797e771d65ffa490699 version: 1.0.10-develop.80 -->
Published 2026-12-19. Archive SHA-256 `6ff8946ac8fc0d864c858a836388972241980335fe203b5f1cf016470dadb2d4`.

- Change: Compare Sowing and Harvest dates by Land ID, clustered or independent, and list the cluster name (#458)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f556a8cfc8e4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f556a8cfc8e4420d8dcd3797e771d65ffa490699)
- Changes since 1.0.10-develop.79: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d82722920f8b6b200a2f1b9b492986b107d98847...f556a8cfc8e4420d8dcd3797e771d65ffa490699

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.10-develop.80@sha256:203a23a2871ad17e34fe700381d996696b2b6970826788b20f4f1931b6188f0d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.10-develop.80@sha256:e34365b93b75919b6b16a83cca12af0b5d1ec8153a04cbaefb415e58eff14b29` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.10-develop.80@sha256:eb89e739a44ba48d3ff08d7808d4ff3f6a1231d369ad185b4e97821bf9c7857e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.10-develop.80@sha256:eb89e739a44ba48d3ff08d7808d4ff3f6a1231d369ad185b4e97821bf9c7857e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.10-develop.80@sha256:e92a3bdf62b333c8ff05c61c9490210811bf3518ecd366b113fdf02946e06880` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.80@sha256:aa34564f4318bc9c4ac9bcb39ade058792a4a93fcc70157ec06ac0836ee6cf7c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.80@sha256:19fb018ed9ac961cae0e526fe3e289d6abcd5675ac5659e9bcf2a0e9186636e3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.10-develop.80@sha256:51a4ba9366fc07162ba19b8cbbe41f3f198dd0134963914146d50c50e7bc1be1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.10-develop.80@sha256:c1e1fcba2ce10a5f17100913a1cacc99a6e85fbe19a67cad775cfa4b68c76cc7` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.10-develop.80.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.10-develop.79

<!-- source-commit: d82722920f8b6b200a2f1b9b492986b107d98847 version: 1.0.10-develop.79 -->
Published 2026-12-19. Archive SHA-256 `fec9a38ed7dd4a30e1bbfc01682a0115d561880e62e037cf85c41eb18d7068bc`.

- Change: chore: bump release version to 1.0.10
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d82722920f8b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d82722920f8b6b200a2f1b9b492986b107d98847)
- Changes since 1.0.9-develop.78: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/abc89a2e4ed16bb3b9284ccdc2747afb7437e159...d82722920f8b6b200a2f1b9b492986b107d98847

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.10-develop.79@sha256:c8848a7ad79afd789fba40d99837085eb5c00842b158979389a6b846db067b60` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.10-develop.79@sha256:81aeafd653b54250ed775c40bb8ae182fb88e288c3c5a1f7001d9e741fb89e2f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.10-develop.79@sha256:d9317158dabc8ae8151f61ca8fe7900d3cc4705a499aaaa6266fc17c8219d311` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.10-develop.79@sha256:d9317158dabc8ae8151f61ca8fe7900d3cc4705a499aaaa6266fc17c8219d311` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.10-develop.79@sha256:3af0f5c3e69de9805ab57fe321209adf962472dab8f5bbbc9881af664b9af760` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.10-develop.79@sha256:685bd77cb515f0ee1f22200b8b0ace6af879dc0c658936dda14fdc0495452c6c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.10-develop.79@sha256:e95695d3de71aaf06cf6ffb36e0fdbb775f6aa695dc079773b1d2e98a2d2c212` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.10-develop.79@sha256:a187d292008c6a5f3bad1a93a01702272de686c5bdc00931e58f1f875f852a38` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.10-develop.79@sha256:7fda087de2ce2be4cef3d9f0cf9d73db199e2a6b79bafc5b584744019a54f2f2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.10-develop.79.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.9-develop.78

<!-- source-commit: abc89a2e4ed16bb3b9284ccdc2747afb7437e159 version: 1.0.9-develop.78 -->
Published 2026-12-19. Archive SHA-256 `020d99b5f9f55ba40c283bd5a31bf6e777ffb8beda6be00cf4c3ee4bc166675a`.

- Change: Show estimated crop damage in the Infestation table (#455)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@abc89a2e4ed1](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/abc89a2e4ed16bb3b9284ccdc2747afb7437e159)
- Changes since 1.0.9-develop.77: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/16d78afa36df9473c1c98beecbafe0f6335f63bd...abc89a2e4ed16bb3b9284ccdc2747afb7437e159

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.9-develop.78@sha256:95709263bd7a0727395fb67b5db4b1d11a971790dba81551340bf7b6357b3750` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.9-develop.78@sha256:9e4a5d3a12779b0d021849da207bdf3dda53feb517c74f776c1eb2f076d122ac` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.9-develop.78@sha256:a50887f575e8c4c13999c16c32faf7274db96082f814b5f7dcc608fc24439932` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.9-develop.78@sha256:a50887f575e8c4c13999c16c32faf7274db96082f814b5f7dcc608fc24439932` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.9-develop.78@sha256:11ad49e87ea42fee26c73aafaae7aac00d336fefbb344dcfc0104e577c940682` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.78@sha256:6a58128ff421a1c1572310cd64c6c459d8f4af238e52dff9bbe9f8fb0fb9424d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.78@sha256:a702e389165b9c923941b18b4006c984bb5fc16fd770dee952e7461057d4da86` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.9-develop.78@sha256:6284a9c0652559e65dcb84a88f1d287c26be00068b2ef726795dc15aa0336d40` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.9-develop.78@sha256:04543f85aa6143ef829ba8385012763cd77d8186cbf72b8f2eafc79a3f962e62` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.9-develop.78.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.9-develop.77

<!-- source-commit: 16d78afa36df9473c1c98beecbafe0f6335f63bd version: 1.0.9-develop.77 -->
Published 2026-12-19. Archive SHA-256 `385f1532a193a6b3be411a0b1b94f5ce2fd68b026770ae1d97da2a3d88e0015f`.

- Change: chore: bump release version to 1.0.9
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@16d78afa36df](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/16d78afa36df9473c1c98beecbafe0f6335f63bd)
- Changes since 1.0.8-develop.76: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c7ea5494da7849274b5ac2321bf49e0d79711ecb...16d78afa36df9473c1c98beecbafe0f6335f63bd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.9-develop.77@sha256:b52e13e2f92f7c3b50a1654e8d8b5300f320d9fdc685b782f80196967686d19e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.9-develop.77@sha256:d7646672993903e71deb49dd7af927dcb20b5d37a8730a83891903d278d24668` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.9-develop.77@sha256:111aa50112591e9b21953a959c1bd4ca975d5741cd5ef18d7f1625f993801b24` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.9-develop.77@sha256:111aa50112591e9b21953a959c1bd4ca975d5741cd5ef18d7f1625f993801b24` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.9-develop.77@sha256:d0908e80c5338be2130311c5610ca3529a22d90f4fa64f40d12c78b7b2c36409` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.9-develop.77@sha256:c296e128998cba93f795e273542d2ece0e19f00a7a8ffe82522ad73712c84504` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.9-develop.77@sha256:1c8c5da61037394e9b8c8f1561143d16373df374ca040741aa2140538421b3f8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.9-develop.77@sha256:6d0b2d9ee4bc854b9bae727fa5154366ce5955beef23c2f54aa9418465919de1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.9-develop.77@sha256:089f2c0b4ee69f0b779325f72aae8963683eed778c63738b70a01c4847c8620d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.9-develop.77.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-develop.76

<!-- source-commit: c7ea5494da7849274b5ac2321bf49e0d79711ecb version: 1.0.8-develop.76 -->
Published 2026-12-19. Archive SHA-256 `0a14e496d256926565130fbf4e5d41f743f99fdd02e89da812bdc76bac217f85`.

- Change: Match a crop by one form in every crop check (#451)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c7ea5494da78](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c7ea5494da7849274b5ac2321bf49e0d79711ecb)
- Changes since 1.0.8-develop.75: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3aef7c92b1e6cb95c3f03ba7271b8858517437a7...c7ea5494da7849274b5ac2321bf49e0d79711ecb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-develop.76@sha256:38d49a8d8cfaf203df120fa305f8d1060238188095300695d7545e9f5fbff96d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-develop.76@sha256:b92aac6331c08a3dda83348e78b77f6dd5ee09be55cfa2e4ac02071e1f124c8d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.76@sha256:ac31685321ff2155714cc63e32c798c086358b49b01e6ce962eb3f7aeca0f0f6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.76@sha256:ac31685321ff2155714cc63e32c798c086358b49b01e6ce962eb3f7aeca0f0f6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-develop.76@sha256:911065f55144cbcf1c27abe486ca100303b93c11774e7d2a17c62e058d44818e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.76@sha256:dd3e60063641c98f074bb08f125e501ce38a47ac5b0789eaf508cc14c9600439` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.76@sha256:3ea83c4409d8a270fefa2c36abbef5d0665cbb0d9f5acddd4240cd23964d1c99` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-develop.76@sha256:82168a2eea4e26963b6fd623570a85de3e3ce0553f4add5e721f1bf03c591b39` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-develop.76@sha256:f1d5c000df0f4fa1528e70ee73c1d533a88effb7510429b30df4ba9f8b4fe928` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.8-develop.76.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-develop.75

<!-- source-commit: 3aef7c92b1e6cb95c3f03ba7271b8858517437a7 version: 1.0.8-develop.75 -->
Published 2026-12-19. Archive SHA-256 `46dee6fe2d5e1d5df849d7234404ece6c192e93222ddd58a1382ee92b6f176a7`.

- Change: Label estimated crop damage as a percentage in the staff portal (#450)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3aef7c92b1e6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3aef7c92b1e6cb95c3f03ba7271b8858517437a7)
- Changes since 1.0.8-develop.74: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2cbd5844b1e79a75bbb884519887f8c6bdbd1249...3aef7c92b1e6cb95c3f03ba7271b8858517437a7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-develop.75@sha256:8d030b6cf961258b62318e7388734a591e1ee1c3e2f7ea5080f1808d1c26e5e6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-develop.75@sha256:f469b1c309cdfaaa14fb2fdd0c125c75a301c8087c454e38953acfe690ed73fe` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.75@sha256:694fd161d65184ea1b37dcb00d91d36ee86ba546762d8133e83c03f098cc4e7a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.75@sha256:694fd161d65184ea1b37dcb00d91d36ee86ba546762d8133e83c03f098cc4e7a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-develop.75@sha256:6d75dec4f3dd83221d0f577ab73346fbc8773b5c6841fc3f6b01e48c33004edd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.75@sha256:ed0583dd8e4a602028ee16c6645ee121948e69ee2a3523d5c710fe2e0363493f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.75@sha256:dbf95597125b56de13c6d9d5dc8b73e0cd4d4d1f8e7cd9e2b83bee8ec068e16e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-develop.75@sha256:445dc3fef8baa635597aebd39f5ed99a1ad92cecec43fde0fa9bfb9ec5c6657c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-develop.75@sha256:16b094eee4f30530e5d24b5bd5a0cd16577e4589e1916134de23e93a5e22749d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.8-develop.75.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-develop.74

<!-- source-commit: 2cbd5844b1e79a75bbb884519887f8c6bdbd1249 version: 1.0.8-develop.74 -->
Published 2026-12-19. Archive SHA-256 `afc335c2fadc5e646f64897628fe6484e233b681649e3452ebfcfeb1af1c902e`.

- Change: Require on the Crop ODK forms what the registry refuses blank (#447)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2cbd5844b1e7](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2cbd5844b1e79a75bbb884519887f8c6bdbd1249)
- Changes since 1.0.8-develop.73: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c57d0a73eac171ff193e312bc3f5f97881c1607e...2cbd5844b1e79a75bbb884519887f8c6bdbd1249

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-develop.74@sha256:dbd7d0e7f5a1ae9e1afbaf0f0b6e466775958d99da7793bdd2f45c4929e265a6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-develop.74@sha256:c5fe1a47de08e2b989e47ac937fd13c936dca271c30f1971c9b41c415b537e05` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.74@sha256:99f39e3e0b3d284bd3dba79e784c6a9fec19ea119722f02f03e6b48775e2e49a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.74@sha256:99f39e3e0b3d284bd3dba79e784c6a9fec19ea119722f02f03e6b48775e2e49a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-develop.74@sha256:d1d93476a3bbe253fade64cb7fa08c0718bccfcc1a45c28b03fdee6a8066a357` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.74@sha256:685a8747bb0bb9bb7d261cfaf56dd7eca18e60f8144bfa211faf85dd8ad703bb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.74@sha256:b381a57b0e4f819eed177b33300dd2db8688140ea8b6d37df79ff6fc7c47b3f0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-develop.74@sha256:d8b706f6db9b4634a95d871ca00bb6bf2f9eda647f9a23ab1d43cb449fbe9ee4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-develop.74@sha256:ed06ed69d96686805f37301beb5c7120b02128d95b4fd5e4c8990e0fb121f39c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.8-develop.74.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-develop.73

<!-- source-commit: c57d0a73eac171ff193e312bc3f5f97881c1607e version: 1.0.8-develop.73 -->
Published 2026-12-19. Archive SHA-256 `d0e8b74bc2e73663bfbcd1c2aa2a87a0e201914fd1bfd065bfb0632f4394181f`.

- Change: Refuse non-numeric estimated crop damage from ODK (#449)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c57d0a73eac1](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c57d0a73eac171ff193e312bc3f5f97881c1607e)
- Changes since 1.0.8-develop.72: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d606699e300f66d4238c6e4e518799e7374ed95d...c57d0a73eac171ff193e312bc3f5f97881c1607e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-develop.73@sha256:d7ca245c93b5626dcd18c5b990efa24b595061c68f5f2d4a316902f6a2f3f326` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-develop.73@sha256:0c954ba7c2051ad25a46605560145c7fe5bcc95cb71e4450beaf513ac510c6c0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.73@sha256:dbfbcbf81850eab375bcb4537b7c9fe58ecea363d559935a24d7f4b2fa5ad469` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.73@sha256:dbfbcbf81850eab375bcb4537b7c9fe58ecea363d559935a24d7f4b2fa5ad469` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-develop.73@sha256:48e356abe6a14ea36bc5af476a12f47b41eaff18c1caf7fb94f12f9c707ced50` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.73@sha256:3c5bda1c8cb4087176fe319b53af7409c61c73a9e14e5b9112fae601cc8e3ea5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.73@sha256:34aea91b2ac59d5da85192081c1fb97f5ed44986a5c1c1d7b7195e60b7d003ff` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-develop.73@sha256:238bd71c05405e61cc62f1810103e01b75484ec1b4614b75934776c7a19fe813` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-develop.73@sha256:cf9d3c668f84f0a9be2fec9386facdc10e62fa4656e0e094deb72686396b6cd0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.8-develop.73.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-develop.72

<!-- source-commit: d606699e300f66d4238c6e4e518799e7374ed95d version: 1.0.8-develop.72 -->
Published 2026-12-19. Archive SHA-256 `15c03eb1e4021e5adfdc987df8b93abf3c4f78b5b5cbba3afae5ee3fb60a89ae`.

- Change: Name single-word crop codes by label in validation messages (#448)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d606699e300f](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d606699e300f66d4238c6e4e518799e7374ed95d)
- Changes since 1.0.8-develop.71: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6d46f6b88fb4e63476f5aa3b7b70a2bb74856173...d606699e300f66d4238c6e4e518799e7374ed95d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-develop.72@sha256:f0134fc56583abef79ac45c0440c57134ca8508bfb71fc8de6288871b66eb262` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-develop.72@sha256:2f253d5955d4833cb2538d524bc68f52e64a569ece0aaa9e082ea65fb85cd2ca` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.72@sha256:90a5561272f04a6008d9875732d023d8c5d884aa1d0cc681cace52a2c90b02bf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.72@sha256:90a5561272f04a6008d9875732d023d8c5d884aa1d0cc681cace52a2c90b02bf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-develop.72@sha256:de768cc109845a5587225eb949ca9ab7aa9ed379c90aa3c93e78cd4e0795ba7c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.72@sha256:9cf6af18431d1cac3d9ed828a9328573cea15af6f118fc34a47c1b9ac21b7e66` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.72@sha256:ebb42bdc0cdd2d52b8fbca7c672c1eaac0d8ec647c4e6a29d6f628d37315302a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-develop.72@sha256:a393806ef29e19dad33702b307f1e2af9a4bb18be68af00a777ff557cbf8ab25` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-develop.72@sha256:9d66ea2ada0205d7afb08da61f735f00d4915f1c7303fcd2fd8987bae5c3b927` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.8-develop.72.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-develop.71

<!-- source-commit: 6d46f6b88fb4e63476f5aa3b7b70a2bb74856173 version: 1.0.8-develop.71 -->
Published 2026-12-19. Archive SHA-256 `a2db2f0e95834dfcb5e02039f5bc77484b09f2f2037a77c8d81f2ab876c71b5a`.

- Change: chore: bump release version to 1.0.8
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6d46f6b88fb4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6d46f6b88fb4e63476f5aa3b7b70a2bb74856173)
- Changes since 1.0.7-develop.70: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6ff85f27c0c3342bb429110e4cfa555968bf245f...6d46f6b88fb4e63476f5aa3b7b70a2bb74856173

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-develop.71@sha256:c6a2f84ac309cac0f66399821de692b5f79ccbcc6222f5c83111e6dd32b28be2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-develop.71@sha256:913cb9914b6d40b6ba63954bde8a107913f74f76687a5e64e42f52d600e6e8ba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.71@sha256:1065e8cbfcbd48a9db810e020c77aa5bd83c1d27a2cad9fd2a37c29418afe617` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-develop.71@sha256:1065e8cbfcbd48a9db810e020c77aa5bd83c1d27a2cad9fd2a37c29418afe617` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-develop.71@sha256:5bb4c2a1c68c30fe2c8144e3f27bfcd639b7a4a15a53c690288f38425ab12231` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-develop.71@sha256:5b1ea1a10c973915352db870430d72cd2c2faa70b5a2df4f62afd32966dbb443` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-develop.71@sha256:28d52bb6f6c0a4c449f06c0c2b9566e14f284db51829d32828e8f1634fd9f74a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-develop.71@sha256:a7bd9c6bdf042029ee7f64d2d7cba6b69c5e006d0706d6b44ad0897c6666a086` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-develop.71@sha256:c88a58f4870b0b0bd7a1677d8dc549061436f33b34a41f3d724596209375e30a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.8-develop.71.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.70

<!-- source-commit: 6ff85f27c0c3342bb429110e4cfa555968bf245f version: 1.0.7-develop.70 -->
Published 2026-12-19. Archive SHA-256 `0430ff8216fdd661f12d6284202ecb995d1598bb292fecce438ffbdd8149a3cf`.

- Change: Name crops by label in the Sowing date validation messages (#445)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6ff85f27c0c3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6ff85f27c0c3342bb429110e4cfa555968bf245f)
- Changes since 1.0.7-develop.69: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7aceb06cb52f84d2dd6d839b850d46fb766acfb2...6ff85f27c0c3342bb429110e4cfa555968bf245f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.70@sha256:2de98f016da0967536942e69237dba347f346d6ffe980f3ea3b22c810f9d39e7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.70@sha256:e8e990160465ab0c513c3789cb4a9913634e433a7539d8082a1a9640274b7e03` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.70@sha256:ce894b8d4cda5bfdfdd4b50d51801659b556d1c0ab187dd842c00779e6f515ec` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.70@sha256:ce894b8d4cda5bfdfdd4b50d51801659b556d1c0ab187dd842c00779e6f515ec` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.70@sha256:ff5a2ddd22ab1d8c7ab99e9dd05d3fe9d28107384a0364bf8868eb1b6ee64260` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.70@sha256:0a469f80ee9b0c890bb5fbba5360a30de9395525941c6ed4627e5cb70ff31315` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.70@sha256:76f5a9695584b04cc5e50735a19d2f23e1b8f1b9937ca081b9225dafd9ffc8ee` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.70@sha256:6c9ceafcc306f2f0fa583a6b1dc084620ee7096f5959dae670217efe87c2359d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.70@sha256:f9d508356a71aaec34ee90e6fa60d1ae28712a3def3c3d7e1d5175cbbd21a1b2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.70.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.69

<!-- source-commit: 7aceb06cb52f84d2dd6d839b850d46fb766acfb2 version: 1.0.7-develop.69 -->
Published 2026-12-19. Archive SHA-256 `a7c352ae11752cebb747eb6f6c1a6722f89779b8ceca2c2d6015db9d2119c3e8`.

- Change: Name crops by label in the Harvest validation messages (#444)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7aceb06cb52f](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7aceb06cb52f84d2dd6d839b850d46fb766acfb2)
- Changes since 1.0.7-develop.68: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c3edb9dd35b0fed1071c95a1023388259fa6a173...7aceb06cb52f84d2dd6d839b850d46fb766acfb2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.69@sha256:a2fb9c235fd7bde072dfabbd9760fe1fd18cd630ad0d944e31804e3a31d0d82c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.69@sha256:5b25f1e1b4f6b75789f0f4dd20ccc7868cd89aa868ff640cd96622ee7d6f1c60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.69@sha256:0229d39cdb424492a68e44ef1d9e2bd3df0bad673cee921ac2d94b3d978e38ba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.69@sha256:0229d39cdb424492a68e44ef1d9e2bd3df0bad673cee921ac2d94b3d978e38ba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.69@sha256:e149909656d1f7107a5fd3b01a1ff1c5c53b0692f172be15a7b0e199fe8d1772` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.69@sha256:48d8ece74e6cf4b74dfd26eb99f419db1cf3fdcd223c1e2f746e31e9894fa374` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.69@sha256:2ce3a4b117774b0e866ada3bd525ef82354cbee42499a840d19d524b875193bb` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.69@sha256:31d3d84f5b9658429b3d7e00525bc672dea5211339f4b37c895e17ae1b2c42c7` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.69@sha256:291e0d71caa93c31529925d58e8e7ea6c42ac9c0dd2c60be312afcd9b91a1d88` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.69.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.68

<!-- source-commit: c3edb9dd35b0fed1071c95a1023388259fa6a173 version: 1.0.7-develop.68 -->
Published 2026-12-18. Archive SHA-256 `39d7f5b95b2769fc621eb442f3928871177eb5e9687202b360bfe5c351fd1efb`.

- Change: Refuse a Sowing crop that Cultivation did not record for the land (#443)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c3edb9dd35b0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c3edb9dd35b0fed1071c95a1023388259fa6a173)
- Changes since 1.0.7-develop.67: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ae599c912d6350712d7c0521a03f086a9a4458aa...c3edb9dd35b0fed1071c95a1023388259fa6a173

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.68@sha256:3d0b395ac52df526042ee98b6273b3dc5fbe25a609535c3efac3c9efbce5fbe7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.68@sha256:adc3b9dabf05730abd0aa63ed4788589350ed33837278baf47cb0eb51dd6845e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.68@sha256:a6e2df0454a9db9e3716a01cad17fdadb09d5ed3397e5fa5474501d4de411c6d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.68@sha256:a6e2df0454a9db9e3716a01cad17fdadb09d5ed3397e5fa5474501d4de411c6d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.68@sha256:f52d8710b77b0673673246001f9195ae2d383e5864e1b40bf57178ac8335afa3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.68@sha256:7d8e015465c2ea5f17007245401e610723eee07cd5c3591c19acfaad8bd8bd4e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.68@sha256:24851d89aabaedb4d02418fd492506a54b028f61fcda8e76a616ecfd7ceee57a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.68@sha256:b3f244c4225fa0065edbc9f0ae450f714af47560037b77b0d02d2e9188d1eba4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.68@sha256:a69a8c56d5c1f9d8f4eae3118f407ef13f9bf6c9d29ad73d47d95bd8bf0750a8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.68.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.67

<!-- source-commit: ae599c912d6350712d7c0521a03f086a9a4458aa version: 1.0.7-develop.67 -->
Published 2026-12-18. Archive SHA-256 `4074d6ac30971ed97b32147431e0eb85aa6f7c490c4468e3a67a9cf2aaa79f8a`.

- Change: Choose the earlier Total land area the same way every time (#442)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ae599c912d63](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ae599c912d6350712d7c0521a03f086a9a4458aa)
- Changes since 1.0.7-develop.66: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b3906106ef22d7ab4400ded173cb8629c315dd59...ae599c912d6350712d7c0521a03f086a9a4458aa

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.67@sha256:23294d4eeae93560298e1f1ce11193e3f96d6e52527a547d72cf48f93dc852d5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.67@sha256:3283b3ba9ed889f9e7e9afbecb36f58b457b7440ddbd5134b250817e57ba334d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.67@sha256:d39ee7f3f5b669c402c0dddefe5c687ef9c66e27c93d9262b677719306d9c16b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.67@sha256:d39ee7f3f5b669c402c0dddefe5c687ef9c66e27c93d9262b677719306d9c16b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.67@sha256:5822f99febe28cd8159235763a0be9e66cf2f3afa035e8a5cacdf46fcd2f5fa3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.67@sha256:a4123d6f2eadacd19fdd39718f89c1a7a1288224845c8a0a9fe677470686f648` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.67@sha256:6fc20401a4f0fd8b820ccc521cd8d9a84fb067f37ab42fc036c5ace26a98da8b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.67@sha256:09c9d3f5058d76adb2979ebd53571b3b05f9e3f3a0316809236729c48d7b5b4c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.67@sha256:2321cbba22085157ad11fc4580b43c5bdc4e5fd54c7c23a7b34a5b59b8c30a3b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.67.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.66

<!-- source-commit: b3906106ef22d7ab4400ded173cb8629c315dd59 version: 1.0.7-develop.66 -->
Published 2026-12-18. Archive SHA-256 `b2b0982703d0d2f119119f3e6dfb2ba0c0b029d9c8b5d7bf0e820dc79ebf36c9`.

- Change: Refuse a Total land area that differs from the earlier crop stage (#441)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b3906106ef22](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b3906106ef22d7ab4400ded173cb8629c315dd59)
- Changes since 1.0.7-develop.65: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7e6a8a34c73feea6385321b7dc1f1ad5f92ac15e...b3906106ef22d7ab4400ded173cb8629c315dd59

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.66@sha256:f4753ec95becc0e6818dbc03eb887cd0cd91c8130d65956ccf38a25240aabd6e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.66@sha256:f5d7abf30c6e0bbd7acb3e9e5ca82ab17fd79669932e67c7f58a7c987503884c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.66@sha256:5ce5a6a56a0c7e95a449d860875a20880bf27f044e3675a76f725660f978c377` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.66@sha256:5ce5a6a56a0c7e95a449d860875a20880bf27f044e3675a76f725660f978c377` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.66@sha256:c34f3123917b065f049dbe0c66328f6f8eefecaf90745cefe0823e0d79268182` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.66@sha256:0d249dbd89318e353f09ae34576e0af9d606e5a15747596a1375e61b13668911` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.66@sha256:32a9ad006638aac207c713c531675de44ecec9cd4d034edd413a7116906bf519` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.66@sha256:4aaaf6f45db6fb6f7fb279ba040a29ad72bebcc55492fa8c5019fae8aefb3252` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.66@sha256:104ab9001017d75babc4664e7fdd5d8684d0302e06dff90f8e1b315bfb9f3bda` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.66.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.65

<!-- source-commit: 7e6a8a34c73feea6385321b7dc1f1ad5f92ac15e version: 1.0.7-develop.65 -->
Published 2026-12-18. Archive SHA-256 `d76209b728bee450f46faf8fcd5c208e5dfeb5949f78b2758f25560b5829533d`.

- Change: Sign ODK connector deliveries as the Crop partner (#440)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7e6a8a34c73f](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7e6a8a34c73feea6385321b7dc1f1ad5f92ac15e)
- Changes since 1.0.7-develop.64: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3ef01af2ffd0404ef05464643c56c61dee177aef...7e6a8a34c73feea6385321b7dc1f1ad5f92ac15e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.65@sha256:9677dbd553006d9edff7a302f7a1daf4409795b7363c04d6ec21fb55675d967a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.65@sha256:b2cbfb72d672f2e1f926a42b54d01c45d3d664c03d03e113e3da353139c08fe4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.65@sha256:d03fda6bcdba923406912f4caf62062d9cdcb171c0462dc0806a93d70884e081` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.65@sha256:d03fda6bcdba923406912f4caf62062d9cdcb171c0462dc0806a93d70884e081` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.65@sha256:af030951a7811fd6d8d5099e9a2608ca50ce71ca99e2db77a16786dc0e2ae02e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.65@sha256:cb58710db91923dd3516c4ed755815ac0a37b9d7a09fb7995993770b27d48185` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.65@sha256:ef47e1e0970228627b8e272daaa067ba333d3ed5ae5766dc8a3c3d5a498cafcb` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.65@sha256:9ae35ece1992c194b9a6467c3f2ac8c5cbe50db6c9e771f39562cced64a8c0cc` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.65@sha256:0877f0413f861d26fc6f5664313cfe5e5a821ffb07bc347291ff5ea718f0bcb4` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.65.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.64

<!-- source-commit: 3ef01af2ffd0404ef05464643c56c61dee177aef version: 1.0.7-develop.64 -->
Published 2026-12-18. Archive SHA-256 `214a04c03cb21ab96db5c4d985dc8788b839a36ff77c017414e9f07efef17a95`.

- Change: Document the staff UI overrides kept as technical debt (#439)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3ef01af2ffd0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3ef01af2ffd0404ef05464643c56c61dee177aef)
- Changes since 1.0.7-develop.63: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/abe7fe22ac53ea64013aeb081b60f63f86a8ec84...3ef01af2ffd0404ef05464643c56c61dee177aef

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.64@sha256:7d9e86b0cf2259a98a83361362084b80a4acc654de7f7749943f8750ef9c207b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.64@sha256:eee06568db0f46718896a4cbbb8dd2280ee21bedf20f67528bf9381b468ec845` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.64@sha256:ab34240f07b308c0490f444e672c54de48c7dac52aeb5ade83041fa22aeb62d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.64@sha256:ab34240f07b308c0490f444e672c54de48c7dac52aeb5ade83041fa22aeb62d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.64@sha256:e47dcc503c0942e41e6ddb480c7328570baa8049373dcd62c5d2ec17d4f75c37` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.64@sha256:3defff82c0d1f3c0cd8be53487e543ff9c937f08a471b74806cde031e1cabcc2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.64@sha256:353673370a1ecd30f887455b51b5eacbacd3a560c5ce06a61c2a27597654a9e2` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.64@sha256:585ec155e42a3b53c20ea11adad8f79ebc4a5a402d9100580956c080ffb745d2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.64@sha256:6184f71a183a6bacacffcd640db7fdc4d2088f569b9d8f83e3626c0ff7a8ea01` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.64.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.63

<!-- source-commit: abe7fe22ac53ea64013aeb081b60f63f86a8ec84 version: 1.0.7-develop.63 -->
Published 2026-12-18. Archive SHA-256 `76b05b45028963504c4df056ff08ed6287bbc9053c120ede3b4bf26935ffc391`.

- Change: Translate the Crop portal into Amharic, Afaan Oromoo and Tigrinya (#438)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@abe7fe22ac53](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/abe7fe22ac53ea64013aeb081b60f63f86a8ec84)
- Changes since 1.0.7-develop.62: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ef2398499929eb3b50baed1a63214b9e7341100a...abe7fe22ac53ea64013aeb081b60f63f86a8ec84

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.63@sha256:8a5092f17b2bb95be14fca67167b339fddba9496c180f5a3de38374dadbf9d0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.63@sha256:a716feaec9c1977ec03db935c0e11557456ae1a0547f84a4cf5aa3b644d0b2fd` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.63@sha256:4e0d42572515e6fe6826a9610519c8ce481970eae30f875b566c988ce585e565` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.63@sha256:4e0d42572515e6fe6826a9610519c8ce481970eae30f875b566c988ce585e565` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.63@sha256:0d06fb2a2dbf6bdfe0841c1e3239aa6bd784a8701713102c4fe7dbfdfd947622` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.63@sha256:eea3780c76ed84546d62ace58110a22256181d412cd87547c01ae2b8c4ecbd47` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.63@sha256:b0584ac7b4c2d18010cbead9e6f33adf1dac867aa33a270d325e9760ac8b2424` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.63@sha256:3d60e2fd8818b62bcc1b5b3d4a1bddbedebf105e14b413df96251f1ef524656d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.63@sha256:5ddfb15ec6261d1ac938f1d3422151ac9b5efddeafd194a43bed30052e81617e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.63.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.62

<!-- source-commit: ef2398499929eb3b50baed1a63214b9e7341100a version: 1.0.7-develop.62 -->
Published 2026-12-18. Archive SHA-256 `fb785864ce756c36d037e4defb899e37126c69a0f558984bb2ebd76ff8398aa3`.

- Change: Remove dev Keycloak defaults from Crop Helm chart (#437)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ef2398499929](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ef2398499929eb3b50baed1a63214b9e7341100a)
- Changes since 1.0.7-develop.61: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2176bf5b4da8b525d31d04c9669f9258119aa85d...ef2398499929eb3b50baed1a63214b9e7341100a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.62@sha256:28f2e0663c69ad9da2a05cb8d17f985a09e0ef1b717872e8778e6e48457b7a25` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.62@sha256:1999bbebb5502a4220daf7f616c7149ab4138b43bed9afbd2bb6573e342a5f1f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.62@sha256:20859f6339a4490f7e02fd7508d8232992757b2e8262db98a60c6e624ba385e6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.62@sha256:20859f6339a4490f7e02fd7508d8232992757b2e8262db98a60c6e624ba385e6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.62@sha256:5bbd6414022a4fb559f7684de3ae74a2192b146b191cc09b35924251ce90f50b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.62@sha256:ce279dd3fcad97aa4059aee8123e168a87fb289c52fb1f79a131e63200609783` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.62@sha256:ce7ccbea320ef3f9ad5a1561e82c4dcdcbd721d93745bbdaad410c3ce7aea423` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.62@sha256:fda083e76abdb9d4412eb2b6109181b640db04be61adbb587200ea95d1502e04` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.62@sha256:80b9d346b45f8c4e37ea20f93e2831158bbc37f919a40e6ee3b9d497ffed7dd7` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.62.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.61

<!-- source-commit: 2176bf5b4da8b525d31d04c9669f9258119aa85d version: 1.0.7-develop.61 -->
Published 2026-12-18. Archive SHA-256 `b1af267046a846e3a866c905a2f05011a3151f33b75d599df7dc2cdb21893e0c`.

- Change: Refuse crop intakes and reopenings for inactive farmers (#434)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2176bf5b4da8](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2176bf5b4da8b525d31d04c9669f9258119aa85d)
- Changes since 1.0.7-develop.60: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c4dffea416777f9dc37ef1ad1f7d4902a8d84e0a...2176bf5b4da8b525d31d04c9669f9258119aa85d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.61@sha256:5232f51e3b4c9e80a74eefd1dc3b3ae2ffe0a985e45d92409a8ceee7229928e2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.61@sha256:1f1a074657b6e10380ee2b757c7160a774f7f94c3f5cc94b3aaf032e03064fb4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.61@sha256:8c47da386f02eb1b598989a4d5c01cadeedf48462636d7696e5069e47f714c06` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.61@sha256:8c47da386f02eb1b598989a4d5c01cadeedf48462636d7696e5069e47f714c06` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.61@sha256:667370875845424a5d636a9fc05177c3d2b70ec7d63404badefe263867ba286e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.61@sha256:fab7445989166eb767178b20667a76536d5e5dd3f446b2085927d76f6198fb4c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.61@sha256:d16d5f7bc62ad851d782be5d85d3f13dd14630a08f4c2d2968a706e0983997e8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.61@sha256:913453e959a758d8aa142588e0fb263a8ecdc8288557b4810495cf4b291ea482` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.61@sha256:984227e2a3c960a5ba080971918ebf8263177d084a98a71c77035261f096e451` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.61.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.60

<!-- source-commit: c4dffea416777f9dc37ef1ad1f7d4902a8d84e0a version: 1.0.7-develop.60 -->
Published 2026-12-18. Archive SHA-256 `3101dc3a6465844c6cd684a683d09173bbd314aae132c068d3f2deb3d838a776`.

- Change: Sum clustered sowing area per land and season against cultivated area (#433)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c4dffea41677](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c4dffea416777f9dc37ef1ad1f7d4902a8d84e0a)
- Changes since 1.0.7-develop.59: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0669812423fea1fe195b045b2d49278e7cbfd980...c4dffea416777f9dc37ef1ad1f7d4902a8d84e0a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.60@sha256:5d14f54c01326d3c636a2e9beb3bfb89fa82891e40fa0dbd4bba80e65ef90289` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.60@sha256:165678853cb770b05632c6a4ee676e73f081a6b4b0e372bde6533f6197ba0e89` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.60@sha256:982701f569aa694655deed0640323d0a33b55d7690a25f2fd491711a86f6153a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.60@sha256:982701f569aa694655deed0640323d0a33b55d7690a25f2fd491711a86f6153a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.60@sha256:1c76340d7dc127c3f021b1755e115b224d4ef9720034a03383b76e73447a5793` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.60@sha256:466913a04977ee75e6d3bde21f8c0201ed57244e1b8a378ac0f882ce8b7e7e86` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.60@sha256:c11744c30c2ef2e99ec1331bddc0d749d7b6898ea518ae6f830e6511dbed3418` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.60@sha256:1e0d0b1aa4ec6f4683d2a354998d4d871a9ae19fbe72d0fa9b9b6062b7a6feec` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.60@sha256:8921ea2cf3dc0e87d659c048563ddbb86c7306e12d80b7a1502da8aa561df008` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.60.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.59

<!-- source-commit: 0669812423fea1fe195b045b2d49278e7cbfd980 version: 1.0.7-develop.59 -->
Published 2026-12-18. Archive SHA-256 `7671387bf0a91df67e1eabbcc54410ce6e4dc62b94f54831664ff63ac9c73559`.

- Change: Add planning, cultivation and harvest reporting views (#432)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0669812423fe](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0669812423fea1fe195b045b2d49278e7cbfd980)
- Changes since 1.0.7-develop.58: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/dcf4bd7feafb0f397316bf9486e073cacf9f690b...0669812423fea1fe195b045b2d49278e7cbfd980

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.59@sha256:443f73f7b745993b97ca35bf6ae44e6fed6f7ba73f54d1635881cc4dbd0448e2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.59@sha256:239676205d055910ae3dcbe915b28ad90a810bc870f4ed297f912227887fc957` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.59@sha256:61ba82d97b4e3f9cd34ef2115abbd22a712e99726f7e590fade0b15e9cafe9b4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.59@sha256:61ba82d97b4e3f9cd34ef2115abbd22a712e99726f7e590fade0b15e9cafe9b4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.59@sha256:9b3e4dfdef85018355cef366ead433ecfcdbbbf0b9fa0f82299a7af836a7c465` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.59@sha256:44b2de78f1cf60853bbf9327b1ffba798e0026db3087fad71744af04e190993e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.59@sha256:97449500fc18e7f9afa9db4416221869de8b96523a6bbfcd16939876b754c2b4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.59@sha256:272229b811d9e03a89dfebb2231233fa1328c3aa4aab4cac7f13af6e1e0e5dcc` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.59@sha256:dcbffc161507cddfa81f475342c309fbac352a4b7d33b8e92e29a0251caae51d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.59.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.58

<!-- source-commit: dcf4bd7feafb0f397316bf9486e073cacf9f690b version: 1.0.7-develop.58 -->
Published 2026-12-18. Archive SHA-256 `b859932d589f088ee6d59ec3bcca6179b526f092f7688b95b81b806545303252`.

- Change: Take land ownership from planning rows in the crop dashboard views (#431)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@dcf4bd7feafb](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/dcf4bd7feafb0f397316bf9486e073cacf9f690b)
- Changes since 1.0.7-develop.57: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/05aa9fe1b773b77cd918595a7787e656b2e2cf0b...dcf4bd7feafb0f397316bf9486e073cacf9f690b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.58@sha256:8be6a94d50356b9737b784c43d6c695ca64872dca3757a5669034ac4f3e6e33e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.58@sha256:87271434ef8331a71f49cb3a7ea986260c0a2765f18a71438fc777a5c61ccdae` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.58@sha256:322eb258c79c3cd497f583493054a9675950976eb4010f2ff4889222257321d3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.58@sha256:322eb258c79c3cd497f583493054a9675950976eb4010f2ff4889222257321d3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.58@sha256:a41e2f296f96ba6df11b2e017983def516d8eb5aa3a3be20d5055d82bf7c464a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.58@sha256:ba7bd128d890e05504347f4fcaf4b545317b554556294562c44ae6c385f3341b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.58@sha256:a06c68fca92642d38a8c163e01ba125b50a38c91c7470b348aae587bcbe48be6` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.58@sha256:c11bd7f98bbc2e378d922edd51ca07ff1f94e2ed237738a8ad0cb0c18dc3ff6f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.58@sha256:b1a547d7b351a169fbcf212b82c584ef4340bcebb938a457f343ae3ee247e143` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.58.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.57

<!-- source-commit: 05aa9fe1b773b77cd918595a7787e656b2e2cf0b version: 1.0.7-develop.57 -->
Published 2026-12-18. Archive SHA-256 `61fd092057b07470767b725504a3af7b3f61ada0c44132982016655710699b1f`.

- Change: Merge pull request #430 from asmitonweb/sync-staging-into-develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@05aa9fe1b773](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/05aa9fe1b773b77cd918595a7787e656b2e2cf0b)
- Changes since 1.0.7-develop.56: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/527baf90a4c037dee3a8fe697586503b499e4a22...05aa9fe1b773b77cd918595a7787e656b2e2cf0b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.57@sha256:4054a5c0c5107ec05e1b88bd3499989a676282699df264ef386fb7e70206842c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.57@sha256:d6712ab1f5b85b02a490e9583185758f443ef803ee0ce597cea6cf01442b119e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.57@sha256:6b0488ccfa9e65c56b4e0c17c12ef9efcd812e927f792f86084eed54a92247a7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.57@sha256:6b0488ccfa9e65c56b4e0c17c12ef9efcd812e927f792f86084eed54a92247a7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.57@sha256:3897fc8080a9bea14125e5f1f5b829ab78e8071ee22bb94a0af4b3d219032908` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.57@sha256:d93ce8f309550b305a4792c25a2e9b903c64f9b420d2784b146e2805db29ba0a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.57@sha256:3e2ac9a5d3758f25546b293e83b9743789325ff99b7b799ab80fd718f3fe626d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.57@sha256:36d2c24293765975688c51ad1a6bf820fa649ff7ac7b390be3fa9c6e5fce177f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.57@sha256:e8a21157fcdc0e24ce9350ab45f7a54049626bb937588b38b672bcc36ce49f8d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.57.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-develop.56

<!-- source-commit: 527baf90a4c037dee3a8fe697586503b499e4a22 version: 1.0.7-develop.56 -->
Published 2026-12-18. Archive SHA-256 `6b12e85cc75fccc38cced87f89742dab80e31291e4677aa97a7e66ccd3deff58`.

- Change: chore: bump release version to 1.0.7
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@527baf90a4c0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/527baf90a4c037dee3a8fe697586503b499e4a22)
- Changes since 1.0.6-develop.55: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/62a956ed3c233e7f4aab785989f39879be85f672...527baf90a4c037dee3a8fe697586503b499e4a22

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-develop.56@sha256:c46222c645a20f48fe879929573fbbdb3d66edf1f664f1aef56605d9f168aace` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-develop.56@sha256:a27aaad15b5d797a8565b29d9095200c822c2b64a60976ea8a46e583e9953e54` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.56@sha256:4949d3a5f1676a7bf74b802dba97b00f4235b201861c1406dd9b297bfe30c38d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-develop.56@sha256:4949d3a5f1676a7bf74b802dba97b00f4235b201861c1406dd9b297bfe30c38d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-develop.56@sha256:49311e385568522a9e637e2727b70d0bd4dc7d6815531bc357c005e95e90c937` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-develop.56@sha256:d1c39d81f8eb1c8af1eef20b34d687a5bbd470d13ec244893a7ffa76410d57dc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-develop.56@sha256:ac7a0df91373608f55ea42c8436ed464cc11de008e6a83a26fa6ea6c435cceba` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-develop.56@sha256:8c61b0ada05039686b8089f6f2e1cf47e0d791eb097c98c106e89c7f10fec44a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-develop.56@sha256:a8a0d99e84cfb7208eb25ce670fed006868349c2619f01c40f4454346056ca28` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.7-develop.56.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.6-develop.55

<!-- source-commit: 62a956ed3c233e7f4aab785989f39879be85f672 version: 1.0.6-develop.55 -->
Published 2026-12-18. Archive SHA-256 `7f045c2019781c67a150601c3106e150ab24bee65cc7ddf91b852d306408f3f6`.

- Change: Follow the Farmer Registry status from the Farmer profile notice (#427)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@62a956ed3c23](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/62a956ed3c233e7f4aab785989f39879be85f672)
- Changes since 1.0.6-develop.54: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4282433f7cf47d635f61e064ca752873dc4f87dc...62a956ed3c233e7f4aab785989f39879be85f672

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.6-develop.55@sha256:51c62f7e52fdefc79118045fafbab53b5494ec924f8662918896f91d3aa892e1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.6-develop.55@sha256:b245b44aba885c84b90a82db4dd984748e8d6f63e845caf0d077680862bedce3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.55@sha256:b800c3a8131e3b8fec131757349b72b45d6f4569667c93860530a35d00dd7ca4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.55@sha256:b800c3a8131e3b8fec131757349b72b45d6f4569667c93860530a35d00dd7ca4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.6-develop.55@sha256:056015159568ffd9c18799693d83ccf12efb280120f7a7bfca2640830f24a481` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.55@sha256:490946c03ff48604b22df10b5ddbfd37b6f7d8d0ecdcf2dd952f0e3dce694542` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.55@sha256:204cb48b9367dd91b88802fe926e3c5dc809fdb93da4741b76380618c5681ee4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.6-develop.55@sha256:e83d9eda24e9bdbd3a96b7e3b0000658de1e279a687a544521d4cc1524ee47cb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.6-develop.55@sha256:3eaaca8376ccc441d061d1d160349c1b7540b5bf5ea0745d770d293ba82a2c4a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.6-develop.55.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.6-develop.54

<!-- source-commit: 4282433f7cf47d635f61e064ca752873dc4f87dc version: 1.0.6-develop.54 -->
Published 2026-12-18. Archive SHA-256 `2e6359dc6ed4ad0484757db8d0733ca8c08009b8826dc35807e33bc95edee988`.

- Change: Fill empty Cultivation details from the matching Planning row on save, whatever the answer to Is planning record created (#426)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4282433f7cf4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4282433f7cf47d635f61e064ca752873dc4f87dc)
- Changes since 1.0.6-develop.53: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/13bad639273b4ab4b46b38e319d85e96a10cbf7d...4282433f7cf47d635f61e064ca752873dc4f87dc

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.6-develop.54@sha256:2dc38e3a811708a18169418dd8534005d884ab0688ff7140c14d171cb8ffba6d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.6-develop.54@sha256:e0ca0c03fed70be8ff4029d353d77b33fed2b4d8827329af5fa4eb3b83b7fa67` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.54@sha256:8235252f6c650412f327dc4314e39e0d8d4b578dc36effb4d264c83838c7315c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.54@sha256:8235252f6c650412f327dc4314e39e0d8d4b578dc36effb4d264c83838c7315c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.6-develop.54@sha256:0d8b8d96a931a6f1fe907464127997998f58172809b58d7084394338e305a3f7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.54@sha256:ab231d331b538940f7ce7414ffb2e38109979a3c7215234cab210487d2fcbd1d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.54@sha256:090704bc61a102d512d206a4b08533b8c052b86ecc2c075d9a9b57051c8b9d52` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.6-develop.54@sha256:d4ee9b3c379f3467d943d682ef22692f50f76c7fb130bd49a74760167af55396` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.6-develop.54@sha256:0f62a5e33c770bcb675b8a0e48fb0b43f2ae866fb37a1326239529e5f1548554` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.6-develop.54.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.6-develop.53

<!-- source-commit: 13bad639273b4ab4b46b38e319d85e96a10cbf7d version: 1.0.6-develop.53 -->
Published 2026-12-18. Archive SHA-256 `2a3d6d40b3ea1a8cbfeca3254f60159d27047f3f5d57ab5f7d304d87f3a0cbe9`.

- Change: iFarm datashare: updates and deletes, cluster sections, current codes (#348)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@13bad639273b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/13bad639273b4ab4b46b38e319d85e96a10cbf7d)
- Changes since 1.0.6-develop.52: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d15c4d67e817319ed941e2a14b605007e51f714f...13bad639273b4ab4b46b38e319d85e96a10cbf7d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.6-develop.53@sha256:15b9509e46ab748c17186cf53972181055004711829241926d874975ac893f51` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.6-develop.53@sha256:9dfca95d04af72e6105acab51adb7fb9fe36bb6de0fa304e172692a844b2513d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.53@sha256:bd22189afadaf4ab08ad32100585d83fb53c40194208303d217e4898c717057b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.53@sha256:bd22189afadaf4ab08ad32100585d83fb53c40194208303d217e4898c717057b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.6-develop.53@sha256:fa3e2e0bd498e8cfb7ca30b287b40d34a241a3d83e65054b40ea4e98d5201f99` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.53@sha256:d16f3e17bc0852bb5b321acfae4eda98857449342dca79c99cccbec098ca5b47` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.53@sha256:6ea42e11eb78a80aff1b2168528ab6f56adef820bf9e75b529ba08244f07e613` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.6-develop.53@sha256:05cae77b43c9b9e779754abeea5b794dd5fd064919781498fa879e61fd88cde6` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.6-develop.53@sha256:aa294710de3e290778b09490b43e88748c79f9cdb276a06f433bf18e769ae599` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.6-develop.53.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.6-develop.52

<!-- source-commit: d15c4d67e817319ed941e2a14b605007e51f714f version: 1.0.6-develop.52 -->
Published 2026-12-18. Archive SHA-256 `d0ed784842e1bb5610fd994f6cfa097f7b0db9891a73706de6e6235d5be6b68e`.

- Change: chore: bump release version to 1.0.6
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d15c4d67e817](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d15c4d67e817319ed941e2a14b605007e51f714f)
- Changes since 1.0.5-develop.51: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/84ffb08eddae67955f886e9a839b04b97b816e1e...d15c4d67e817319ed941e2a14b605007e51f714f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.6-develop.52@sha256:2601a4a90f8d3cc9a3008f15774c470a2d7e1464c43c5041c720a55640ca9f7e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.6-develop.52@sha256:c04dc92d27740bb13d0001871a055b16edc8c861489473bc125f29d669e83ede` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.52@sha256:0f7c5bc76610b6ac52af7af853b883fafa11a4f915ec3c2589b332b3d0b58f81` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-develop.52@sha256:0f7c5bc76610b6ac52af7af853b883fafa11a4f915ec3c2589b332b3d0b58f81` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.6-develop.52@sha256:bad97639e6c90ce00b472343badf90c7f7146bebcb07271a550192ddf20519bb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.6-develop.52@sha256:57c2f9a2f3e078be1de612785190a23f46c663cef957f641527fe8b246b7e543` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.6-develop.52@sha256:ec4c03c74e59a1dcd8ccdc98afca55c49491651285b29704a3b6d01230f4af69` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.6-develop.52@sha256:22ca94c6d80f41c713c7e016eab01dbdca836f8721d3374736505ce140d9f435` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.6-develop.52@sha256:04334b1ec12a1dd68edf1a87832ceaf50c94cd2c7b122678ff8d7ea41cf3f5a8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.6-develop.52.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.5-develop.51

<!-- source-commit: 84ffb08eddae67955f886e9a839b04b97b816e1e version: 1.0.5-develop.51 -->
Published 2026-12-17. Archive SHA-256 `e18c67cff22876c241e31348052f76816fc31b3aa8e13eacd31bdc3076e49d3e`.

- Change: Bound Area sown by the Planning land area when Cultivation has no row (#424)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@84ffb08eddae](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/84ffb08eddae67955f886e9a839b04b97b816e1e)
- Changes since 1.0.5-develop.50: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/439cf621d0148b3348afb519dfab04427dd5af99...84ffb08eddae67955f886e9a839b04b97b816e1e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.5-develop.51@sha256:2f8b4786c431f0222b647788036b7af0b42557cd07036d83671dd86fa054c97c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.5-develop.51@sha256:aa14da4551ba52310542855149bc7ce2dd02b734202eece1d3ab79252ad71c81` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.51@sha256:cb67ba73da6d2f80c8c41e0de3905b47588f0061f619b32ee400aebb7f0dfdda` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.51@sha256:cb67ba73da6d2f80c8c41e0de3905b47588f0061f619b32ee400aebb7f0dfdda` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.5-develop.51@sha256:42613eaf919aa7abe06ae5689a93ad147fc06c09486ae69a50134cbe68d68249` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.51@sha256:128328e9bf4f2e03f587aca16c66b5e93f5f9eb8d3a7601ef07548695d36e7d0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.51@sha256:eec85883c4f82f9afe04fda7a041497503f48528759bde45ff5aa5cf567aca4e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.5-develop.51@sha256:c25fc178b93991d5cefc655a48b8cbcc42732e404795f0c8738e42639862d70e` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.5-develop.51@sha256:defeca1899ec82451bd72fb873ef8c3c5f1787e639cf2097fc0e61a926cf5284` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.5-develop.51.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.5-develop.50

<!-- source-commit: 439cf621d0148b3348afb519dfab04427dd5af99 version: 1.0.5-develop.50 -->
Published 2026-12-17. Archive SHA-256 `341cdf28cd61eb02cbe2f5b3d24a239275b037e8813cf9d2e3eb208cc67ad38e`.

- Change: Show the Crop section names in change requests as words (#423)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@439cf621d014](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/439cf621d0148b3348afb519dfab04427dd5af99)
- Changes since 1.0.5-develop.49: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d7e5dfd45f59fdc5d42f14333c4c7669f17f549a...439cf621d0148b3348afb519dfab04427dd5af99

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.5-develop.50@sha256:a6b722bea37699488ef304b05d96581a6aa3e6a054ca528e9650f2a9734a6dde` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.5-develop.50@sha256:9e7cbdf256fb1298ee508f9006ceb61f31914ec984b526a643b83dcd0bc2de00` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.50@sha256:74438c0c1e1ad1548d73a4540bf74941ace5645a4f6cd877eaa4ff9717ed8079` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.50@sha256:74438c0c1e1ad1548d73a4540bf74941ace5645a4f6cd877eaa4ff9717ed8079` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.5-develop.50@sha256:6a30c3618a4483e7bf3e413a0092073fe76ef2a06715d7ff8a72df043779cb99` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.50@sha256:5fa63f032881b4ed4f6d78bc431f4364c8af0183cf3787ca75bb2c70b08b1e4b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.50@sha256:597cc978d0aa82b995764aa8464043cbccd48d31b23038d6665d36efd67c0e2e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.5-develop.50@sha256:6a26a6e36c7c6c68f45314901c96c0adc7818cddd84719db1b953d35e35a5c8c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.5-develop.50@sha256:2c1ba3cde4abfa96ec23a1b1ddffa023ae796fa461b6d86a63a30633e9a74004` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.5-develop.50.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.5-develop.49

<!-- source-commit: d7e5dfd45f59fdc5d42f14333c4c7669f17f549a version: 1.0.5-develop.49 -->
Published 2026-12-17. Archive SHA-256 `4619c476a7a19600a17ac1826c71fa7a3b05d45e7d7d21849d9e40402784e73f`.

- Change: Fill a blank Farmer name when the intake is submitted, so the list and task cards show it (#422)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d7e5dfd45f59](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d7e5dfd45f59fdc5d42f14333c4c7669f17f549a)
- Changes since 1.0.5-develop.48: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/54b59ac12efea1fde8f77acadc0d1310a623ba74...d7e5dfd45f59fdc5d42f14333c4c7669f17f549a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.5-develop.49@sha256:066cd760dfa6706df4e4dc0b822492372134c64b79492b7de0df0b1536be12eb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.5-develop.49@sha256:7db8dc86a483a3778eb27a88f2a53a7ae4d530943b2d5f8febb70f2498f1921c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.49@sha256:8a58ffcce2632fcd48d9122943417ae30ef6bc200bab3719d7f193836c2da672` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.49@sha256:8a58ffcce2632fcd48d9122943417ae30ef6bc200bab3719d7f193836c2da672` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.5-develop.49@sha256:2ae5e241f8e3276496cd3b0559ce6bd1b18fbc0e554987b19c8f38757c99f436` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.49@sha256:58b5822f97042b747104305fbb8c46ed5e7b898e9e06c3cc755a278a0356f6f9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.49@sha256:38c5329986718cd34d432c0db814ae01049ce73cb68cd85f2db308fb8951ae5f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.5-develop.49@sha256:49b983a914824fc2f0398b37e1993399f9dd8ba439f7ee217b64cdf90701f32a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.5-develop.49@sha256:086480a541cb8f5c9a8eb9260b3e09c2988c755d7e7ffdd9b2543cacebe614d2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.5-develop.49.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.5-develop.48

<!-- source-commit: 54b59ac12efea1fde8f77acadc0d1310a623ba74 version: 1.0.5-develop.48 -->
Published 2026-12-17. Archive SHA-256 `2a049f4d3aba531ccc50cbb2a54295053066800db3c187bceba13060fc4ea701`.

- Change: Refuse a Land ID over 50 characters on the server; seed check by label too (#421)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@54b59ac12efe](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/54b59ac12efea1fde8f77acadc0d1310a623ba74)
- Changes since 1.0.5-develop.47: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/fd2f234617e420eae2be285549bf6659058df698...54b59ac12efea1fde8f77acadc0d1310a623ba74

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.5-develop.48@sha256:192e42001bbbf7ef2aaa790cfa17778da8fe314f0749f5fa2781f9b2c974b175` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.5-develop.48@sha256:5fa9ea6826c38a86d58d7508057f172977f89af427de806b3163597fb63c400f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.48@sha256:233568ae50c502f5e1b52abd13c2905402ebe4ee435acdf5c7fa10b5bceea205` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.48@sha256:233568ae50c502f5e1b52abd13c2905402ebe4ee435acdf5c7fa10b5bceea205` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.5-develop.48@sha256:29f5f56fffa6fd530fa636f626d69df0d4ce34f9d32f7fcfd9919f869c3c86ac` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.48@sha256:51a4430801e5ce7ebad830f65ab1dd54be1418d5c8ec48d93e7c35ec9c410e6e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.48@sha256:9eb1b50604b0b6251c933fd5011fe41cd05bf3671f8ec28b99492f9094b19b03` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.5-develop.48@sha256:a38976168f4c6db82959cd461d6364ee90179b77e41f9a9a663c3cef5a51c313` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.5-develop.48@sha256:2dc64b876b9284f212fb93d125ac063f748cafff31031118389e3faabbbb13eb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.5-develop.48.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.5-develop.47

<!-- source-commit: fd2f234617e420eae2be285549bf6659058df698 version: 1.0.5-develop.47 -->
Published 2026-12-17. Archive SHA-256 `ead25ec2e85b52288ce81600ebffccf9eb9607effc0fecd3b42af3988fff0b70`.

- Change: chore: bump release version to 1.0.5
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@fd2f234617e4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/fd2f234617e420eae2be285549bf6659058df698)
- Changes since 1.0.4-develop.46: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/816803af738c659aaac18ffb520ec1b3c3dc44bf...fd2f234617e420eae2be285549bf6659058df698

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.5-develop.47@sha256:7c843e5cec5aa9717c17dbb323fbbcc47908fc3771f637a336b7cdd8cd14cbda` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.5-develop.47@sha256:b4f218777d99afcd3e8d1ff7c24dbd83cfcf85a77642ab01849fbb1ded0c6300` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.47@sha256:4e5f36b8045e1e8003113bbab9c76a3b150e65dd0000bd7e8c148e9b2ba58d9d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-develop.47@sha256:4e5f36b8045e1e8003113bbab9c76a3b150e65dd0000bd7e8c148e9b2ba58d9d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.5-develop.47@sha256:c201dc5f6c37672fcb5a1bd8418ff8daa57990e8480d87c3c9ca5edd1c943abd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.5-develop.47@sha256:7ba19610db75445dc88c2d186127d516d0662e79be549509fd5737f713ede963` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.5-develop.47@sha256:e301b26eba8cd45b8765c8725826fda74ba6e24818f80e8b1d963f35dd0b143c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.5-develop.47@sha256:ee08344c41427b32894f27b1864cb6607527aa8f84fae8ba48189c47d8f9bbd5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.5-develop.47@sha256:5a6696eb3022de79a70b6bf1f7a179cede844016a818b885e297c55039545f96` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.5-develop.47.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.4-develop.46

<!-- source-commit: 816803af738c659aaac18ffb520ec1b3c3dc44bf version: 1.0.4-develop.46 -->
Published 2026-12-17. Archive SHA-256 `68aaab4dba40df4f661a4b25b79f5446cf4a9e43e24782ba9f83e44b398dbf31`.

- Change: Bulk upload: name the unexpected columns when a file is made for another form (#419)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@816803af738c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/816803af738c659aaac18ffb520ec1b3c3dc44bf)
- Changes since 1.0.4-develop.45: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/608da8343bd29d6017a895d18d6f07ac85bb09f0...816803af738c659aaac18ffb520ec1b3c3dc44bf

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.4-develop.46@sha256:0f400a36ef10bbdf584cffd6116985cadcaa732a3706b8098be391fab029a7b0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.4-develop.46@sha256:e236ea9aefc5e81576590a7dd33a43789b01c57bf9e96f866be7b2f2da3eca7d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.46@sha256:af1b7e184400584f712224959b8884c1b729b7f44b0b1560b84a6f38b3bd7306` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.46@sha256:af1b7e184400584f712224959b8884c1b729b7f44b0b1560b84a6f38b3bd7306` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.4-develop.46@sha256:07b03cb4404ca1c6daf5cf3f2dbeda5236c11c2e3b00f323ef9b397fc9e504b4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.46@sha256:661952f4c099db0dc055a4040b0ee50afba0e4683af510a1b4a6a1c79551c49d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.46@sha256:98863109aa9e98d845192449f9dbc21c10f7281a92236dfbd2facdc493481e30` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.4-develop.46@sha256:2568c0205a42583febdc23847bea12999bc94d7721bf14faba09db0e9264b520` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.4-develop.46@sha256:6d98c81ee9ab64dab30928bfa78d682f5802601d45c7d54e00f7c8381bb361dd` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.4-develop.46.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.4-develop.45

<!-- source-commit: 608da8343bd29d6017a895d18d6f07ac85bb09f0 version: 1.0.4-develop.45 -->
Published 2026-12-17. Archive SHA-256 `c304fecde3297f145da65e0f0abae192d7cd5b5283ac2febf11ae7e3df83b1c8`.

- Change: Bulk upload: say a file is not a CSV or Excel file of the form's template (#417)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@608da8343bd2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/608da8343bd29d6017a895d18d6f07ac85bb09f0)
- Changes since 1.0.4-develop.44: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c3e266062135d4b3d3bbfc25214a326ce1aa1db2...608da8343bd29d6017a895d18d6f07ac85bb09f0

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.4-develop.45@sha256:dffe6bc1095c71535225896a1f6ca2e7c4087fe28d1d12e72b54768fb181facb` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.4-develop.45@sha256:6ded0737d5649b9ec7d717cb4db5c2b6bf4e34af7738545f7be4646a94e6cb64` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.45@sha256:2adc75d977e20e09915cda79c831082610de8c8db9f995f0a5a6f65288bae53a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.45@sha256:2adc75d977e20e09915cda79c831082610de8c8db9f995f0a5a6f65288bae53a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.4-develop.45@sha256:0b4ea40f0f9960f0644eebd4de5716cd813556e0ee7cd8794c21b46f4955f7d2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.45@sha256:0ceda6c206c9a95da5dc5cb3e4a3061f5a8695b3e4b96efa611120b8978dab5b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.45@sha256:69fe7442034d30c0c7942a5e75124a95ad5dcce5eb25f7cf2ec77c537f5c8c1a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.4-develop.45@sha256:d9b0fa3e37d8d009b6ba7b907d9949f4b42e28b7727984452ca7f4da8bd9ded2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.4-develop.45@sha256:8e1561b41e9037263259935c91ac0b35fb5463d59f6d0f95ad9556d2b0f1a973` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.4-develop.45.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.4-develop.44

<!-- source-commit: c3e266062135d4b3d3bbfc25214a326ce1aa1db2 version: 1.0.4-develop.44 -->
Published 2026-12-17. Archive SHA-256 `19ac185b42c77313c5efa09f6c5e1e04442cfe8bbfbf92f4f0d104a18f092ef3`.

- Change: Refuse a section when its Production season cannot be found or read (#414)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c3e266062135](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c3e266062135d4b3d3bbfc25214a326ce1aa1db2)
- Changes since 1.0.4-develop.43: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5147ebed995f72af976aef7ccaee5414d76a138d...c3e266062135d4b3d3bbfc25214a326ce1aa1db2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.4-develop.44@sha256:e57758b3a4c1d8cdb5377c6d02723552a66390631112a2ff2152a54ef53b330c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.4-develop.44@sha256:3a012f8a445daa579cacc7fea8839c3c55f86e3d2080943f86441c9576036c1f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.44@sha256:691d3b1a35a6fcf4dd161973c3a56730fb9a46c8ded3fab4f276ab7f16ee6a2c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.44@sha256:691d3b1a35a6fcf4dd161973c3a56730fb9a46c8ded3fab4f276ab7f16ee6a2c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.4-develop.44@sha256:1ef1631b19e3e6ee0c058c479f4593018dd06aaab33f12982bf999e84b70820a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.44@sha256:88b8755d3bcc2c8ffc5cee4d4c065dd51fa2019b76162effbce8ad7ec6fdfde1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.44@sha256:2444b93128ece2e0486dc53a5c6234398a6fdab56d5116318f864dbe5771f9ca` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.4-develop.44@sha256:478b5eb4dfcdf7af1bfd05955413fa9fff518b6182a4dd2a2615ef91b74417eb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.4-develop.44@sha256:c1afe88e57382a8a7daef8a869df57c9daad99c52c217619b84f9a7242b331fc` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.4-develop.44.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.4-develop.43

<!-- source-commit: 5147ebed995f72af976aef7ccaee5414d76a138d version: 1.0.4-develop.43 -->
Published 2026-12-17. Archive SHA-256 `f217393bf2e8274526421867f74d4c0ccc2977929f97a391f969ff6791a31562`.

- Change: Run the Python growth check only on pull requests into develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5147ebed995f](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5147ebed995f72af976aef7ccaee5414d76a138d)
- Changes since 1.0.4-develop.42: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/32c761b01e148e2fa858a628f51035d4e8c021fb...5147ebed995f72af976aef7ccaee5414d76a138d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.4-develop.43@sha256:7ba781adcb7fe2d1306887e4f01df02c568c627fae4040da154b8d832c86037f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.4-develop.43@sha256:bba362f0f049f9d78c55d43ebde4e365ef72389793630261f16c71a78ced9bb5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.43@sha256:09b11bd606eb3c4f7c5c046ea1c87ed2c97c3de88311abecacfad5baa7d9cd65` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.43@sha256:09b11bd606eb3c4f7c5c046ea1c87ed2c97c3de88311abecacfad5baa7d9cd65` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.4-develop.43@sha256:bfd8d9e9e5b075e12b294bb62924ac602f92d8f9b930d54ada7a7e3ac9bc09f4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.43@sha256:ba55ffb9b93a1ee57c73fa692932fcbbfa93aed9106724a57884b2125c10dc40` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.43@sha256:5607c0686474ae319dc4c62dd9e77145bcb73ba546f15fe5330b9121ab76883b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.4-develop.43@sha256:4321cfcc854e152452abd049b38fa8d720df33287064332a790fde369ff614fc` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.4-develop.43@sha256:3874f89713d62cab4ff579111059319df95bfee080bc416b68d5356c4fa37ac0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.4-develop.43.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.4-develop.42

<!-- source-commit: 32c761b01e148e2fa858a628f51035d4e8c021fb version: 1.0.4-develop.42 -->
Published 2026-12-17. Archive SHA-256 `12402296cb6d0f61d210fdee8e24dadf22f01bb0376cd84d2f715b00abab7e96`.

- Change: chore: bump release version to 1.0.4
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@32c761b01e14](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/32c761b01e148e2fa858a628f51035d4e8c021fb)
- Changes since 1.0.3-develop.41: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c199b4866f5bd03dbb1ab21abe999614469e6110...32c761b01e148e2fa858a628f51035d4e8c021fb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.4-develop.42@sha256:7e6bc19bfd81f5c70cd4719a77587e09af639a1d7354948086a259f5020e798b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.4-develop.42@sha256:1ba4a7997a8b41e33586805c73e1bdffa5e1e4954182d11277e6d79b240d6c59` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.42@sha256:af9568fcc45da771770fdadb08a902993a52d1aef0cee9367d06104d715d865f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-develop.42@sha256:af9568fcc45da771770fdadb08a902993a52d1aef0cee9367d06104d715d865f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.4-develop.42@sha256:aba2fc0110bed603af9609ff7407fea1d9ef10437878fba9e38f9c1422c1f77a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.4-develop.42@sha256:f2af33d03d19533420084abf16473ae47c8836dec3f090f7d1d5803becf8fea9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.4-develop.42@sha256:26966ebff1b602851f27cc67db68dba707d7d4ad404028aee06f6d3875793c17` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.4-develop.42@sha256:5c7417654d9c6875780900ae8c4d590b54a4d8fa99db708def30df88189bddd8` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.4-develop.42@sha256:1d6947a8d3c9111cea21d22fa23484c159a1710b94fb0721ff648ae997232886` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.4-develop.42.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.41

<!-- source-commit: c199b4866f5bd03dbb1ab21abe999614469e6110 version: 1.0.3-develop.41 -->
Published 2026-12-16. Archive SHA-256 `959e1860b862afb29ff96cb278dd61762dce3525a097d87a50af17de56ec4b8f`.

- Change: Guard extension Python growth in pull requests (#409)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c199b4866f5b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c199b4866f5bd03dbb1ab21abe999614469e6110)
- Changes since 1.0.3-develop.40: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6ea07c43ca231f1e10d6696f62c4b4b2714cf045...c199b4866f5bd03dbb1ab21abe999614469e6110

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.41@sha256:5f0216101242876da0d74ae488ad107895cd29440e6f0ee5a279805aa5acff0a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.41@sha256:4cb244a7f00efb17f9e9effee1f834140785c21e513710f0ddfb053dba755a5d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.41@sha256:4f5abf9621d95184913522e3833a8394794d55124d2f4d871d6ca2192ae6768e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.41@sha256:4f5abf9621d95184913522e3833a8394794d55124d2f4d871d6ca2192ae6768e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.41@sha256:ec277ccf05e7b94fc27ab8abd75ac34dbc0d293bc2b7e2166d1250274c81f1ca` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.41@sha256:e13be54d8d6129adf6d15b248a1c89decba884c1e4fa7dd898368136c5dab8dc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.41@sha256:d7bf0830465d5676d47cf33c4d9500cd2ff5602091e3e3f4b55e976ea0d98344` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.41@sha256:c930aa7ada969615e6964de31e82e9358f6ba6a48a7e7de64a7770c360a567a4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.41@sha256:f2ebf5ada06e91fdf462b38ad2e71149d822caa06c520f5b8f88743815187e79` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.41.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.40

<!-- source-commit: 6ea07c43ca231f1e10d6696f62c4b4b2714cf045 version: 1.0.3-develop.40 -->
Published 2026-12-16. Archive SHA-256 `8d9607a9dd6d00a6e12b8c69da868f1c180ee789228c97cd172a51760934677e`.

- Change: Merge pull request #407 from pavanns/ci/dashboard-prod-from-main
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6ea07c43ca23](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6ea07c43ca231f1e10d6696f62c4b4b2714cf045)
- Changes since 1.0.3-develop.39: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0dceac55cd884a18e847257ce012a4b4ebb5c291...6ea07c43ca231f1e10d6696f62c4b4b2714cf045

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.40@sha256:dbbd430463c1eb7492e1c6a5625aa0415ef127a83bdec9be217c40553406f27a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.40@sha256:9ce3e78fb1d335bed31f0314c793a1969d01b5deea1f03f430bae07d9b92eb7d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.40@sha256:07782c259c9429e7d3f765165f494325db94bf196e24ee6f89743b3d8f730606` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.40@sha256:07782c259c9429e7d3f765165f494325db94bf196e24ee6f89743b3d8f730606` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.40@sha256:0e70d785fff9a00ec7901afa49d060fc3df34687b9b36f9db9ffafde6624626f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.40@sha256:984045c67b24897de87fad91ddb206e16c7edff8c9359f64f30d42704bb0b63d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.40@sha256:8a830f50358f81b21a65e351604ce1443c4283db2f9bbd9f9972ceffe923bee1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.40@sha256:da7c29a182a0e007eac12d5be02fb38ef47f142c42a2d5fedbf73bb7df64c081` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.40@sha256:8965bf1c3b2be79b093334d8ce75745f216a83e9e64be67a3587f91b3dc54b40` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.40.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.39

<!-- source-commit: 0dceac55cd884a18e847257ce012a4b4ebb5c291 version: 1.0.3-develop.39 -->
Published 2026-12-15. Archive SHA-256 `2ece23e2be0b255b483cf0907e73561b7fe231103029f92c91869ad0f84053f2`.

- Change: Translate record status in Crop change requests (#408)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0dceac55cd88](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0dceac55cd884a18e847257ce012a4b4ebb5c291)
- Changes since 1.0.3-develop.38: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5e6067aab245589e860682687ec9a90852ec355e...0dceac55cd884a18e847257ce012a4b4ebb5c291

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.39@sha256:9ffc24feb5e60797159b77129c8985cc3d359b8fd94500ad6eaf3c1a14b090ee` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.39@sha256:d604657b0fb981349896ef3602dfebd0b21c1f6cfd509a1394aaedd76c714ad3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.39@sha256:2dbd21ba116a63d9eaa3ceb8fd789a9e1892040d9a9a99cace4f845841475320` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.39@sha256:2dbd21ba116a63d9eaa3ceb8fd789a9e1892040d9a9a99cace4f845841475320` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.39@sha256:a0618fc079fc8f5b0646861a9bb1374d4d82e039a44124578ffb887f63619d7e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.39@sha256:d7d515961802e9abb9863b9719399e8ff9c996db56bbaddfd90948d98b8ab382` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.39@sha256:f3bed4cd109e5d505e4a7b8273b66d44e1ec372f55625cc9d83cdeb2885d3d77` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.39@sha256:5a939bda5fb030238155db44853c69b32c3a20afe19b841c7b966864aef2e3df` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.39@sha256:83f85a6cc55621c9b35e789d45f4864eb7ef8d42d81452c9d7708c515bbb4079` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.39.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.38

<!-- source-commit: 5e6067aab245589e860682687ec9a90852ec355e version: 1.0.3-develop.38 -->
Published 2026-12-15. Archive SHA-256 `ab2e601e3f449524b10bf36169da6f7983e12222287c6eb0d4c859fa487b430e`.

- Change: File import: readable Farmer ID error (#405)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5e6067aab245](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5e6067aab245589e860682687ec9a90852ec355e)
- Changes since 1.0.3-develop.37: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6268d4fa96039c72a40f2ecd3a9aa4e24025d2ee...5e6067aab245589e860682687ec9a90852ec355e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.38@sha256:9a84c481e443219f54c01fb9e1463c9e1136bf4433a84a69f9a36e17c99707c8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.38@sha256:12f8f31f0498fa0dc830fb64413e59fec10dc0ea515d6204cf273c2ca2ade34c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.38@sha256:a8de40307825e5a6766ab0f836212352a1eec8b38085b883f80adabb06fc60aa` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.38@sha256:a8de40307825e5a6766ab0f836212352a1eec8b38085b883f80adabb06fc60aa` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.38@sha256:07faa9a133c99cd6e9924aead9080d0dc102b80592f22f77f07a6324bb093b1e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.38@sha256:868166362b10f323cf500748f4f68174a7939eb3a49a510eaf196ef230bcec5c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.38@sha256:d45cd0464fe2acbf6866ccf581e359c396508a29c952f6fe144cc1434bff6d7b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.38@sha256:cdf2ed815a44584187c12125d71b7def1c7f589817b94330316c52035a9e7136` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.38@sha256:463b9baf4e65a10627696153717bbdc811f74219879f191d1db6aa2d035a4e2a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.38.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.37

<!-- source-commit: 6268d4fa96039c72a40f2ecd3a9aa4e24025d2ee version: 1.0.3-develop.37 -->
Published 2026-12-15. Archive SHA-256 `240dcadcb5908f8ffc934114da72f8353e0f180d743d576974374d8f7f303702`.

- Change: Make a failed startup migration fail the staff-api and partner-api pods (#404)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6268d4fa9603](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6268d4fa96039c72a40f2ecd3a9aa4e24025d2ee)
- Changes since 1.0.3-develop.36: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/51f88df1a7916473365ddcc6eb8f715ffea6765e...6268d4fa96039c72a40f2ecd3a9aa4e24025d2ee

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.37@sha256:b1a8ec0cfad334514cede1fb232728aab201acfcf20f533110e30e8b1ba9e360` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.37@sha256:7e42dd7d7790ab4630229185664d3758014a830975858dd832bda43479370463` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.37@sha256:9000d681bcd85ba66f645d2374677878bb0b9c4b3d044a80c5ae63a4c0a1edce` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.37@sha256:9000d681bcd85ba66f645d2374677878bb0b9c4b3d044a80c5ae63a4c0a1edce` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.37@sha256:3f1abb2ccc71c10962a83545827113828c3212eafc8af91564d350465cb76bab` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.37@sha256:7b99526bee3714501fa9dd9ff4ac2eee7520f5e0ec12a6a483e9d39e7cd374cf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.37@sha256:1c938c56b76fd00063973cd93f4352658166d9ba6820a422642f34688c2adf02` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.37@sha256:575869e6a1208fcb1f3ad77a25b865930fcc606a635454de02ceb07b146397a2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.37@sha256:ef45a5f8c7afcc1a06f3327442202727a97a3ef43896193934f844987d337790` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.37.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.36

<!-- source-commit: 51f88df1a7916473365ddcc6eb8f715ffea6765e version: 1.0.3-develop.36 -->
Published 2026-12-15. Archive SHA-256 `08449ea51c906b1d2f4f1ea0ebef9e1f4211c53bee2800557d77701e05dfc149`.

- Change: Staging fresh install: read the ID-generator database from the release (#402)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@51f88df1a791](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/51f88df1a7916473365ddcc6eb8f715ffea6765e)
- Changes since 1.0.3-develop.34: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9d143e7582f41f4e9afdd350f90c8fb28a062837...51f88df1a7916473365ddcc6eb8f715ffea6765e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.36@sha256:6e9d8d22527c4dd03b07d8ec6dbd94fb755adecef12edb63d09c8b27d4182602` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.36@sha256:56bab039639e9d01754cddc3cd602fc77e001d246fd5642877f614e55d3f07fa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.36@sha256:af0a9535c419f5de1da3aa9fca975dae1eb5ceeb32ef475e8786e7a2f4614c45` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.36@sha256:af0a9535c419f5de1da3aa9fca975dae1eb5ceeb32ef475e8786e7a2f4614c45` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.36@sha256:7b75baf3342858b26512512656d2872f52730224a8fbe142fa28db0cbb7ae898` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.36@sha256:468f54f32d146b24c55c273e3e9c8aac5469702ff1367116a57156a6c04c2c02` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.36@sha256:de40669db33c32c8a7029531d14aa257d5b46e39adaed64d10b3e4f819c3dc84` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.36@sha256:461d6bf8cc4d8394572a145003b88c56c83b48de70e0913776279e52b75c8136` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.36@sha256:cb686d00b431a3e807adf53b949d865f5aeafa1e0d511a49391f5c206fd1c247` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.36.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.34

<!-- source-commit: 9d143e7582f41f4e9afdd350f90c8fb28a062837 version: 1.0.3-develop.34 -->
Published 2026-12-15. Archive SHA-256 `81abcadd46b4f81ac38119a5d4e0fa23e96247e2da582c67168f9696ee2ae3ab`.

- Change: Bind a register-level approval policy for Crop intake forms (#398)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9d143e7582f4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9d143e7582f41f4e9afdd350f90c8fb28a062837)
- Changes since 1.0.3-develop.33: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/aa051a534aa0dd75c722edf228654d7e4d0fd71d...9d143e7582f41f4e9afdd350f90c8fb28a062837

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.34@sha256:80cbdad6bd3330e8b96d1de3d698647f4b96424da529cb8c6d3aec11344e977f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.34@sha256:7414dd75be5df0a157a7694101d5ad5afc54afbace7bbfdc2d30beda7682429b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.34@sha256:5536eb2e55a724a8a8f34c414644981001c38c481c5cdf9d058570c03cd6c7e5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.34@sha256:5536eb2e55a724a8a8f34c414644981001c38c481c5cdf9d058570c03cd6c7e5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.34@sha256:4f05802437f09826eb44461dbeeee2d2bdaec022956c6cdf7dd887b05a03b9b7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.34@sha256:d212ec967034323c7ca5f9c7c6f99aed525737dd15833cbd8f12a6af9298f3a9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.34@sha256:6b0c5e5fac1cbecaa11d5e2e63ee1c26aa8ab26a1d0886d591f2fdb325e61068` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.34@sha256:5d588f79883b9d7344eb360ed127997b51cca70c3e116150e11fb8a4e70fb4b5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.34@sha256:c625f577e3ae4ee5b95679f7070b346e8afc810b54457606ff3b85303b50deab` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.34.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.33

<!-- source-commit: aa051a534aa0dd75c722edf228654d7e4d0fd71d version: 1.0.3-develop.33 -->
Published 2026-12-15. Archive SHA-256 `0c9694f68f69d699026924ffa35683e9e366d7b36a2c02461e7f70ab18e7ca15`.

- Change: Configure connector issuer at runtime (#396)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@aa051a534aa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/aa051a534aa0dd75c722edf228654d7e4d0fd71d)
- Changes since 1.0.3-develop.32: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3d5673560c2bf2847cd5e55e5c54d8d910d7dade...aa051a534aa0dd75c722edf228654d7e4d0fd71d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.33@sha256:5c1834581ab479fd4e2b3b8feab79f88a3460da8b6d21c0cd7f79af9e1cbf4aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.33@sha256:f185bd350791812721c8997c35d06e8c6b80044609feadbdf20f908e2764967b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.33@sha256:002d8703dfb7c55aa931dce4797c55ba7eb94cf903f47f1ca5ee78107ac3566a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.33@sha256:002d8703dfb7c55aa931dce4797c55ba7eb94cf903f47f1ca5ee78107ac3566a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.33@sha256:805037b0c25b78dde0391bbc734a0131923e8202661d36f37f7e68f5e6c8ce69` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.33@sha256:1195a0e9fe85452c3638b9b4b53e48d263098aedf5933f7cc6206b7b3500ed67` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.33@sha256:08f3a853d83fa72a0b321598798ccab98b2edf6098a9001241e94303d30b65de` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.33@sha256:256e2ab5b42b198d8c8d4f0075ff0cfd33c85f3a5663183c95db2a903ec87a71` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.33@sha256:029e73e88fcdc59d10d77284f5dde2d53e930f7cd821745669e3673f82b336df` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.33.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-develop.32

<!-- source-commit: 3d5673560c2bf2847cd5e55e5c54d8d910d7dade version: 1.0.3-develop.32 -->
Published 2026-12-15. Archive SHA-256 `6893d327f2060b303d6419f5e1d511f71d8f16652921154680135ee9d3ee4c15`.

- Change: chore: bump release version to 1.0.3
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3d5673560c2b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3d5673560c2bf2847cd5e55e5c54d8d910d7dade)
- Changes since 1.0.2-develop.31: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/83a5effe30d6f9a13c2bc31431931b012b77f42c...3d5673560c2bf2847cd5e55e5c54d8d910d7dade

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-develop.32@sha256:574beed9ea9fab9fadcfa0a4ee800b0f1c7dd243a50267b87c7b8c0e2b8c2e8c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-develop.32@sha256:acd477eaa7730025a4e6deea067e4103bae1f04898e18c336604413f531fc0d7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.32@sha256:d44a1dc08ab86e517892e9ce86c3a0a7552e9aadff889f6fb4ecab86b1cab87d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-develop.32@sha256:d44a1dc08ab86e517892e9ce86c3a0a7552e9aadff889f6fb4ecab86b1cab87d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-develop.32@sha256:576345225330c68211d1f30958952d34f5449d3f11eed8bd34f0f2c82bf538d7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-develop.32@sha256:28fdd30f7636d65df6c0d9039a2cc6c1b716bb9e66a700a8b3a94ddd5ab61c54` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-develop.32@sha256:5bcbb3cce993798d71dbc2c3b26ed5724f8d04b65e23c365880ab67c29ce9d5e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-develop.32@sha256:a2c110cc88acf0484f089e04cc458a61b1d0dc9780142c4effb0c3bedd18e395` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-develop.32@sha256:cb909136c8703b25fb7523ddc01743018b1255479d1cc6f254e638fce7c5fc1c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.3-develop.32.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-develop.31

<!-- source-commit: 83a5effe30d6f9a13c2bc31431931b012b77f42c version: 1.0.2-develop.31 -->
Published 2026-12-15. Archive SHA-256 `e02e259f0f280c03a7715e535d0760e24e958709423d75df872719add7980115`.

- Change: Accept only 10-digit Farmer IDs (#390)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@83a5effe30d6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/83a5effe30d6f9a13c2bc31431931b012b77f42c)
- Changes since 1.0.2-develop.30: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8825929683173b7066994682f758964975497599...83a5effe30d6f9a13c2bc31431931b012b77f42c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-develop.31@sha256:ecfe414106fd0ccf99658d4955948a81777c65f6981ab5ed8983dd412be090b6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-develop.31@sha256:254879fc7da1f0a75c5c317f1c395ac388c56e188da74f4b88beef8bef33c380` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.31@sha256:b613c840aa493a6f894e7654e91f44765ea3fd51452b655fbbf1724cae9c042f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.31@sha256:b613c840aa493a6f894e7654e91f44765ea3fd51452b655fbbf1724cae9c042f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-develop.31@sha256:1262241c10e14383ec1d9e2d951181590956a52ffde1b6d57386fe0823382ea3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.31@sha256:a52c1db5553e14f250622454bd8f52d770f49ba4322aa88e05711b5e67db417f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.31@sha256:6b1af7e05e0143f755cd9fe5770cfd86eec365906a23b8a9825b7cb3137a6f54` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-develop.31@sha256:d6e9a17ca1e5bbbe6a0af9de5de558a205b0a3922840dd3fe25352740ebb1bf4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-develop.31@sha256:77f35c7a0c02ffeddc6416fe23ea9e3096ba85ee7f020ada8ed5df7ca0466bc8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.2-develop.31.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-develop.30

<!-- source-commit: 8825929683173b7066994682f758964975497599 version: 1.0.2-develop.30 -->
Published 2026-12-15. Archive SHA-256 `981c63ceb3bdb7455af4ae1974955b23109c2f39b0840f75bf8a71644aa8b7d1`.

- Change: Translate register and intake field labels into Amharic (#381)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@882592968317](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8825929683173b7066994682f758964975497599)
- Changes since 1.0.2-develop.29: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/56e5ffd3faa0e2f483d1a978da5b69b504614552...8825929683173b7066994682f758964975497599

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-develop.30@sha256:dc10ea3f9bade95b5d87f7e93a7c43861ccbed4bec3f3790ce21cd6770e562f5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-develop.30@sha256:c504c60dd6300859094dd418a0089af215a20dd82e2764a17a36139499d2222f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.30@sha256:a001781bb6d140f3a05b226ba1a67af2f951c359375d24ae4ac33ef1a1c7244d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.30@sha256:a001781bb6d140f3a05b226ba1a67af2f951c359375d24ae4ac33ef1a1c7244d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-develop.30@sha256:8f65de7e72f1ee1e0ff99c2e66882b17320f39a7b81675f51e9dc814871edefc` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.30@sha256:0a68411c8de569073c706bb966c562ba1e46a6f04a29a55c5b5c4e15fc90adff` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.30@sha256:1352e675b3cb9f203b26deb97b2785929b49d9bcd6c13d8af3443dc4d65eb0e7` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-develop.30@sha256:684a9bc2eb7513500424b0c1b22d4ec8c7af457443a0490baf91cab55a0ef249` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-develop.30@sha256:50e8ebfbae3316b3cbd0f9b2e997dab6be73ff8058b7254235391e101eccc5fc` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.2-develop.30.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-develop.29

<!-- source-commit: 56e5ffd3faa0e2f483d1a978da5b69b504614552 version: 1.0.2-develop.29 -->
Published 2026-12-15. Archive SHA-256 `1c485008ce6bb4ecb776e90e6a9865c304da612139666ac46aa56fe014e99c2e`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@56e5ffd3faa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/56e5ffd3faa0e2f483d1a978da5b69b504614552)
- Changes since 1.0.2-develop.28: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/56e5ffd3faa0e2f483d1a978da5b69b504614552...56e5ffd3faa0e2f483d1a978da5b69b504614552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-develop.29@sha256:05388fdaf82a6e4f0a4482b04e7380c710fe20475a816686b3152051f25678aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-develop.29@sha256:d85387872d0ca0d5da107a6a791b6ced7f22c302cc4f9fb65868a1b34746972c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.29@sha256:3ef9fca036f21a1e30d75b9bd1edd458cba15416d039cb13bc8e4b791ab1d7a5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.29@sha256:3ef9fca036f21a1e30d75b9bd1edd458cba15416d039cb13bc8e4b791ab1d7a5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-develop.29@sha256:ae5081975926dc5f55cba9910adce316b29fb3392cf48712fb212e1cf8530609` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.29@sha256:39d214f6dfe6b2495c43cd7835c6ab5e3b1b4f8f3be02c56f2cde51b07658d38` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.29@sha256:9cd240dd4c203170dd397afe0b569f14aad3e034b17a1051069333ab59721b20` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-develop.29@sha256:795e88be425bf401fbdad7c39e713ce7063f0ea8b30a6690f03dccd6cf6b65a8` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-develop.29@sha256:3d756da926067f34334ec2dda66869106da8b9e43676fdbcd476eddb56c8c2c0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.2-develop.29.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-develop.28

<!-- source-commit: 56e5ffd3faa0e2f483d1a978da5b69b504614552 version: 1.0.2-develop.28 -->
Published 2026-12-15. Archive SHA-256 `08dc190400ace5b22bd5a3c5c0d6e6af1adffe319d7fe2b9c068f4a4a95bef19`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@56e5ffd3faa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/56e5ffd3faa0e2f483d1a978da5b69b504614552)
- Changes since 1.0.1-develop.27: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c294eafe55a2abbfb7cbc237df73848ee0720026...56e5ffd3faa0e2f483d1a978da5b69b504614552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-develop.28@sha256:6336cbee6802666ff86eea63afd278d422c27cea68c3c4b20cd1449f0a824b0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-develop.28@sha256:3709f3259ab44c019cf71e38da5182779902a42ed5f7b48c484682ab8bedd7db` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.28@sha256:0c8da0758003b8c32a51fbf58613fd7390432c419c3cff346cdf6bf9e6e96abb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-develop.28@sha256:0c8da0758003b8c32a51fbf58613fd7390432c419c3cff346cdf6bf9e6e96abb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-develop.28@sha256:fdd04d8dc8c7db7bed4e1a628dcf807653faa528bea4ff23220eb579d51df82e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-develop.28@sha256:71e427b0c8b9298bb61ed50cf7e155754f6840f50b0bcabcca9578fddc89852c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-develop.28@sha256:ed2bf721c044fc413f88fc296a3899311591b63e11dadec048a642fc18dc78f5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-develop.28@sha256:1bd38afc759d3e541a756a73b1d603b1eb3aff393116010aca5b2a4fad4e5361` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-develop.28@sha256:3ac6b18ef3e28aa65f9cb5720d889a3bef2e41f3b0b5613b7188010d3ce7a3f5` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.2-develop.28.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.1-develop.27

<!-- source-commit: c294eafe55a2abbfb7cbc237df73848ee0720026 version: 1.0.1-develop.27 -->
Published 2026-12-15. Archive SHA-256 `428455c16791f8f0bcd474b32f6cc91066648896996d1ad0b5b2c4fd889ef3bd`.

- Change: Fix the pipeline approval install and remove unused code (#388)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c294eafe55a2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c294eafe55a2abbfb7cbc237df73848ee0720026)
- Changes since 1.0.1-develop.26: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/59c8a55a3bcbbc04e66365157b0caca43ab217fc...c294eafe55a2abbfb7cbc237df73848ee0720026

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.1-develop.27@sha256:1a65f5a7f60dd76942d74a4b98a657002476fbe43a31627db8d2c9e7c88f51ba` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.1-develop.27@sha256:25fb6d4a04a929f9531cfb62325cb4c8bbb029b149ef515ff3a5013bf293176c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.27@sha256:282553eee1e74262949b11fac5a04980407192a35841ec5ea44452efeae7b82b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.27@sha256:282553eee1e74262949b11fac5a04980407192a35841ec5ea44452efeae7b82b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.1-develop.27@sha256:baac4a73d856c4c0ee39f642d1c54fb72bbffbb57306f0c820fbcb1c3746e23f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.27@sha256:c7a88650276ee5f7cd950847843f6cecedf99c9d28a543687ed4a4122a87a8fe` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.27@sha256:a1c56f1bbfea5090364649625739150ce8839168708061c2afb72760d8990540` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.1-develop.27@sha256:b2577f02694f577c5200bcefbd1c75b467c443f62ebe9dbff2f0e8526aa25b64` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.1-develop.27@sha256:86487848be154297bd90da39cd567109a18d86b854d1149234a0d914bc23d54a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.1-develop.27.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.1-develop.26

<!-- source-commit: 59c8a55a3bcbbc04e66365157b0caca43ab217fc version: 1.0.1-develop.26 -->
Published 2026-12-15. Archive SHA-256 `d1571aadabdd09260bb4d96aa9ae8b6791b011183e725f26367226333cdd0829`.

- Change: Merge pull request #387 from asmitonweb/staging-fresh-install
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@59c8a55a3bcb](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/59c8a55a3bcbbc04e66365157b0caca43ab217fc)
- Changes since 1.0.1-develop.25: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/04e9d405185756dce2bef42192546fa7539e41b2...59c8a55a3bcbbc04e66365157b0caca43ab217fc

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.1-develop.26@sha256:40bcdc832ab881f93c2b51403bd40c34b2ae6b33a7cab95bf4a62adcf8891829` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.1-develop.26@sha256:70cd94020cd53063acc451e47af4b359eedad2a400a2a1d994331673f8bcaee5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.26@sha256:656f22fea48c6c4d2a5ff76e9a44ca35d5277ba0251f09d9ad89973989e57aa3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.26@sha256:656f22fea48c6c4d2a5ff76e9a44ca35d5277ba0251f09d9ad89973989e57aa3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.1-develop.26@sha256:11f3a90bcdff5dfca865828ecd954afc82ac66185d123816cbfbeebfd850ec57` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.26@sha256:1c05f9a3aae18045db79c6c53ea2f68955272ef0933351627ed3d69a37934a4b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.26@sha256:b55a57220ffbc88fa637ce32da60256aa76d7d08b575fdd57e276f3fff014503` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.1-develop.26@sha256:b813549ad85cb80863b9ab1cf14dbc8688b662dd83496ac0baabb930fc154c98` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.1-develop.26@sha256:c6f1a07e7372c69dda95d3a851dfa264b4629b9e2a4fe336c1578643dcaccee0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.1-develop.26.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.1-develop.25

<!-- source-commit: 04e9d405185756dce2bef42192546fa7539e41b2 version: 1.0.1-develop.25 -->
Published 2026-12-15. Archive SHA-256 `0ea66a8c013eaf15548da57c7b70e0eda2bfb91f91236494860f73b96badf81f`.

- Change: Offer the bulk upload sample file in the Import from file dialog (#386)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@04e9d4051857](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/04e9d405185756dce2bef42192546fa7539e41b2)
- Changes since 1.0.1-develop.24: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/13812574d0c9128253c126accecf2014dbfb5a04...04e9d405185756dce2bef42192546fa7539e41b2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.1-develop.25@sha256:ab08470305bece5df7bc55f91d30b911cf8889cc613f0a383984880f283ebeec` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.1-develop.25@sha256:1d3a6c8994c85bfbe657f3b78e778d7167d2c64be2a6ce9b0100a7ce6913e042` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.25@sha256:0f1ab84bd0fd705c153ea160fc1c464e5ddb1c1746ab4a7f7e05714303eb2bb2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.25@sha256:0f1ab84bd0fd705c153ea160fc1c464e5ddb1c1746ab4a7f7e05714303eb2bb2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.1-develop.25@sha256:a980b2dc5ff1506d1a2efd5c41420652b19aaa6cf66f9fe00cee165010e6fa94` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.25@sha256:8b85bc2e59abd2b9f3d5c58a81b803fe0845337e9d5621632ca7b5d9f8ad1ead` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.25@sha256:ec78c26bbc878a6449a5f43b94ff07a08a3059334e2fed2ef1851e64b7050c6c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.1-develop.25@sha256:2b7e2e1112cff3ee67e0fc90fb1b49d4d80aff830476e62b82b89ba5adba3709` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.1-develop.25@sha256:12a4cbc0616a2b36dddc582a94611abce66d80fcf58f49ad98d2c0fdd390734e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.1-develop.25.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.1-develop.24

<!-- source-commit: 13812574d0c9128253c126accecf2014dbfb5a04 version: 1.0.1-develop.24 -->
Published 2026-12-15. Archive SHA-256 `12438902b47537f1250b77dad5f0dd1db2dd8ce5120f4f43ae2df28d1f58d48c`.

- Change: Keep the calendar popup fully visible in the crop forms (#385)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@13812574d0c9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/13812574d0c9128253c126accecf2014dbfb5a04)
- Changes since 1.0.1-develop.23: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1b248311165b733ebdaa0429a2391c54593878f2...13812574d0c9128253c126accecf2014dbfb5a04

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.1-develop.24@sha256:4f46ff58e0404067e4f79cc8a4f93199f6f7d722968401682efaad549ab90a81` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.1-develop.24@sha256:b22148ad1c15983df08933fd6cf3fff01e74d8994af5059d8c78fa8e3ae29a56` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.24@sha256:4d283c0a54793741c205f4d33aaa4db99efb7f832b98a4cc699b96be17eb1ce4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.24@sha256:4d283c0a54793741c205f4d33aaa4db99efb7f832b98a4cc699b96be17eb1ce4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.1-develop.24@sha256:ee7d4de94afb38be1d3cdd3a0dbd9f0b5992d9f1394e796fb5ce5f39cf79bf31` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.24@sha256:178044f06a2076b736c520cbb9bf55fd8bbab13b02b35c4135b77b1ee2f8dabe` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.24@sha256:297687f834e0d9cc506946c1cfbd8c279d62467e110d7f9235d4749d9532686f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.1-develop.24@sha256:de26eb74de98c15d12e472bf4b81fc11241957105286b86cadd3a0f833d789d6` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.1-develop.24@sha256:a22917cdb39859b7c1f5e45c56897b890448346474aa2685b76bc92aea140682` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.1-develop.24.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.1-develop.23

<!-- source-commit: 1b248311165b733ebdaa0429a2391c54593878f2 version: 1.0.1-develop.23 -->
Published 2026-12-15. Archive SHA-256 `720600bf8c6e1217f723757a0bd17c11580cf22ecd0b0aa6f21572f824b68229`.

- Change: chore: bump release version to 1.0.1
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1b248311165b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1b248311165b733ebdaa0429a2391c54593878f2)
- Changes since 1.0.0-develop.22: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9b89a198a779a7353334ebbb1ed0bf655f908a1a...1b248311165b733ebdaa0429a2391c54593878f2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.1-develop.23@sha256:20f0c546cd5e5e23884bdd59a14f4918e13739949e898f0f1c452a81baddee1f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.1-develop.23@sha256:bcccce47876331a5c4b0958ddde0ee619d5dde88a41cdf084850af8439b8f143` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.23@sha256:47ab4ea8bb93f3b4533d06352f810eaa2ffc06504d08644a31e41100a146b73c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.1-develop.23@sha256:47ab4ea8bb93f3b4533d06352f810eaa2ffc06504d08644a31e41100a146b73c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.1-develop.23@sha256:77b15294b9f024cd445ef1721d0f80f179166873ceb5c9603eec34f9c193f880` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.1-develop.23@sha256:8a4f23e0a22da2cc34fb597f669705f186a2e86cae3040954f368846bcdd595a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.1-develop.23@sha256:6ed4ade3c97da51031e6d7d70f3fe063f2bd5330bd4cd6543e776279a163ce95` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.1-develop.23@sha256:201fc3c4c05fdcf19519fcf2ce95c16f13ca57824de0ffc8cea400906f0900da` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.1-develop.23@sha256:79de20f1c4f600825d028805d8f9f98084a457bfa32642d0ed555fc5cb962df1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.1-develop.23.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.22

<!-- source-commit: 9b89a198a779a7353334ebbb1ed0bf655f908a1a version: 1.0.0-develop.22 -->
Published 2026-12-15. Archive SHA-256 `2530135cade3613af08d7dca28b1874bd384e07e634cd0cc2c398736c035661f`.

- Change: Check a Fayda ID against the Farmer Registry at Submit when the Farmer is not here yet (#380)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9b89a198a779](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9b89a198a779a7353334ebbb1ed0bf655f908a1a)
- Changes since 1.0.0-develop.21: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d371a21ce115cd563d9ceda58e2a018fe838c690...9b89a198a779a7353334ebbb1ed0bf655f908a1a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.22@sha256:56988542f51734c7d93e95cd7e9de9a4bc5e26b4180eea4f35922fb907317972` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.22@sha256:d1b1005d2c64a4d96f2a0d468c5bbddd9f710c4f6d795b4c763cebf003a72c2c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.22@sha256:681372bef95c8543ed4503ee14843e139fef49a97733a672c0bfc2322f912b03` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.22@sha256:681372bef95c8543ed4503ee14843e139fef49a97733a672c0bfc2322f912b03` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.22@sha256:3e0b8c7a94fdd49d0308de59c7df92104b6602e74307c546a630daeef18ba0a6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.22@sha256:43e0e517ff7398a8afdb7aa788e8b087493247f49ef9a255c5394036c19c5d13` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.22@sha256:95a59d0faef6a45eb06f2a40a43654c23e4f2d3118d5eb34dd4b766f2b409ecc` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.22@sha256:b89983bb2051b9191502dbccd94d0c31174df8bd14bdd0199911ae2616e156b4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.22@sha256:68f4b434d7566e50062712e4c556d408e22d310f354efa07727201d4fa59872a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.22.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.21

<!-- source-commit: d371a21ce115cd563d9ceda58e2a018fe838c690 version: 1.0.0-develop.21 -->
Published 2026-12-14. Archive SHA-256 `be900c2b556a41d63f2a53172c2e8a9c872625e126ed14bdeabf63e2f4f70194`.

- Change: Keep one pass-through enricher and record where our rules go (#379)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d371a21ce115](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d371a21ce115cd563d9ceda58e2a018fe838c690)
- Changes since 1.0.0-develop.20: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0c69a2b3b380515883586c70dae5bd48f79657c3...d371a21ce115cd563d9ceda58e2a018fe838c690

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.21@sha256:7be8a0b21cda8648ff0c8fe326cd46eeabc7ec707532f443784aa9a2894c8a1a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.21@sha256:ade7497cb664546afe2ed01046c51daf0520190c0c84b45606a4da83fa27ded0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.21@sha256:f54b3d593f794439fe7872e891cbbe4dc161834b7fde7cc1bd24d8738e42086e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.21@sha256:f54b3d593f794439fe7872e891cbbe4dc161834b7fde7cc1bd24d8738e42086e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.21@sha256:162b6c970c3ecfe393fad7ea3130f9430153f6afdc9dae32586d64a64dcac7c2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.21@sha256:a8af93a30d3b6c8fabc2ef6fe09d6a046fb848e70870ad9e1c737ee916576376` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.21@sha256:9991a4c2a3f58c310bc0fb40771288576fa581953c4de0f3021c9025da0d639c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.21@sha256:425e65eae9c8c6fbfc8333a95e100cd174a2f361f99cf2d936217d7cbe2a5fc5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.21@sha256:7746097b81180e6e859a50783eacda0c9eedefc5e98c2e691d69d1845be6f401` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.21.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.20

<!-- source-commit: 0c69a2b3b380515883586c70dae5bd48f79657c3 version: 1.0.0-develop.20 -->
Published 2026-12-14. Archive SHA-256 `f96c0540ed039b8ef04528f83d5d6e7b557bee21b428b24a00a500ccb0e5ad83`.

- Change: Use OpenG2P's seed layout instead of patch files (#377)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0c69a2b3b380](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0c69a2b3b380515883586c70dae5bd48f79657c3)
- Changes since 1.0.0-develop.18: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2e65ee63420a26edee23a2e682fdf98e42cbf253...0c69a2b3b380515883586c70dae5bd48f79657c3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.20@sha256:07e7438cfbcbc887081dfdddaa8ce25de341a1b404ff794e982ff8c26b6dd753` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.20@sha256:e38d046b6f39bdfb58041a42906b6c4c2dac99623f00e009b7fa1b608c3cca1d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.20@sha256:ca07c0aff4bd471a600ace2f7496b68683cf8a2ec9b8f1fb68664c1289ac4475` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.20@sha256:ca07c0aff4bd471a600ace2f7496b68683cf8a2ec9b8f1fb68664c1289ac4475` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.20@sha256:cec3fcae872268b1ad0367f53e0638431719e7ec028aa3741a4ea37933ca2ca3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.20@sha256:0e2d456ffd7e415a69a62062fbe12e203926e6db122b0774a1203da183953b70` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.20@sha256:301092f18825628bb2ed3c2bc9d116848be3256bb8f9553090a71f831ce7d83a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.20@sha256:26537ddf6d11aeef7f18d6e734e2dd314831ee5aba558c2aae4383fdc5519557` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.20@sha256:72e82ee92adb31c13e02758655ed0c9def1d05564be2f6cab809039b280a2687` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.20.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.18

<!-- source-commit: 2e65ee63420a26edee23a2e682fdf98e42cbf253 version: 1.0.0-develop.18 -->
Published 2026-12-14. Archive SHA-256 `09d5a53a1390bab6788adc88b6ea264f80948dde6603a0eac1c7d480a2640f47`.

- Change: Release Crop to production from main: prod pin, prod-dry-run and prod-deploy, rollback runbook (#378)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2e65ee63420a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2e65ee63420a26edee23a2e682fdf98e42cbf253)
- Changes since 1.0.0-develop.17: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/db49a615c01003e6296cd6ff2f51282e697e7d41...2e65ee63420a26edee23a2e682fdf98e42cbf253

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.18@sha256:26458f73dcfce84669863f225c32b2e79e1bb45036f9df84fceab64b6dc2c47e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.18@sha256:0517f35315fc99ea076a629253f9e9ac6a7327f4716187fb05917c1fea4cbf40` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.18@sha256:daf5ac890d2b5a2aa3e94df15f968178638bc7aee4b2dafc48c19399393508bd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.18@sha256:daf5ac890d2b5a2aa3e94df15f968178638bc7aee4b2dafc48c19399393508bd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.18@sha256:89828c06ce15d8205aa42912700c36b6e08f5bf757a0cbca98c4a0cfb5b9b1cd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.18@sha256:3f8b3a3bfe4465e69be38c0c6af5739c927bd6737f9ca4f8aef3db55f2bfd781` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.18@sha256:1bff48368f8d786e2583ee967a85b5d842d72e3ef25abfff028157bebe53a19e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.18@sha256:d0fbe5424078bb2aa923a9c06f1e6a9de42f423e7d502baeaca6cce33b367a99` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.18@sha256:f19849d9081e6fd2edfcb20e0986bc89d5bfd86ea2ea5bb491c4825fc4b5d011` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.18.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.17

<!-- source-commit: db49a615c01003e6296cd6ff2f51282e697e7d41 version: 1.0.0-develop.17 -->
Published 2026-12-14. Archive SHA-256 `f4ad3823795e220aba3b7896e7c092923469c3f751bd793fde6d1ecb6189eba8`.

- Change: Approvals as in OpenG2P's reference setup: named users plus admin, two stages (#376)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@db49a615c010](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/db49a615c01003e6296cd6ff2f51282e697e7d41)
- Changes since 1.0.0-develop.16: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7709caa6c3fda2553f6aa59f208eadbb99470b93...db49a615c01003e6296cd6ff2f51282e697e7d41

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.17@sha256:06af32961bbdc72d38c784743cec2676b382c9206c9bfaee1b6a02c19ca4e791` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.17@sha256:10569c09bbf2eae3484c954577da59cb7c7d031a6bc408151d905703a26bdb91` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.17@sha256:43cca87afa31992886a676ba4ba5a7342768f1b47cc9a91d36bbc8509c771555` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.17@sha256:43cca87afa31992886a676ba4ba5a7342768f1b47cc9a91d36bbc8509c771555` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.17@sha256:d971b196409b168eb9c1f35e52d02d3f094fb27b8ba2a9c5400dc0d3da75f9e8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.17@sha256:cff225316b2bfccbe907a5acdc3a74defaf124b56664d8f0bfeb177c8415b82d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.17@sha256:b13d5312b56799b94ca56de27cc82694fb7ef6314d02b29ea5409ea3980b14dd` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.17@sha256:cdee4ac4a02819443dbe14d4f4db204bc185c69bb4c320d3f68c87839ffe4f09` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.17@sha256:c172db7f3b4a0e27d360b6305d831bdec75e607aa246732b791dcebb37946258` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.17.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.16

<!-- source-commit: 7709caa6c3fda2553f6aa59f208eadbb99470b93 version: 1.0.0-develop.16 -->
Published 2026-12-14. Archive SHA-256 `9a668a7bf5a65165cbb56dabc4d823c3784e08a2cc14d08e8ba71e14e9836558`.

- Change: Build the images on pull requests and start the staging version bump again (#374)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7709caa6c3fd](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7709caa6c3fda2553f6aa59f208eadbb99470b93)
- Changes since 1.0.0-develop.15: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/730f8d5fe494d13d541acbcf852c8340c1640b60...7709caa6c3fda2553f6aa59f208eadbb99470b93

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.16@sha256:262866d5708c0b5adb6b792e66fe4c060b158227b1ac90eef3bef83767a28696` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.16@sha256:6ecb4f075c30ffb240925f91f83ba8c4021abfb776cfccc74744ee4924622b15` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.16@sha256:308d06aaa50dfdc68e8f7047a71d652a426b4f369fc37afcd822712ab02f5a14` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.16@sha256:308d06aaa50dfdc68e8f7047a71d652a426b4f369fc37afcd822712ab02f5a14` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.16@sha256:49c0b90dbac74dddebe6a80321abb513265014872a9d31a651725cd29687ea92` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.16@sha256:b35ba9fdd89b28adad298a9956901ca4431554e78e886c86a7168ed85f559158` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.16@sha256:118def3da52925e9cf2c91b58d1c3e7a2c46ca0ba39be6e669f64d170e07014d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.16@sha256:e5837ce9d4c8111e3ec650d0e26590b5c7f44a8dc013bd05e8f87cbf9070df6d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.16@sha256:2fc8db473df24b2dc25f56e66a718d308f1485c11c4b50c2c5f6046443ef34c5` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.16.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.15

<!-- source-commit: 730f8d5fe494d13d541acbcf852c8340c1640b60 version: 1.0.0-develop.15 -->
Published 2026-12-13. Archive SHA-256 `5cf4ecdbf125ae5698583ef4cbe6ed48311ad9cc54f0c487f30bc5c86cc6ac64`.

- Change: Test this repository's registry chart templates here (#370)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@730f8d5fe494](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/730f8d5fe494d13d541acbcf852c8340c1640b60)
- Changes since 1.0.0-develop.14: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/957884ecd7d96243ce4681ebed9f527231373826...730f8d5fe494d13d541acbcf852c8340c1640b60

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.15@sha256:00c1a98a289a0d7ef1cb059b82cfffec6d9046c7f4f769b985d506e4d6071446` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.15@sha256:7d5f8fd921bfba6111965fbd00e9bad3edc8774dfadce58516a6efec329ae623` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.15@sha256:a4762671ed835bcc3ec0f251ab504b50d48017f4efb39067d0664469b3bbc07a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.15@sha256:a4762671ed835bcc3ec0f251ab504b50d48017f4efb39067d0664469b3bbc07a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.15@sha256:35ba97986024d81aa8b0d1a9dc0161fad288c061173f98a56f9f2f484f75fbe9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.15@sha256:bee2b49227284371d0a3c9d5a20721d8187203085f1933cbb3088b25503e0860` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.15@sha256:6d4276deec2d39647f85c344ec2f78deb037a40ca6484cf697a8eed4ae49e661` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.15@sha256:c1dfbbedec6479ae8a06a33a274c949fbf3b42084372792e8d153c0e82a72dad` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.15@sha256:e4fbdcf8ab4f39e8ff92163e44a8a2cc0add1be3e866d0c3b63f5e7b2c56e8ad` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.15.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.14

<!-- source-commit: 957884ecd7d96243ce4681ebed9f527231373826 version: 1.0.0-develop.14 -->
Published 2026-12-13. Archive SHA-256 `04f9d926758bf9e859cad0802e9e37ec324bfaa57077504a876666434cb1690e`.

- Change: G2R-827 G2R-828: fill the farmer name at approval; one active record per farmer, year and season (#372)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@957884ecd7d9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/957884ecd7d96243ce4681ebed9f527231373826)
- Changes since 1.0.0-develop.13: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3c25beb15e47b5e232f9023c9ca679ba2f4c7703...957884ecd7d96243ce4681ebed9f527231373826

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.14@sha256:892a67f102e02ab3a613338f6714cf045539de46cf6bb278018349c4bea0ac56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.14@sha256:e0972b88c0ddddae5a6d167c6f99297b872a8d9ab17e8079730c2e8f429603c4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.14@sha256:465c26225e03746285233f5fee81a7452309a65ae4b6e18458832556d6484760` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.14@sha256:465c26225e03746285233f5fee81a7452309a65ae4b6e18458832556d6484760` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.14@sha256:9414e399503e40c3aa438e171350eb46acc7e3644b37f961d7abd7663ac07180` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.14@sha256:81bbf1dc53fe1c4f1ece96f1ff8d3ec1bd969939dd6834d2caf5fb3685567513` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.14@sha256:a9a987393bae315526f49ddd91334a05f54d3cff96217438fd96d3630ff44a50` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.14@sha256:b5b72a1ece0ef900196397e9bb659330fa73069746979d6699e9bb989b88b9eb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.14@sha256:b1f2815f42a1c381590bca9fe11d85571b1b030a65cba273ecfdb0eed706ec07` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.14.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.13

<!-- source-commit: 3c25beb15e47b5e232f9023c9ca679ba2f4c7703 version: 1.0.0-develop.13 -->
Published 2026-12-13. Archive SHA-256 `c3b11b03a8c4e0a32d90cd10367d38bcd8aaae9ab2cfc1860d1d6fe16c0af6e8`.

- Change: Submit an intake before its Farmer arrives; hold approval until then (#371)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3c25beb15e47](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3c25beb15e47b5e232f9023c9ca679ba2f4c7703)
- Changes since 1.0.0-develop.11: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d2fbf65dbaf3f1067340ce046a94358eaa0d4477...3c25beb15e47b5e232f9023c9ca679ba2f4c7703

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.13@sha256:322b77627c85a4835f779466e9dfe927f1a6bc609da2785ecdd66200faed0aa5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.13@sha256:017a8ac6e233e5eaaf7b7cced858843a482ff9307eec907917715ab9926539f4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.13@sha256:ea382cc1a12663b6943575b7ab32a5c3f9688addfdd7c247e34bf90770a60110` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.13@sha256:ea382cc1a12663b6943575b7ab32a5c3f9688addfdd7c247e34bf90770a60110` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.13@sha256:c57a1ef9e8c5a3a116f50065ae1fb486225379c07525cb746b61b6dee2bbb3c4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.13@sha256:8a4b269738de20250249d967f8b754c5e3a5db02464a692fbc2ad71e514a582e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.13@sha256:fe0f5cc92263fb30827fc1d6a482c97269761f71f14bbf549aae66e4772bc085` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.13@sha256:80224013c90f547223d8b324f332ee6e7447a99584d4daca56e42fa9a8d56d4f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.13@sha256:a24f16c525c119f558a8be2e079cb32e7bc5493a894a1f1391f99326be2c5469` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.13.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.11

<!-- source-commit: d2fbf65dbaf3f1067340ce046a94358eaa0d4477 version: 1.0.0-develop.11 -->
Published 2026-12-11. Archive SHA-256 `e417098df403e7cf34541fd386e8b24626e5c33f4df656a669a3719779989495`.

- Change: Farmer from the Farmer Registry's answer to Crop's asynchronous search (intake for new, change request for updates, auto-approve by config) (#368)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d2fbf65dbaf3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d2fbf65dbaf3f1067340ce046a94358eaa0d4477)
- Changes since 1.0.0-develop.10: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/12eb553d52753d734393ebcb515244bdeef23674...d2fbf65dbaf3f1067340ce046a94358eaa0d4477

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-develop.11@sha256:24f3da3d6555c23330e9275691f37ca086bd51022a7e4d85fc972c43b872a6f0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-develop.11@sha256:0a3aeaa4f4e85484b5d919fa12dbeb770253233cd598e4d7c2e2c88e1435e4b5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.11@sha256:268ab097abf7d89dc93dc0a5e34d45fb020f5f737ccf7c5679e7cbeaea00c220` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-develop.11@sha256:268ab097abf7d89dc93dc0a5e34d45fb020f5f737ccf7c5679e7cbeaea00c220` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-develop.11@sha256:961f64e8228b79c37cf8ca53fd5256c2f1a0a6324ea2c9ec7eb785dcd5ec5014` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-develop.11@sha256:e0f11d28985f9bbb3d169e9f67d963ced05c637bf776b0b39faf8d92ae550169` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-develop.11@sha256:61646ce17d1896653f5942e6ea0d0c559c909751dee23836f60ee9a7da59bbf5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.11@sha256:6468d59ce3d3a64e04d3a351bda4a7269ec5251ca261e3b4b2653f92e93a75cd` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.11@sha256:6d26e87bb7be97f5e5962952994e33c3f4367210f757683fa388930cd4a7bc2a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.11.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.10

<!-- source-commit: 12eb553d52753d734393ebcb515244bdeef23674 version: 1.0.0-develop.10 -->
Published 2026-12-10. Archive SHA-256 `f09f8176aed92591e233afbdbf7d5a490ec065aa4c418ee2403fa96674ca8648`.

- Change: Search the Farmer Registry for a Farmer ID with the expression search that returns the whole record (#366)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@12eb553d5275](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/12eb553d52753d734393ebcb515244bdeef23674)
- Changes since 1.0.0-develop.9: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9c16dbaa704130e606615c55f70e619adb108c94...12eb553d52753d734393ebcb515244bdeef23674

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.10@sha256:f43ad3cb0ad2566d155b88f902f931839689cc1470607d5a6dfcc29cee295071` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.10@sha256:109dc25a219ef88809c66cce2881698fc1b451b2102ffa37c7306452154389a6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.10@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.10@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.10@sha256:e4fb5843eea96cad77b90f48811367bd3fbbfcedb9fe29190c15914e56b6b4b0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.10@sha256:475b9ddc0937b24eb57e85f5cd31c1d2d6a7cfc1aa206609d6eadc2776e4bbd7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.10@sha256:0653920a4856c080fb3525b828d2af2690482823920f648ccbdb1eed08d3638a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.10@sha256:c25b20d9d123d98597d2c1f15aa4deb7f833b99df399c377e08d33eb0e6ac309` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.10@sha256:477e6fe18f209dd414e062b0b319137d3f539910ccb6764e612bf71abd1e9bf3` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.10.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.9

<!-- source-commit: 9c16dbaa704130e606615c55f70e619adb108c94 version: 1.0.0-develop.9 -->
Published 2026-12-09. Archive SHA-256 `e6134574ce937375b2e99ecd235737f89f24955164b11697c1e9eb23542ac572`.

- Change: Name the header fields of the Farmer Registry's answer that differ (#364)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9c16dbaa7041](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9c16dbaa704130e606615c55f70e619adb108c94)
- Changes since 1.0.0-develop.8: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/28141314b1d42fed05b79265718e0c44b8728e54...9c16dbaa704130e606615c55f70e619adb108c94

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.9@sha256:03e28d90465fdfa22317afc84c6f556de87bfe39c8de1dd5e4d40462bcd5aecd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.9@sha256:6ab0f4f4e3218c468cd5935c3e3f416c35d6806f1a4b9336ba307e79c24ad859` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.9@sha256:3085c16c6443b8f62cb267704cd2fa5f603e2c71e755ab4b05007afb66de0318` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.9@sha256:3085c16c6443b8f62cb267704cd2fa5f603e2c71e755ab4b05007afb66de0318` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.9@sha256:16a0435947ed44c5d2a77bca626a9b9f7d0496f3601280e5243ab86cde3d6ec5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.9@sha256:315095438d99381dd689509ee808e9f42097bc437c841688c7341d303ed4b6a4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.9@sha256:2d10eb614e7cf6a175dd835312e85dfb85355f8f51251c234ee1414a2141fa73` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.9@sha256:8edf09cc7481ac689bd6a0741c2f4df0489e65af2266ab2e55b06c0493ae1289` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.9@sha256:898876aa354ea2dd2759f87c2095c4019940a9f50238f4c87202395a589e674e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.9.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.8

<!-- source-commit: 28141314b1d42fed05b79265718e0c44b8728e54 version: 1.0.0-develop.8 -->
Published 2026-12-09. Archive SHA-256 `ab5b20f76fea1ab747f92a9ca11d5a56385cf12ce30da25bbedc008e46a99a36`.

- Change: Name the check of the Farmer Registry's answer that failed (#363)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@28141314b1d4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/28141314b1d42fed05b79265718e0c44b8728e54)
- Changes since 1.0.0-develop.7: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2e35fc0dd29b1ab29c824a329e3ce637ab80376f...28141314b1d42fed05b79265718e0c44b8728e54

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.8@sha256:70f1813cad0c9ea41a8fe067a18ddf39a119776bc3b104fa6c55ed148e542b35` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.8@sha256:79672f348903eea278f4c9ea3e95fc8b0b7693d7dec00f4b68646400874a7af9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.8@sha256:3fd45445a8909cdb40199fb360feaaaeace3f85d420ca827bc552fdc88cd04ae` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.8@sha256:3fd45445a8909cdb40199fb360feaaaeace3f85d420ca827bc552fdc88cd04ae` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.8@sha256:c94895b048e036cd68623b85ee56228b4de66a20b72b2eaaa699093440bea651` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.8@sha256:f0c03580707a81ec0e18fa703a29fa47ae4329236632b38588b69b832a81fb0b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.8@sha256:468bc25e73be86790a8b0a4c02249b5be20b1013eb1de88acb5c109dfada0868` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.8@sha256:850404dea2b4a00e19efa3f455bb92f0c211f02fd74d0912fe73162eae4b64f5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.8@sha256:1a9dbc30a8c8dc2c85660c3c56224f3f841573ad8b9b583d79f37ecb286ffa60` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.8.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.7

<!-- source-commit: 2e35fc0dd29b1ab29c824a329e3ce637ab80376f version: 1.0.0-develop.7 -->
Published 2026-12-09. Archive SHA-256 `650c42b94a05abc3cd96d024dfa2da9abd7701e6d2f78a556f5f727fff335cb7`.

- Change: Name the reason when the Farmer lookup cannot be completed (#362)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2e35fc0dd29b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2e35fc0dd29b1ab29c824a329e3ce637ab80376f)
- Changes since 1.0.0-develop.6: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b99e289cfd3411fb56a0bc4d7f17c2b00b1a6c69...2e35fc0dd29b1ab29c824a329e3ce637ab80376f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.7@sha256:ab2879550c0be9768348155c5fde3c8d478cb716d115e51feebd81bbf822e5d0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.7@sha256:51530be40a25f7725a000dedd90a08cdfd16d423cc4840dd3e64167eaca962f0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.7@sha256:432f12d80ae5cbab151a3403421019ef4b14d5580b2165425c3466726027ae23` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.7@sha256:432f12d80ae5cbab151a3403421019ef4b14d5580b2165425c3466726027ae23` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.7@sha256:7ec11371576c7025a2be70901a25b781ffbd1223ca3787e71fd76c736ca18f68` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.7@sha256:bf7c0ab0e2c11cbee798c2a7e687ea51945afff8110a676f6d8e7ba5228afd10` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.7@sha256:06e27c29162d71c72204eac466be73823eaf42c49dbc2fe922ac4c5ee48a83f8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.7@sha256:5fa563768fde9d3b3e772bd9290cd0c0d7e2149e93f434369977edbf3cf3efc5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.7@sha256:497b4f51c451224a6b243c36feea68519ea398b24008a216a7d7410b3be08d59` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.7.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.6

<!-- source-commit: b99e289cfd3411fb56a0bc4d7f17c2b00b1a6c69 version: 1.0.0-develop.6 -->
Published 2026-12-09. Archive SHA-256 `af3bfd520066cdab9c049d76623886e58aa213c3750c505c05515c2b72e2818b`.

- Change: Pin oan-helm at the commit with the Farmer lookup values (#361)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b99e289cfd34](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b99e289cfd3411fb56a0bc4d7f17c2b00b1a6c69)
- Changes since 1.0.0-develop.4: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d1dbb09ae1036f7305d441cc8898563ff18cccd1...b99e289cfd3411fb56a0bc4d7f17c2b00b1a6c69

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.6@sha256:0368b8047088c1f732284488d67705927722487da2fbe8321cb329fcaee7186c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.6@sha256:1332ec5b907b0e3aea714e7f3d619053062d9c97e8fa46b01688eed6bca49c76` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.6@sha256:48e2581e192553c36a6ebdd76f248ff2f948423b7a0cd402a89d086f5197652e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.6@sha256:48e2581e192553c36a6ebdd76f248ff2f948423b7a0cd402a89d086f5197652e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.6@sha256:bca7b11878116549b272f2e64d69e000b0d3dec030375addb4fe76f4e73b243b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.6@sha256:8b190e92b4610707a77373be6d676c15163fce477c3d750cd5870b76454d002d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.6@sha256:d20b9419c752f4f3eeb98d6329a7145de5940299f508dc27e9c80bd45d42966a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.6@sha256:961cc5adde39ccd9ffdc24c19aea2f1a7138f3d30927175f0d9f64c0d31b7b26` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.6@sha256:a34554608beff596b802e200ccd3cc3f97264dac3c77a4eb6459b9a7729f9b9a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.6.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.4

<!-- source-commit: d1dbb09ae1036f7305d441cc8898563ff18cccd1 version: 1.0.0-develop.4 -->
Published 2026-12-08. Archive SHA-256 `4c017800603beb89a02bb4b85fe81a3048fa3b8ede19872c47f5e48ce1c117a9`.

- Change: Start the sample loader test clock when the tests start (#359)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d1dbb09ae103](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d1dbb09ae1036f7305d441cc8898563ff18cccd1)
- Changes since 1.0.0-develop.1: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b75acfbb2c793abe38c4436f2e6fbbd18e519285...d1dbb09ae1036f7305d441cc8898563ff18cccd1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.4@sha256:a0734134ddde1228a1030fb9c84b21db4b7d0106601dae683af32bcfc7341ea7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.4@sha256:562f81082f5963e28a7e20d4cc616a34b8c63ac7579648f4941f1a5a56963f56` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.4@sha256:772479613231832bea99a77bd019284f1695a4c6f78b043fdea8752383d90b50` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.4@sha256:772479613231832bea99a77bd019284f1695a4c6f78b043fdea8752383d90b50` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.4@sha256:ff5b363d773c61ef32630319a4a9621b4857bdf77d6091c2f3dba465c9bd606e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.4@sha256:287b111f9623a6dbed5f2cc64863a2174ab90b465d6ab5ca8143c80f81f1e3d3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.4@sha256:308f63c41caaae68758eb712013c2228eb85cee579f91ee341e6671f549ddc63` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.4@sha256:e900a9e854545ba0a8f4be9a1920ab60d936d8b10569acc1b7424bdc72c624c4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.4@sha256:95258b30993187d0c56096dfbc09e042f824a4b4f8ab0647f80647ea68e00a93` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.4.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.1

<!-- source-commit: b75acfbb2c793abe38c4436f2e6fbbd18e519285 version: 1.0.0-develop.1 -->
Published 2026-12-08. Archive SHA-256 `18ff0d7503ddd305cd6392c558bc9e0b3ad79a0f8f8d64b75d52ceeb2a52e745`.

- Change: Remove the deferred geographic approval code, seeds and tests (#353)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b75acfbb2c79](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b75acfbb2c793abe38c4436f2e6fbbd18e519285)
- Changes since 1.0.0-develop.339: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e0e9556aa29eb006d9927b8fee9859392ee0c00e...b75acfbb2c793abe38c4436f2e6fbbd18e519285

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.1@sha256:1b2e8ee1417937805d6fdfd65f93568b05dd9b20a0f30b99d15e21b7622a7429` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.1@sha256:dc39cad10add99b175a2991695ac6980cce1c3c4a38e185200b48890db93d55c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.1@sha256:0b7a98dcc140ded122623ce4f210e948c0bab628f4d06241edd0264d06ddadcb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.1@sha256:0b7a98dcc140ded122623ce4f210e948c0bab628f4d06241edd0264d06ddadcb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.1@sha256:917bf0697731419dda9388afb32cff2b2687d671460c5e535e927ad4f80b2586` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.1@sha256:d6189eb55a769a2f27fdb5a73249bfba371b767ef26895d240f4fe78aae639de` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.1@sha256:e4c4f2df5f645f83e78c55c3cb9f6a8b031ded78b6ff9e43dd606289e4023460` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.1@sha256:31bdd701f2b3df1c7138765d12febe36a2e70d4c853ee442c38aabeada3adbc7` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.1@sha256:3836d147e3a6ee2e4e7962d53acd54c0bd3b16fdf0903bcbb08812c2f3d9735b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.1.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.339

<!-- source-commit: e0e9556aa29eb006d9927b8fee9859392ee0c00e version: 1.0.0-develop.339 -->
Published 2026-12-08. Archive SHA-256 `c0fa175bbe75beae8ead7e694cc754ac1336b085b0c7b90f8961bb1298312322`.

- Change: Show a field's validation message as its sentence, not its key (#356)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e0e9556aa29e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e0e9556aa29eb006d9927b8fee9859392ee0c00e)
- Changes since 1.0.0-develop.338: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a45834a7a1b47dc39021d6001bfbea75a4fa493d...e0e9556aa29eb006d9927b8fee9859392ee0c00e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.339@sha256:79463dc7d9497db24365d224251a054b79ae9055d8b952ca9122e1f3ed32f9a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.339@sha256:8e653e732d04e85a8ef7f559505dc1ad9cf8aff543aac7200027bfbaa4a7933b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.339@sha256:f81da0dfb4aee2f3190bf12e6b2a604a1856555118e948a7873fff17ff641700` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.339@sha256:f81da0dfb4aee2f3190bf12e6b2a604a1856555118e948a7873fff17ff641700` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.339@sha256:aa68a8b771c1b16d85b8209b9282c3d56533dea78e6165a262018c0d0e59060d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.339@sha256:e37fea1707861989e21314e3ed32f6a9db158f068759c9a757e9a6025089d71a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.339@sha256:01060068f14ff1f47a90a8df6dbcd365d8cb7fecdf95435673a76888399da770` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.339@sha256:3391a031a203af2022d55dd11f49dec9b5d97006253a9ad7861eb1cc5d2cccc8` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.339@sha256:4cb2403fe76aab1bb9ec907ecb4e1809ffeab34c3adb8ae26ea1143e77108460` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.339.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.338

<!-- source-commit: a45834a7a1b47dc39021d6001bfbea75a4fa493d version: 1.0.0-develop.338 -->
Published 2026-12-08. Archive SHA-256 `41fe4d8f8e45fb24778ffb2e61303cbca576a9a5393184f28ef81119f2f2a93c`.

- Change: Let an infestation row hold several disease types (#355)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a45834a7a1b4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a45834a7a1b47dc39021d6001bfbea75a4fa493d)
- Changes since 1.0.0-develop.337: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/45e45d2443cc04977a5ac81d5eb8bcf14d6a1941...a45834a7a1b47dc39021d6001bfbea75a4fa493d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.338@sha256:76173d51d7d39da271f180befd318fc6eab1974a5dd74879200b2ff2b267225b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.338@sha256:0cfd10072fb0a1e6a02729cc8ce0e9a29839747d6bf63e2271b61717eb9c4955` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.338@sha256:96a2e9499ec27ba27e0852f352e752d654d39b56e72293f8596ad9d733ab7705` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.338@sha256:96a2e9499ec27ba27e0852f352e752d654d39b56e72293f8596ad9d733ab7705` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.338@sha256:e21936425706295d24180567db82bc1a45a77143af7589291a6d73aebb1ace1a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.338@sha256:8d519f5015d3941c97ffaa08542dc85aaa646e4d2053ba72bd1800f14eb4ad89` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.338@sha256:c50292aa2b21ad6a6f00581fd8ee9f24097edb6b7d9cbad5a0303f17ea18ed53` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.338@sha256:91019c10e3c52cb28a682c7c20a116428b812ae25818eafcfb46927ae0b6076b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.338@sha256:7c15a511e0b501d2f468fcda9a3f3f82eaa249b598c4a8851380b7da20efc117` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.338.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.337

<!-- source-commit: 45e45d2443cc04977a5ac81d5eb8bcf14d6a1941 version: 1.0.0-develop.337 -->
Published 2026-12-08. Archive SHA-256 `9040cdb9385a6d61fba45fbf2cdf1d769ab5fefbbd075b7b79b1a6d2901bc254`.

- Change: Make Farmer the master register of Crop Sown; correct the Farmer ID message (#351)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@45e45d2443cc](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/45e45d2443cc04977a5ac81d5eb8bcf14d6a1941)
- Changes since 1.0.0-develop.336: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/630905c33386480de722af703d2d0d526eb1bb72...45e45d2443cc04977a5ac81d5eb8bcf14d6a1941

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.337@sha256:902607f59d391046015e85b0b10b6f5bba50f2b823858394b61aefbddcbf5238` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.337@sha256:87b187ed6e8b022de11d2156d8d2ccb997dce49ea7ae3bd1a6ca3cbd25517bcf` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.337@sha256:d7ed9fae5ae45922abb5886af785abaddc16f27af02f36b5574b0a85a8e2f6ad` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.337@sha256:d7ed9fae5ae45922abb5886af785abaddc16f27af02f36b5574b0a85a8e2f6ad` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.337@sha256:30f638b82d91709092f9e50c2d61b4708c34c1c15bc6bef4edbe1791fb9a8d30` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.337@sha256:725960c9d582b376b52f59c0d6252de3375a2146fa2684b5094422a5d41e356c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.337@sha256:955dc2ca60ec658f015471dd28ac5f2b5377eb12c38680f904df54ba82616ac3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.337@sha256:6f1a7f87de96ad74b093171198a33922785ae102673e9feebaae7cbf604f9655` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.337@sha256:598ec4b073f262f1be0a844ec225bd280210f301ea37542201668a0309a0888e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.337.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.336

<!-- source-commit: 630905c33386480de722af703d2d0d526eb1bb72 version: 1.0.0-develop.336 -->
Published 2026-12-08. Archive SHA-256 `af5bc4760859f74f3f5af4d3f1cf728362803ff454120c1f78d6a3899b7fa8f1`.

- Change: Name two forage crops as the Gen1 pack does, and pin the merged openg2p-data (#349)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@630905c33386](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/630905c33386480de722af703d2d0d526eb1bb72)
- Changes since 1.0.0-develop.332: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b418244ba51daafbcfed97962b8b9225a0b347c6...630905c33386480de722af703d2d0d526eb1bb72

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.336@sha256:8b1e061e3cc743412b1fdc2163bb5cc336f84a3b0eac595f03472136cf040381` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.336@sha256:92428f167ce436cc8868b3e0d984aee174752fa7346ffc99e015eb079016c535` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.336@sha256:d9a3991515993453b1c7f03f730a9c4803659109c614712a9a77700bf7c416b3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.336@sha256:d9a3991515993453b1c7f03f730a9c4803659109c614712a9a77700bf7c416b3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.336@sha256:b3eeb912767e1a04b7b33c408bf822710df0b0df8b4d4cdd75e87e86cb647ab2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.336@sha256:e371ee3554282fe76225e5ac6b4b59edb30e2397dbfe7be6aad3bf83c5ea0f42` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.336@sha256:052280cc5aec5ea80d623a4c881728f04ceee7c2a8288e9c7f1bb5c2e568a189` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.336@sha256:d13dc36d04f59d123a39b699a3b48c2ab0d69abfd344c918f2b038ec02fa131a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.336@sha256:7bc78d11ce6794fc40e3ea4af2ec819ef5104e22264ff4fa2707eee04d19ec30` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.336.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.332

<!-- source-commit: b418244ba51daafbcfed97962b8b9225a0b347c6 version: 1.0.0-develop.332 -->
Published 2026-12-07. Archive SHA-256 `192c4d054c9202029b877ed2e458344af68af336ed1632c9a2211e8a722c88f9`.

- Change: iFarm datashare consumer: image, Jenkins build and k8s manifests (#331)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b418244ba51d](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b418244ba51daafbcfed97962b8b9225a0b347c6)
- Changes since 1.0.0-develop.331: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/82e62018f8519f9c5d8b595ebbabe988a9534b59...b418244ba51daafbcfed97962b8b9225a0b347c6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.332@sha256:054059e5683e1da5492a76b84bd5cb37dd0a26f9518738cdf803729cc4685dd3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.332@sha256:88f20b2b4da7736ba0b188a27cf81a05403dcbf50ca137d5b9d7de24d0bf5cfa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.332@sha256:634b952abdf634619c6a6e7071f28caf6134fb966b71ef456bfcb739efd25640` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.332@sha256:634b952abdf634619c6a6e7071f28caf6134fb966b71ef456bfcb739efd25640` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.332@sha256:350d87b718cee6338dd89ccc83c7b396b462a57eab4e620d5d55a3147ce8fdd2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.332@sha256:ab8f3734fda2df41ff3478047267136c644a1f7853e21c3659a3002b3d60de2a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.332@sha256:48c66d07e576393fd135c132592ee2dfa3f6e33668ede2768820ea03497a8a8d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.332@sha256:5f098dcd849de8551e1eb7caff1bdd3b50a848af2d470a77a75f65b2b9c10937` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.332@sha256:7978eeedfb2f96ae1d83a4b344557e8eb804b16dfc531e7ddac2286583b61e6b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.332.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.331

<!-- source-commit: 82e62018f8519f9c5d8b595ebbabe988a9534b59 version: 1.0.0-develop.331 -->
Published 2026-12-06. Archive SHA-256 `8cec3b5bd71de7b8792b23fa2c3e0a5806f5a2faeae1ece6a9cf7c7c434ca1f8`.

- Change: Merge pull request #346 from asmitonweb/fix/farmer-id-conflict-message
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@82e62018f851](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/82e62018f8519f9c5d8b595ebbabe988a9534b59)
- Changes since 1.0.0-develop.330: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b971a6bcb2a5f0248da870d15b359208ab43b7a2...82e62018f8519f9c5d8b595ebbabe988a9534b59

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.331@sha256:6a852f657db6f1fda725505e268f093d79480bbad43a45c848f5f118138d662a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.331@sha256:56238061c41a6058b5d4a5931f8f579393de74616700876bf395c298a5d39b5f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.331@sha256:604a684e64bdae663133045d2ea6d587fdd3ea172c9a957f4cbdfa366cb4d407` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.331@sha256:604a684e64bdae663133045d2ea6d587fdd3ea172c9a957f4cbdfa366cb4d407` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.331@sha256:2505fd5d2080e760131b5ae0c156b546dc38d50dc972ca87ee526a1207e7d55a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.331@sha256:bea2f7b734b15002f1e1c262fb87864ac3197684d341f00daaf725703e03c49d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.331@sha256:66eae18bf4547645eaf1f411db93f33a01d2407d579c5ac8bb47ddd7764b91e0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.331@sha256:af41f1f9fb63f63eb6b52fe537c1d6fa4759979a901faf013a5f547fd74f23b7` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.331@sha256:bf1be45890096e43a38ac890873b7f30abcd409d98b243870c97841cecb6995a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.331.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.330

<!-- source-commit: b971a6bcb2a5f0248da870d15b359208ab43b7a2 version: 1.0.0-develop.330 -->
Published 2026-12-06. Archive SHA-256 `40d3126d107fe4ef57dcd30642b7a6567d1cdeb34c519e4a93bd40a82a4aa82c`.

- Change: Merge pull request #345 from asmitonweb/consent-fan-only
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b971a6bcb2a5](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b971a6bcb2a5f0248da870d15b359208ab43b7a2)
- Changes since 1.0.0-develop.329: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7035717da41f753a20df4450729ef730f79a24e5...b971a6bcb2a5f0248da870d15b359208ab43b7a2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.330@sha256:e15b3499799687f9171cf0676ab75eb6b807cc7064964f80d5b5d9bcd7a3fe98` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.330@sha256:415f3036fdfd06afb1daa18c981b1be46f3c0b88962e594326125251f1419be2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.330@sha256:030793b73410069485fb290d55e496a4d768903f7b7869db4eba9669e27650ef` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.330@sha256:030793b73410069485fb290d55e496a4d768903f7b7869db4eba9669e27650ef` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.330@sha256:22c2e33fd232c8ef4db1d17604dc66cf2181bc66fd886e80717c3c10d60718ef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.330@sha256:f762da76fc52426e562d1c86fbc7874c37ef14f759e0551d5b5333d6d6a1bcc9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.330@sha256:96598ea854b9d9f21beb626114fc3f99a23d696b00b7e415802924103f02ba34` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.330@sha256:65c6fedc5df85199fa2da00bdf13363685a127f08a5b38e62523f27e9b160b30` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.330@sha256:340a5bc46865fbdd42cff2fa239ae6467268170ae5ffebd7388cb88b0d0291ed` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.330.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.329

<!-- source-commit: 7035717da41f753a20df4450729ef730f79a24e5 version: 1.0.0-develop.329 -->
Published 2026-12-06. Archive SHA-256 `70fab507914c57da12efc95729eb46495c704ce8cee516053b0df12a23efd30e`.

- Change: Merge pull request #344 from asmitonweb/dashboard-master-data-values
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7035717da41f](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7035717da41f753a20df4450729ef730f79a24e5)
- Changes since 1.0.0-develop.328: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ec30264381179ae807f9e138deae03b063568549...7035717da41f753a20df4450729ef730f79a24e5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.329@sha256:a052abf63419dfa7b6c7a5848891311ef4ece2c29fc7ce1ce2d1981c9edead7d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.329@sha256:b5deec5b9a55eeaffc16ac401f9a474571db983983389999d9b2999f1c3ede42` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.329@sha256:8b4e702acb7980337bcc6ce5b28d80ecc7571348f0b71fdbf4a62736cf3b026b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.329@sha256:8b4e702acb7980337bcc6ce5b28d80ecc7571348f0b71fdbf4a62736cf3b026b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.329@sha256:87b7c4d6c4f3235d2040ca8ffc80462f9e5a2aeb4fd4a3d428fe8cce70a0578b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.329@sha256:5a74547ae89e46ea7a5baa61e6321208003b90945c6dd2493223a58138fee4a1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.329@sha256:3118ba96b35f099b7618373f732e734c86674a6eba84a2c92aaa91405f87a2ab` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.329@sha256:a8fabc27abbf7d5b51251b452a4d916bd0890fdecf4866157d5f63a10d0e4ff8` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.329@sha256:45aa8f87ea6f272bc7bce9b11c698a8d443bce1cf679d4c407a913b49f68d02e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.329.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.328

<!-- source-commit: ec30264381179ae807f9e138deae03b063568549 version: 1.0.0-develop.328 -->
Published 2026-12-06. Archive SHA-256 `1acf9e097871570a05fcf9edb70951411914c41c477815fb376de100736b2329`.

- Change: Merge pull request #342 from asmitonweb/fix/messages-ethiopian-dates
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ec3026438117](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ec30264381179ae807f9e138deae03b063568549)
- Changes since 1.0.0-develop.327: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a15b667ab2d0675a29ea037678252b6ea75adf80...ec30264381179ae807f9e138deae03b063568549

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.328@sha256:823e98d7240839553047cef657332a05ec058e318835153f9ed1a44e4dbc6a45` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.328@sha256:8cea5b4baa684df6a4e0884478879046e9f5d9af1420ead3c23406ef8136e0e6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.328@sha256:a81ab06582b318888356a4b68c0fbebdec81e5e37300daa3f47adb2bea220ae0` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.328@sha256:a81ab06582b318888356a4b68c0fbebdec81e5e37300daa3f47adb2bea220ae0` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.328@sha256:20836a1f6ac3e98e0ab4b9c16e33bfb7b5f550e9503684be213727549df10ee5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.328@sha256:526bdc5b9cf158a2dd1715d11ad6ad980594243b18bd96837e34c322d7714244` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.328@sha256:3c18904bb1f085d878db6f7658d657b7d257accf90a8f6d7fbd56de15d5c5f51` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.328@sha256:8ea3253792dbc23bdc0c4a0c216d7753c4ae3aaf098c794d9721354b2634500c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.328@sha256:d1ddc41719b74d3419a0a315000cdf9749009d64190af6e908aff6b64fb12b0b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.328.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.327

<!-- source-commit: a15b667ab2d0675a29ea037678252b6ea75adf80 version: 1.0.0-develop.327 -->
Published 2026-12-06. Archive SHA-256 `31a30a1063ffdaa773ce1c1a564a547c5cf6f6e303ca716a2ee40ee750cedeb1`.

- Change: Merge pull request #339 from asmitonweb/docs/delivery-standard
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a15b667ab2d0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a15b667ab2d0675a29ea037678252b6ea75adf80)
- Changes since 1.0.0-develop.323: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/62b278a6887a3d304113ad1755da22e861092082...a15b667ab2d0675a29ea037678252b6ea75adf80

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.327@sha256:cff0f8d00dfad503d974260b1bb06f2de739389a73f21dd182ab08455db2b493` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.327@sha256:436278c0f7dec7dd32f4080106f12b799451b952416b62e955b691cc138d84f5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.327@sha256:8f392b63aa9a733351d134a08ad49c8868697db0e41c67e733ad7478d33f70e1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.327@sha256:8f392b63aa9a733351d134a08ad49c8868697db0e41c67e733ad7478d33f70e1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.327@sha256:428a08aee2e8ab9a7156652c492d5dc9c41b934dc647219d36db695a392640e7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.327@sha256:ca909f0f352084fb96853e577260e4c715adb8228a15fc5aaf8e8a978e122087` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.327@sha256:c384e5b8721daf842508ed6523b5186bc5e65792e21cdb9ab57b329ae306e0ce` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.327@sha256:3a5793ac323417e0fab5865d0a4a747fe35aa18d7128c1af90dca058ccac528a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.327@sha256:f8699a73b286ceb51114b7474fa1a0d3dd5a0a4b47bb6fb6870559f2a78e0122` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.327.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.323

<!-- source-commit: 62b278a6887a3d304113ad1755da22e861092082 version: 1.0.0-develop.323 -->
Published 2026-12-04. Archive SHA-256 `e7c5ceb4b99d4ae679a07cc6bc3107331a32692616c55fd1ade0ccd31d8127a7`.

- Change: Return to the Crop Sown Registry when an intake form is cancelled (#332)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@62b278a6887a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/62b278a6887a3d304113ad1755da22e861092082)
- Changes since 1.0.0-develop.322: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/db7063adc396382884e2111c393d287b0d9b9c5d...62b278a6887a3d304113ad1755da22e861092082

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.323@sha256:76ded6ca182f9c0625cfd694b6a3a58335d429ef7ab535cf867fe6f4b13976d2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.323@sha256:63fc04075fe90869358410880cf4caa1b9a4d46e1d0889f119bfd38653690503` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.323@sha256:4ebcbe5cd3035ddaf5f5660c2b7aefbb4dd5140327233d522533a5576bdbc220` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.323@sha256:4ebcbe5cd3035ddaf5f5660c2b7aefbb4dd5140327233d522533a5576bdbc220` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.323@sha256:4426ab7f352a4fecd657149dc652845a398c7cc6e06d7515d817f792b1198ac1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.323@sha256:e0da4cb4b625fc62ece36c48482cc2052b5f5130683b0298614d316ae71f785b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.323@sha256:f9007ecee5e4d374403ae2754c528181db4c3b024ecb6f83acc008f90ea6591c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.323@sha256:640bd3141b0400e1cede03625f40d62c0e74870ae43336d74b2867e81da306b4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.323@sha256:20efee3f12c113b5926e18fe7d7948e3f2d19603760cfd1da17b8ef9bbe72b49` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.323.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.322

<!-- source-commit: db7063adc396382884e2111c393d287b0d9b9c5d version: 1.0.0-develop.322 -->
Published 2026-12-04. Archive SHA-256 `16cde138ee4155f900b8cafe1d34a3bdb3dc4cc9396aaa844c33f6878bb84bd5`.

- Change: Merge pull request #325 from Amen-Zelealem/feat/ifarm-datashare-sync
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@db7063adc396](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/db7063adc396382884e2111c393d287b0d9b9c5d)
- Changes since 1.0.0-develop.321: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/df6a1b71a850045fdd4e4d2bb1f74c1d3bf0aba7...db7063adc396382884e2111c393d287b0d9b9c5d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.322@sha256:93d418b32b69f479a0f3b549964ca7a7d7b4d5256afc5e9f10ec6802f640669b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.322@sha256:b565ba37a34b126bde2272a8e1778074acdf9be2baa7a680ccdb6fab232b54d8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.322@sha256:5bc41809ebc6d403b494ef7496c97ee5eb39f01f73e65b8030344c57286f9abf` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.322@sha256:5bc41809ebc6d403b494ef7496c97ee5eb39f01f73e65b8030344c57286f9abf` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.322@sha256:4c9edd026dc3518b2d69248f471c4cca21eb8d8a32ebca62d2a3b3e8aaaf3582` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.322@sha256:8510f4f2cab58dc1bfc7a5abc5e5aadcd081338547cd8d58730b12fcd4d96339` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.322@sha256:ce4f74e5aefe44231bdb595b125fbe03e3dc46f836ca893378b18f696146920f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.322@sha256:a7969e4b0267cc023b5a0ca4c73a19d0c49526c7bd9168ba452d807602f52079` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.322@sha256:d8f4300f860c0202e717b352499f7f98d07e389035981df0638ce542ade5a010` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.322.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.321

<!-- source-commit: df6a1b71a850045fdd4e4d2bb1f74c1d3bf0aba7 version: 1.0.0-develop.321 -->
Published 2026-12-02. Archive SHA-256 `1bc346708b117fe60008d28dc6de7dcf6b1c624ba05d5c65ef5d8abf5c3b206d`.

- Change: Pin New Dev Crop to the central overlay with 10-digit farmer IDs (#328)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@df6a1b71a850](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/df6a1b71a850045fdd4e4d2bb1f74c1d3bf0aba7)
- Changes since 1.0.0-develop.320: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9c52d89c545d8b57eda80803197abb42b1d0be3e...df6a1b71a850045fdd4e4d2bb1f74c1d3bf0aba7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.321@sha256:f370c22806030c58467a3beed17af55ab958c8e2aa9cd1f0d73b42f4724eded5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.321@sha256:4814b6f88042d87f27ac0f842d42c71865c22d57ad86b1ea379ac972e0c0c9a5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.321@sha256:41c6bb43db677d2fad98ec805b89064692a27de3a432e6841371ed5d8846021e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.321@sha256:41c6bb43db677d2fad98ec805b89064692a27de3a432e6841371ed5d8846021e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.321@sha256:8fed0bea99da6d756093b7200170a5abc6bb8e8ddf82f327cdc543434d1d5755` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.321@sha256:cc2c24e378f98eeb4ee82495d552e68c0603bd0b541eab5c2a980a2511f33b86` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.321@sha256:7d317455210e2efe7cb9329a7ad1480850d84a553524d809b30f5a247442d8b3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.321@sha256:f06ca56bedfe11c2963ea17a53ff892c06f5a1f7f485cf628a7d04bd5cd93836` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.321@sha256:4348400a90a116a435e7efc1f4fc8ed9db9773dd430f2ac333d5efb8a17b85f6` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.321.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.320

<!-- source-commit: 9c52d89c545d8b57eda80803197abb42b1d0be3e version: 1.0.0-develop.320 -->
Published 2026-12-02. Archive SHA-256 `96518bb1004122d44ab6240a51c9d79027a0ac53f5852e196c17f587f6ffd094`.

- Change: fix(crop): flag a record whose Farmer link does not match its Farmer (#327)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9c52d89c545d](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9c52d89c545d8b57eda80803197abb42b1d0be3e)
- Changes since 1.0.0-develop.319: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/cdc19a483638c3a382ab46449df86ce47362e486...9c52d89c545d8b57eda80803197abb42b1d0be3e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.320@sha256:096dbb590c2fb88616dd1620501e8b34f47f1075c87a3f5a8d9f6feb15b4e970` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.320@sha256:f66943602203ca04bd20a873b8633364141b3f92013bcd80084243c6b47bdf8e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.320@sha256:c308e0d207c45fa492ca1e8aaf1eb5b189602a77b4a4c6778eb010a911578490` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.320@sha256:c308e0d207c45fa492ca1e8aaf1eb5b189602a77b4a4c6778eb010a911578490` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.320@sha256:2629f82351b568bd32e99faa3e8b35bcdf91018d3c1bee919b7ae303c9bc45fd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.320@sha256:7495379e04e76a3416395da7492ec0bb165bde6822b1d50b0cc42d442b66cbce` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.320@sha256:62e29095a4be4be6336b52f380bcd5a263612a079d6c09418fe243ce19ee2648` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.320@sha256:ad9e1f8617a6e2da7b91783a6f00aaf7bf832081700391e1a7b90de0a3ae491d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.320@sha256:e818f3fc0ae4f5fa3714c1b4921c27dddd1371ac3ef01bc63c42935bd3f4d86b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.320.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.319

<!-- source-commit: cdc19a483638c3a382ab46449df86ce47362e486 version: 1.0.0-develop.319 -->
Published 2026-12-02. Archive SHA-256 `c985449213b982aedb2494dd4cb9010727e38af18ef72227c6dcfc9e33f1ea44`.

- Change: G2R-660: Accept 10-digit Farmer IDs in Cropsown (#326)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@cdc19a483638](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/cdc19a483638c3a382ab46449df86ce47362e486)
- Changes since 1.0.0-develop.318: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7d76093ac4e255f69535cdba9a1d5df18d1ff7eb...cdc19a483638c3a382ab46449df86ce47362e486

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.319@sha256:b821aea0677d9082da55ad410a0df9e877815c5ce7dee7f7b1683a041fa3b308` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.319@sha256:38ba55ea99578a7a07be0ef763a3d9a15f2f1d36f1241991df1bdc95d90ff6cc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.319@sha256:487c685f20461e83505b4c27305c55927b0f9285a65b1cb13c43b06628a8b036` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.319@sha256:487c685f20461e83505b4c27305c55927b0f9285a65b1cb13c43b06628a8b036` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.319@sha256:938a49168acfabd71a03d419877946ebc47e9f4f2b757561f494ffae591bea71` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.319@sha256:71ebf894bd9b26a0cfaba93b52da661f72f9b3fb218e7eb85316a3d2dc556079` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.319@sha256:2e1ece895ea37bd924ab0cad4313a39ec9a53a010c554c0f2686e63ca1f1caa0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.319@sha256:2180ce469042f99870cb8bf5d8f07bef8b4fe25dfb6957d020af9a95ff5d7c17` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.319@sha256:1d0571d48798b4553c5d7558440ebc9abd1589b6eff0db74ea0cfe256a89130e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.319.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.318

<!-- source-commit: 7d76093ac4e255f69535cdba9a1d5df18d1ff7eb version: 1.0.0-develop.318 -->
Published 2026-11-30. Archive SHA-256 `511462cf89e58b5403d36d16296cbf9bd945ef2dc6accbda9dbcd383f82f3c9c`.

- Change: New Dev Crop sown dashboard: sample approvers get Dashboard Viewer (dashboard pin at oan-helm 18f5bca) (#315)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7d76093ac4e2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7d76093ac4e255f69535cdba9a1d5df18d1ff7eb)
- Changes since 1.0.0-develop.317: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209...7d76093ac4e255f69535cdba9a1d5df18d1ff7eb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.318@sha256:29ec03f073797de1ce59c0f26decd665f030346e1859846331162d4fdc2c2eb5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.318@sha256:d4efda91851e34ea756e15d7fab0a017d314df9ffd0d0c4c1c84d635a358d87e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.318@sha256:6fa122674e5ba545864496604b6981253ada819ae7aee7bcd9d348b8761df11f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.318@sha256:6fa122674e5ba545864496604b6981253ada819ae7aee7bcd9d348b8761df11f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.318@sha256:15aca2e2d68224857648d5bbfe8eeecd4f104bf6415ea51a884195ad0cc2e76c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.318@sha256:8f39a79157424f21047bc4f84b39aa0a48a00e31de9d1052289a6d72633e8655` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.318@sha256:703b70b09d57df6119013ad45a55c0f10e9cf2b52c88376c277ebda5cacea35a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.318@sha256:c63750fe089a2a453db371711c7e1b30584165bdebc6a4112e802679b5f1a0bb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.318@sha256:f8213156c354e567829b4ff7b1aa324869bc5fef6966fb514f7ca6a2f043717c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.318.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.317

<!-- source-commit: 8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209 version: 1.0.0-develop.317 -->
Published 2026-11-26. Archive SHA-256 `ea2f07b2e4e6caea8fd89942fd2e8d935820080c3ca4ad3427ed60d63cb8643f`.

- Change: Merge pull request #322 from rithikharavi-ai/develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8e3bb0e45ea6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209)
- Changes since 1.0.0-develop.316: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ea1fcb7c2a4e2badb92610aba9b7f71c9c0c6c73...8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.317@sha256:2e835fb5497398c4c7208ad6beecafd9db0b60a8806f15737b8ee44338391802` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.317@sha256:1aeaf91fc19c98a0b41286a64e81552cba1f138f390c1a4f37b418cf8090da24` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.317@sha256:86e7d0b622e774abf93c98949ea283848004e5e901457816561886c2924e7d1c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.317@sha256:86e7d0b622e774abf93c98949ea283848004e5e901457816561886c2924e7d1c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.317@sha256:7ed15c78e35e0c6ea5cba5dfcfd51a4d478f9c2ef5b8300fdb6384e4cb892b02` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.317@sha256:0a5a7f4f3c0c79ad2fb8bdf45a313db7d0128ed2c072e71ece6e41f4fbf3d1e3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.317@sha256:1c846d32b411b697b2e0a302f0746de5388f59157a0e2c65ed9fe6ba9a745a16` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.317@sha256:b75b918ccde482707998f15dfb20f032a891ca73f46a440158cbcc3523397781` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.317@sha256:2c9a08870a3efb5e8ddcaae5e50676d149c03f758de3c9f1579de6410e3383d0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.317.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.316

<!-- source-commit: ea1fcb7c2a4e2badb92610aba9b7f71c9c0c6c73 version: 1.0.0-develop.316 -->
Published 2026-11-25. Archive SHA-256 `b8c68d9b6be76608a71f963217cd685f22a263f225ccc34c955278dbee041579`.

- Change: docs(crop): deployment (#321)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ea1fcb7c2a4e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ea1fcb7c2a4e2badb92610aba9b7f71c9c0c6c73)
- Changes since 1.0.0-develop.315: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/188366fcf4d7b946b2faf1f002e3805e6049db8f...ea1fcb7c2a4e2badb92610aba9b7f71c9c0c6c73

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.316@sha256:e0fdea893971c1917409a58d496c63d6d0366dca95c71c99889878d0544ed423` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.316@sha256:24574caa3da2916e2a5574d894abc4fa8099c89c6e6446c08cf45d9d720a63d7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.316@sha256:31076531325cce0c03a5e8431eb656a426a2670d289ad57d315960af954151fc` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.316@sha256:31076531325cce0c03a5e8431eb656a426a2670d289ad57d315960af954151fc` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.316@sha256:01ba4eb8037ad8eb18c3bfec3c238b6995904ade2ebb29bd95491e5dd20adeaa` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.316@sha256:3aa23e6815ddc1d07a78265e7a4ce0672c28ab5417a6b83c7d1ab5ec25bd8f9d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.316@sha256:4731589b0e01fce406003e51d6a5eaea2260d86cb9f20669b3434e74f58660fc` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.316@sha256:ea2d72c5b5f59b11e391d7ed940bf0f8a9142bbd7007a3b6c8b2c4fda7486431` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.316@sha256:825b3717d988061b8c288b4124c02d7d980efbf14b134eb04e21e731d2c8b3d1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.316.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.315

<!-- source-commit: 188366fcf4d7b946b2faf1f002e3805e6049db8f version: 1.0.0-develop.315 -->
Published 2026-11-25. Archive SHA-256 `b089527fd56d55c73c10cdd2f214013e6714f3962c4d8d288f1595f839d69fd5`.

- Change: ci(crop): ruff lint and pytest coverage in validate.sh; ci/README.md (#320)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@188366fcf4d7](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/188366fcf4d7b946b2faf1f002e3805e6049db8f)
- Changes since 1.0.0-develop.314: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/0c6026713a70da22f8695c50a78842610b1ed3cd...188366fcf4d7b946b2faf1f002e3805e6049db8f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.315@sha256:a0c8b2ae47cbce342ef414259583f50cf36d4183b87958130de01c6450bc92dc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.315@sha256:06bbbb322dc91a9aea3216f5fcf326c0e46e8d73a26b6fceefca5100ff392b95` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.315@sha256:1aef9a9dfc3efab61d60fd568d4df1e9c01c8a5c962139e6a8b1bc7a39f2bf5d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.315@sha256:1aef9a9dfc3efab61d60fd568d4df1e9c01c8a5c962139e6a8b1bc7a39f2bf5d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.315@sha256:07c32c20ac2941f3287e3633536058f27ca396c8abfc2fa91522968a6dca2869` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.315@sha256:b788eeb7129d1dfa1952955246bdd581d418d963a5aa3e46e04d00b6c9ac3887` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.315@sha256:96e97c787002c5bfb7032b62b79e1e9e607cb6f91554f804b55887c68f6bc756` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.315@sha256:20ec6efdc53e1d55e8179343a68af63ed1f287ec09dba3f7acec31e4b7689b4c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.315@sha256:78502c0ea179238ae6aba365670559d3a65b9245610c6c3ebc2ba940bac9fac3` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.315.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.314

<!-- source-commit: 0c6026713a70da22f8695c50a78842610b1ed3cd version: 1.0.0-develop.314 -->
Published 2026-11-25. Archive SHA-256 `de70bc83cc64ce786aad461d6236d95fbf06dbbc1bc90243b325d3d23be07292`.

- Change: Bringing the Crop registry's CI and tests up to the production standard, and five new guard tests (#319)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@0c6026713a70](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/0c6026713a70da22f8695c50a78842610b1ed3cd)
- Changes since 1.0.0-develop.313: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/16df3a1621324b028a2e528fb8390961e09267ed...0c6026713a70da22f8695c50a78842610b1ed3cd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.314@sha256:7668c2dc4465e95a20415415a9331693a932950566f427048288ef3bf394cad6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.314@sha256:d590bc387c4df144b8f9563b805fde90ea8d991b5325f9184bbc00d8a208b7fa` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.314@sha256:560a1e4e7241f9445fb47d21a82964cadce2c75aed672ff9977c7c782a43796d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.314@sha256:560a1e4e7241f9445fb47d21a82964cadce2c75aed672ff9977c7c782a43796d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.314@sha256:492ef9759ff0694d395986b3deb67e494cbfd563f9aa940784f6223b221bc3ce` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.314@sha256:5430c132feb8255d603fdcc4d093bd9de78734ba99918daa701c9ecdcf4eaabd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.314@sha256:8df3e624d2b8d2f0e0c72602c44ff06c0416886b78a9bccdb7ca6aa91df3b2ec` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.314@sha256:cfc9feba02fdb05e40c0ae4f149741f369b9f3f737a4da31d8b5178b9062ffba` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.314@sha256:b22a65e58cec62c558fa19006a777c8c8e2d382695a7d7a1cd950b7ab78b832d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.314.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.313

<!-- source-commit: 16df3a1621324b028a2e528fb8390961e09267ed version: 1.0.0-develop.313 -->
Published 2026-11-25. Archive SHA-256 `ac07233bc9da0d75d54d00eb90e852c063370011de8aea3ce016e0755d2e8205`.

- Change: Crop Sown: Land ID plain text, future Sowing and Observation dates, ODK 2026.11.20.2 (#317)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@16df3a162132](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/16df3a1621324b028a2e528fb8390961e09267ed)
- Changes since 1.0.0-develop.312: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b81218bf31356dd1135d642934cabd692d9426a9...16df3a1621324b028a2e528fb8390961e09267ed

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.313@sha256:e92f6f4eab5db6a2e33c53f9f2a5d1534cede66e1692c2ce92f282f2d7839561` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.313@sha256:3a8f661487024a6839338b567f07262413a5bd9abe5dec25a187995f3c887953` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.313@sha256:fa2466730b959aef3831f55a8e0c232da4f605e717dcdd7ce1db89f5357d164c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.313@sha256:fa2466730b959aef3831f55a8e0c232da4f605e717dcdd7ce1db89f5357d164c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.313@sha256:bd8cbafb869207ab36f745ebc9ef5b87a2af06860c20e455b822f47f8725fea5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.313@sha256:6b5f9a456a7f80828639d6316750782094261c59af4c863954a64ca6c804eabb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.313@sha256:bfce5d65007323f396f800d72f29bd4ac1d5e6ccd50dc976e8834ca4aa71850f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.313@sha256:9f9f638b38e22adf5ebe4959c8d3c3f55ad398268211a85d29a275f46d98e806` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.313@sha256:1a6b8012e5c8088bca812e94ea145bbb26de5a51cdc87a81ec8cd5161c06bfa1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.313.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.312

<!-- source-commit: b81218bf31356dd1135d642934cabd692d9426a9 version: 1.0.0-develop.312 -->
Published 2026-11-24. Archive SHA-256 `493b20e11cde896ba2fda4813b67e4c01fd5bd37f5b7a91d33e3c936e768e15c`.

- Change: Bring the crop registry's CI to the Farmer standard, CI now runs every test (#318)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b81218bf3135](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b81218bf31356dd1135d642934cabd692d9426a9)
- Changes since 1.0.0-develop.311: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d1083caba15a0286cd2cc2577b336c2e5b121400...b81218bf31356dd1135d642934cabd692d9426a9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.312@sha256:f57e3aa85fcec29e6ab4d80f4b24e8d63c28690535455f761e6086a9875e3774` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.312@sha256:8e8bc637948b7e40ea812aca4d030a08142160db3fd6e565b4f5a417b3d59284` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.312@sha256:2e7a7cec127dcf183507bf2a12b4d7b41889a5bea2a8ef338375ccf7952267c7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.312@sha256:2e7a7cec127dcf183507bf2a12b4d7b41889a5bea2a8ef338375ccf7952267c7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.312@sha256:03223abb3c48688d5b6d565226f0423739a350261557a8775e36d94435f71b4b` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.312@sha256:c16158d273e5d15242741c2abb17501683dd53ccc2ec979f017927921201d8a8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.312@sha256:3ecd8576cd08bf15e35e9ec25f942cc7360513e1a3b6642b2297bb5c282e10a1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.312@sha256:79b4de543f46848877a4cf0abcc1b5c01772ea6593ab25211f554f3967cefd01` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.312@sha256:ee637fe8ba51e42ca81b46ba5c3095d17c9dd2afc0a10aafb2afa7aeba87433a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.312.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.311

<!-- source-commit: d1083caba15a0286cd2cc2577b336c2e5b121400 version: 1.0.0-develop.311 -->
Published 2026-11-20. Archive SHA-256 `e93c53bf564eaa91c016ab49c289aac20311d3c0f25f0f155e8d446739bcde46`.

- Change: fix(deploy): sign object links for the Garage host on New Dev (#316)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d1083caba15a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d1083caba15a0286cd2cc2577b336c2e5b121400)
- Changes since 1.0.0-develop.310: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/17d10e2c6e25fb3a22d9cfa2754a5789ec36af6f...d1083caba15a0286cd2cc2577b336c2e5b121400

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.311@sha256:a5378fd7c1c55c4035f380ead5ced040fdb9e09098b9df41b75641cc12f8dc6b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.311@sha256:cc1e80cf1fedbcc96ef3e433192064e37508623bb5d1061a211e8845cbbc3e88` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.311@sha256:93a91542eecf5605823e18c9b4b4f565099582276e79ed9b7745e30265e8860c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.311@sha256:93a91542eecf5605823e18c9b4b4f565099582276e79ed9b7745e30265e8860c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.311@sha256:1d24580e23f29c34d7a58417ffd5b26513e1fc5ded4a71adc1aeb1eea98b63a2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.311@sha256:6f8b14c151e754c302530d12f2fd1104dcbbaef948c89e9ec1fc6ae51f582bc2` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.311@sha256:11af830206379c7a5553b683f4d129c57f7341a3c16304f3087e98763e174ef0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.311@sha256:98c778a08ddf5457b91940e0e9f4e57c1256e6cdeaa4ab7fd94ec947042d954b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.311@sha256:5a95a06df67d9da7b4680b766ff9ce77f1944314578a6c243867b7db668b58f5` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.311.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.310

<!-- source-commit: 17d10e2c6e25fb3a22d9cfa2754a5789ec36af6f version: 1.0.0-develop.310 -->
Published 2026-11-20. Archive SHA-256 `d0745019f3a1ea6a57e5a51f6aef17ef912a32c5cbeca87bc666ab506efaf5b6`.

- Change: Multi-select lists say how many items are chosen, not SelectedCount (#314)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@17d10e2c6e25](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/17d10e2c6e25fb3a22d9cfa2754a5789ec36af6f)
- Changes since 1.0.0-develop.309: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e3e0908c809b766e6f1facf836db9eb330513f2f...17d10e2c6e25fb3a22d9cfa2754a5789ec36af6f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.310@sha256:80c0ec5b2d59966897473b7d23b4739232feab3ab9ac6cee525c61dc676319a0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.310@sha256:75efb8b60a632eda068e752b6669c1824154d34dba8a82674851018dbc05171d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.310@sha256:70df324b510021226516feb4ef63196c188231248be6de5be0ed74cd959218be` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.310@sha256:70df324b510021226516feb4ef63196c188231248be6de5be0ed74cd959218be` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.310@sha256:dc459f6939cae64a6adcd6853cca8e94515d62580204af17993ef50c106cbb1a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.310@sha256:a137685eda3f301f69646736b73c1dfe195b2d97fb31cbe8ab72c07542b89b97` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.310@sha256:91b03c0cab5dce6ab6276ecec9c89b89b5198b998cb34b6d270134f7cabd8de5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.310@sha256:d4d6b34f724aee2e07c9237c89739bd7f03ea6578eaf0c447bfd74be986380d9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.310@sha256:9628fb15c44077c5a0157b175e1ec030f15cfa94bfd64ef6d692cd7de6361ca9` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.310.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.309

<!-- source-commit: e3e0908c809b766e6f1facf836db9eb330513f2f version: 1.0.0-develop.309 -->
Published 2026-11-20. Archive SHA-256 `d178f8b6321fcf0a7a364d6ee135357d2a2bfbe5c0526065a099e5d3de127cae`.

- Change: Crop sown: decimal fields keep their decimals (0.5 ha is no longer saved as 1) (#313)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e3e0908c809b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e3e0908c809b766e6f1facf836db9eb330513f2f)
- Changes since 1.0.0-develop.308: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/25285742bd35aa8b143efa8b88ec622da3e803ac...e3e0908c809b766e6f1facf836db9eb330513f2f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.309@sha256:a8575a874bc6a8a2957eb5b1601edb6f58dc1bee5b102874ddce58ff292db699` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.309@sha256:167c98e4b476bfd5ff82de12ad3dd050acdc8f5d8b057fbdf6516c448aa23d9f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.309@sha256:c1d46b7f190a95f81ba915fcc9a8385e3649cdf16cc96ce48513a5717294a20b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.309@sha256:c1d46b7f190a95f81ba915fcc9a8385e3649cdf16cc96ce48513a5717294a20b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.309@sha256:74a7b159c5c2b9f2f187689b2232cd1a3443d3c9d8f439c567cf8b91d696002d` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.309@sha256:eaea324f5cf529c6d8065b4c86c6e92d34f30f0834d2051f00bcfca5a7e95328` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.309@sha256:d74dae9eb3ff52bddf48553dee7fe1525e0b087a3dbbedd0a7551dc7a99ed2e3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.309@sha256:9820b8f45682d45422892881d2f7a21dc4fc6c22f386bc8ca09642228d4c55ae` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.309@sha256:f7f2501cfa26cd3de7d126869e96324ed62f107c6847501a6fc8b366c9bd7e37` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.309.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.308

<!-- source-commit: 25285742bd35aa8b143efa8b88ec622da3e803ac version: 1.0.0-develop.308 -->
Published 2026-11-20. Archive SHA-256 `aba4370c8e661f1fc53104f8d4a9719a48484243f7e842f74842284e9839f947`.

- Change: New Dev connector pinned to the eoan images of develop build 307; dashboard UI hold lifted (#312)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@25285742bd35](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/25285742bd35aa8b143efa8b88ec622da3e803ac)
- Changes since 1.0.0-develop.307: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/17c191385f504cf57797fcb97a3f97ab9d469543...25285742bd35aa8b143efa8b88ec622da3e803ac

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.308@sha256:461b86a9d8dafacfbf2937721eba3b31aae72a38a6c50287f4818e20a9d12dad` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.308@sha256:201666cc5558f533d07187add79620c482dec5f8eb5ee0eade8f29728e58a7b2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.308@sha256:e03c3fbf7ada0df9b11ede18e218fad465cf3cafd97e9d9d876fd5c8e794e344` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.308@sha256:e03c3fbf7ada0df9b11ede18e218fad465cf3cafd97e9d9d876fd5c8e794e344` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.308@sha256:8526e1814d7bd019ec9cc27b7a0b3fb61d74cf88e0894093721ad92cbf274968` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.308@sha256:5d97a434a83c7666fb5ed36bb6dcdbd7698ed7828b0713abae64b4c180c4ce76` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.308@sha256:ac6d5594c36f5411966ef12d51b8970c7a80afaccd30d81e831cef8bd0f2abd0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.308@sha256:ca370fc0f7e2f4aa14a8b135a1688b5901ed1173ecb7807e1928bb2f03dfe863` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.308@sha256:c753fc4b3243ac06943c8b6e57f464f92ceba385640caaabd0c0dcc886cb9798` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.308.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-develop.307

<!-- source-commit: 17c191385f504cf57797fcb97a3f97ab9d469543 version: 1.0.0-develop.307 -->
Published 2026-11-20. Archive SHA-256 `c3b46bbf967cdecc91cd65b1abe311c01f26f53d8ef1f38338ab58d01ce8202a`.

- Change: Name and version Crop sown images from init.yaml; every eoan repository immutable (#311)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@17c191385f50](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/17c191385f504cf57797fcb97a3f97ab9d469543)
- Changes since 0.0.0-develop.540: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/609bd7f46ac8546a99cc4fcfa417b76b589cc1ff...17c191385f504cf57797fcb97a3f97ab9d469543

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-develop.307@sha256:1295ecc1ab40f32fa19004892dae0a40a52f6ebd422a97bcf249ee990c42eaae` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-develop.307@sha256:380ef91263e100e89fd74436a0e412b202b40f3faadefeb8374fb240af81d0b0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.307@sha256:a656a81f6c3e4243abfca6efbd1c030a0d272362437e97d21d17c9eeb8f42fcb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-develop.307@sha256:a656a81f6c3e4243abfca6efbd1c030a0d272362437e97d21d17c9eeb8f42fcb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-develop.307@sha256:334286c725ae3575cd0eb6a1e937ec12e96b93d81732f1d96c2ff995649d2da0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-develop.307@sha256:ebc9d41a0005feee229faaee2a2e0079ea916f9e4f9865a32ec2ff0bba6444ca` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-develop.307@sha256:cc894f4b0f14bdf0394b8d22f0c01ac7db0b9448be12deac43cfdff1edfda071` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-develop.307@sha256:23ed60e6e8ca03ee5932298a67d261d26eab82a4ce5e1d68f5a017fb1f18f075` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-develop.307@sha256:fa7167cfd0668ef561fc3f11d57d9f0aa185299aedcbc5c1691ecaa96b886a45` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-1.0.0-develop.307.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.540

<!-- source-commit: 609bd7f46ac8546a99cc4fcfa417b76b589cc1ff version: 0.0.0-develop.540 -->
Published 2026-11-19. Archive SHA-256 `0b447fd7df58f8a7ffa5240b603ca4d10fa3028bf3b50ab332ba1f09bff35f3c`.

- Change: Deploy only commits whose GitHub checks are all green (#304)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@609bd7f46ac8](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/609bd7f46ac8546a99cc4fcfa417b76b589cc1ff)
- Changes since 0.0.0-develop.539: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/97e333ef172bc598b90826d5e72adf51f55b8ebf...609bd7f46ac8546a99cc4fcfa417b76b589cc1ff

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-305@sha256:c42f48bf5ab2b22a4e5089e41e914864053561a405ea675333f98ba11bf3ce88` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-305@sha256:0d274cfe8d6d9572babcd1740f3a22145f9f0caccf916939946e178e11c6c264` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-305@sha256:07ec754813fdfacf4792b3b62d72d232be6a4a997fdc270da147fdee9310dea3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-305@sha256:07ec754813fdfacf4792b3b62d72d232be6a4a997fdc270da147fdee9310dea3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-305@sha256:3ba664e06ee07163e05d93fecc7e3e7c542adacd5632b79f8f608cbb5c21b9f4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-305@sha256:eaeb3b8e1e555006acddcabd2b6bfd17a7409a425aca6f3db1de1d837f0efe4d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-305@sha256:7d66de7e19c16360aab287251e6ee346e77376da49edf609f9c4214e82a26cea` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-305@sha256:28aee4a2f485afec99ec23e6cdbb0c93b8b4955ed72dc5bcffc949126df4b806` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:d583daf1060b@sha256:6a0357997b772013d23440334ee55216c7030b9ddca9057696740736fca7a238` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.540.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.539

<!-- source-commit: 97e333ef172bc598b90826d5e72adf51f55b8ebf version: 0.0.0-develop.539 -->
Published 2026-11-19. Archive SHA-256 `18157b3d91000bbafc7aca71c94e4dde5c1e7eec0720f367d8d208c7cef953ab`.

- Change: Merge pull request #309 from rithikharavi-ai/develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@97e333ef172b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/97e333ef172bc598b90826d5e72adf51f55b8ebf)
- Changes since 0.0.0-develop.538: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7ba115a78cd87eb6fa287855b60aea94fe23b74f...97e333ef172bc598b90826d5e72adf51f55b8ebf

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-304@sha256:2c876cf49dce42ad5bbcaf7a0d07843581a57cedad3b3e2bbad9be02c922a20e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-304@sha256:572ee8fb1032a49e68018bd075862ef06e433390c59c5cc8b1b375ddd7caa8e2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-304@sha256:08eb1541b202e78ddf96177ba457ce60dc225e6a5c27cc0a463b786587fb7d94` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-304@sha256:08eb1541b202e78ddf96177ba457ce60dc225e6a5c27cc0a463b786587fb7d94` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-304@sha256:ea58573c9478692c1368ed35be53279cc2a9aaffc9ed1bf98187d473fa5b5c29` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-304@sha256:262ac4a56795865b9a271838e40c42af6325c8e233a4ad968b8a10f3204af640` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-304@sha256:9fb1bed4f1ceb8f3246d3074f5c8496986e6ec5908c00a8226f5997a837a1824` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-304@sha256:220548dcfa0f32f4aa64b6134d14008c5b6608225bb9c1400902ffd1aca8c986` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:d583daf1060b@sha256:97a7270a4bb37f5fd1b3de017543b29268bcc2fd358bf84228136844f5f0dcf7` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.539.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.538

<!-- source-commit: 7ba115a78cd87eb6fa287855b60aea94fe23b74f version: 0.0.0-develop.538 -->
Published 2026-11-17. Archive SHA-256 `4295f14e786f7b7d0155d327417085954d8266d8660f1119b54323f113cb4276`.

- Change: Merge pull request #308 from komalchoudharioas/fix/cropsown-dci-template-expanded
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7ba115a78cd8](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7ba115a78cd87eb6fa287855b60aea94fe23b74f)
- Changes since 0.0.0-develop.536: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7da87f704f10a5c38af9c663a470b44a73c4ce86...7ba115a78cd87eb6fa287855b60aea94fe23b74f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-303@sha256:3386d6df456ed106f2d203b25adcb9bdb9c8a7ad06c7ed729bdcd5ef3a6bc786` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-303@sha256:40cd7e11d725c292002c2618476219f10f8d1f65ba07c19fbb9b1aa12edefacc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-303@sha256:23c41bb4e211418cd9a29e3284d5d557bfe5e68ff75df3faf8b4b73527ff3e8e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-303@sha256:23c41bb4e211418cd9a29e3284d5d557bfe5e68ff75df3faf8b4b73527ff3e8e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-303@sha256:0ce6c21823cb8c780367af3812bb3ed35bd6b22d30ad8bdf18d4c70d4a2f5cc6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-303@sha256:72fefa03d4ba3be7d500fcd6903c9565026630c46dbbdb4e95f97affbaf55c35` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-303@sha256:2fd03c7b1b8678f1b4eb4b6612ea5af39d2f6938e49cedaef97a60bba89c028c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-303@sha256:152ee2a358d16d32858486b9c43d6710d545bbec32742fdf061b9a6262ff9a62` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:c7f10bff82b3@sha256:930ab9194d6d53dd06d97c44e0fc303f9b49bf4c782f24311d89dd46712d71d8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.538.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.536

<!-- source-commit: 7da87f704f10a5c38af9c663a470b44a73c4ce86 version: 0.0.0-develop.536 -->
Published 2026-11-17. Archive SHA-256 `bb039a2390024166b404c417a6f1af99f6891a7f792e258aff3281cb231a8c33`.

- Change: One Postman collection for the three registries, passing on New Dev (#306)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7da87f704f10](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7da87f704f10a5c38af9c663a470b44a73c4ce86)
- Changes since 0.0.0-develop.534: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c125bf651181f9027cdee8a77ca042a464ce3d24...7da87f704f10a5c38af9c663a470b44a73c4ce86

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-302@sha256:24ad7f0a8eaa13efe2c4fa6a962c4a5f29fa46bacc34f77192b0377783b4117a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-302@sha256:be49737a4de1dde3fca9c6fca700b6948556e055ebe63512f7e4d76cc08e87c0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-302@sha256:37819f81590db71fdd64bc75854b772eb578838f080d715a7743181f783de5f6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-302@sha256:37819f81590db71fdd64bc75854b772eb578838f080d715a7743181f783de5f6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-302@sha256:07368b4088f8ce4806d7e83d149835ba872e55ee8b231a50a86d9ce7b0f12e09` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-302@sha256:3819114817167414bea72f1dab750f51498fbf793b52a8ac4be405e1566f2807` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-302@sha256:5b30146c2c0166acd78355c10c357fb6c445e1f46f7caad7753e01cdefb8a045` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-302@sha256:39fc54127c051f9cb55cfedb5be4c00531393629c8108a03c84fc56fcddb1f6e` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:c7f10bff82b3@sha256:5c3f0e5114cdcd0d338a434a785bfc4da04fb9c39e8e4dba13df750a445fdc3d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.536.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.534

<!-- source-commit: c125bf651181f9027cdee8a77ca042a464ce3d24 version: 0.0.0-develop.534 -->
Published 2026-11-16. Archive SHA-256 `11eea365f542944efd7ad1b24d4284db9b114b0b75850045bc47025e086e78c5`.

- Change: Run the extension test modules three at a time (#305)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c125bf651181](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c125bf651181f9027cdee8a77ca042a464ce3d24)
- Changes since 0.0.0-develop.533: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/15e5c2fc940ceb7fb8d88e6369e4a48b4534ce94...c125bf651181f9027cdee8a77ca042a464ce3d24

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-301@sha256:1eac31878c5fb207cade4a44eb93bc571e81b640da40944d268f86a02447aafe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-301@sha256:03060f3c9f404603cbb2d9c7d9b6eb220eb303ec802398feaeebdbca23d8ec23` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-301@sha256:6df3625cbaaff66e2f39ae55fdcbcf9417bc27cdbea02cbc82f92a986a2fd31c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-301@sha256:6df3625cbaaff66e2f39ae55fdcbcf9417bc27cdbea02cbc82f92a986a2fd31c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-301@sha256:c1261128e28bbc186dada6f29bb6453cbcf3c717c8d29dcdba0f1f358a759c0a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-301@sha256:1928dfd7576538edbc1b991ed95cdb666f2ba6138de7fd69951f3f09b079e0f4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-301@sha256:24730c04f687e803e4858e6f7e48ed9892304a0050dfbf52eae4ce340c87da87` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-301@sha256:06fd5e397515a6a51d87addc4b01e18ad9ace9c273e6d96210538f021049d997` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:c7f10bff82b3@sha256:67c21f559efc9ccb9b252289e0c1b61ebcda4b0f4fe7c4f66c64a15c5dc83147` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.534.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.533

<!-- source-commit: 15e5c2fc940ceb7fb8d88e6369e4a48b4534ce94 version: 0.0.0-develop.533 -->
Published 2026-11-16. Archive SHA-256 `173b2d2655dd302e58ce872ec93553c82657358c476731168e3230f14ba78411`.

- Change: Pin the dev values at oan-helm 3ff2453 (farmer reference setting names) (#302)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@15e5c2fc940c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/15e5c2fc940ceb7fb8d88e6369e4a48b4534ce94)
- Changes since 0.0.0-develop.532: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4b796a51a1fe53e032cce4e65c5f80d4899d4a30...15e5c2fc940ceb7fb8d88e6369e4a48b4534ce94

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-300@sha256:2988064c2d09c6438ab9b91f53402683d87b3e6db09dcba9a0c328251abb8f26` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-300@sha256:92b680dd948f042a92a5d00363b09749fd948186bd41f81047981d08ee0937b6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-300@sha256:3059d70789a2f18dc72f891a4bbc4a953fa8f04f0eea6a0a052668ed7ebee88d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-300@sha256:3059d70789a2f18dc72f891a4bbc4a953fa8f04f0eea6a0a052668ed7ebee88d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-300@sha256:4cf908da1dce48b8795715ab9579e934ec9e3461f5b22ecc4df2341e29c9c4d3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-300@sha256:b11ff8a5494acb7ac108e64461fcb1bb7ac6400aeceaa30d76fa4204392c86bc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-300@sha256:b9f59102ae79d5369307e41b530df3abb79d6754c597fe00a1fea89dde16bc37` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-300@sha256:ba1d7d54b9e7845c801d7adf38113f533f912c502b43d3f7b0f354d1fcdb67da` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:c7f10bff82b3@sha256:668e9157ce7fc6ba8c4f4af2105af3ace81aca3acc1bcbc2d20f9d8fcc2b5af2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.533.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.532

<!-- source-commit: 4b796a51a1fe53e032cce4e65c5f80d4899d4a30 version: 0.0.0-develop.532 -->
Published 2026-11-16. Archive SHA-256 `d0d72e20ba401c4947058b531988d8f0851e7e358549444d6510f56a2062bf23`.

- Change: Staging Crop connector: pull with the refreshed cropsown-ecr secret (#300)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4b796a51a1fe](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4b796a51a1fe53e032cce4e65c5f80d4899d4a30)
- Changes since 0.0.0-develop.531: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5fdc5e0539292209787eed3a69770a02e80d988c...4b796a51a1fe53e032cce4e65c5f80d4899d4a30

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-299@sha256:32879f6e6eb3a8fd9ce04cf4410693cff5796245e65a98cd465bb213567ca608` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-299@sha256:0b6943e400b2cb7b90da6d34155578d5b6df99871534ae75fda9052995d91553` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-299@sha256:226df2c522355284dd0bc6c41418483a24a5612de22ff965e06bb963f28b82bd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-299@sha256:226df2c522355284dd0bc6c41418483a24a5612de22ff965e06bb963f28b82bd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-299@sha256:37a16c46f9bc72d3c978935ee8497bc5ccdde129d83f4f714a0a6323b84210e0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-299@sha256:302cb7804722f8a132d2acab230980dd866590586869c3287483174d3fd799f6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-299@sha256:65195e15748c5fc66d8ccea4c05eb3c9e2967494cafe6610865a8c0a337e2517` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-299@sha256:90afe36cbd12efecdebaf973fd0341f766c11a3ecbb068e8ab54bad683e49bdf` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:c7f10bff82b3@sha256:031db5a476daf90b9882ce2955dd929cf4b558d280023b401f6bd97fbe04c9e1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.532.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.531

<!-- source-commit: 5fdc5e0539292209787eed3a69770a02e80d988c version: 0.0.0-develop.531 -->
Published 2026-11-16. Archive SHA-256 `7363a8aa0e0e8921b5ae991bf4f5698c77ceaf6e76054faee1bbf20dfc432cc4`.

- Change: Updates on ID generation
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5fdc5e053929](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5fdc5e0539292209787eed3a69770a02e80d988c)
- Changes since 0.0.0-develop.529: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/aa9ac712314c6266c163943b8fc9eb7d821d4901...5fdc5e0539292209787eed3a69770a02e80d988c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-298@sha256:2164c4808b6b11eed2beb1a61f070ec0d2f7e6fe91c46c319a7759a2fd4cd547` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-298@sha256:4d134c4581e10cc6031f247f9f0f5feddc4b9c4b585a268f8dc903ca45a0038f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-298@sha256:30077feb769f6fb924e735b059098ddac9da4e8ea1bf492affcb77de13e84061` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-298@sha256:30077feb769f6fb924e735b059098ddac9da4e8ea1bf492affcb77de13e84061` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-298@sha256:d4f8bcb9ec16d06d21d0f9255f7150e43a35b84252790b90a1d838063eb64570` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-298@sha256:8d1531642a201b98804c12a683938c9bf8afb5221186ae57e80d06e9eb5a1821` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-298@sha256:683eefba5aa96c4e7716201048076fae31cd41cfbef456fb62a2145aeb239328` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-298@sha256:8accb47c1e918ac3b864f8715896cbb8030d98e5cb8394b008e2d92998b0eaba` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:c7f10bff82b3@sha256:ad3ea8502100012f6a9e4a416f405d925c198b3144d888f5a60c671da07ec460` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.531.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.529

<!-- source-commit: aa9ac712314c6266c163943b8fc9eb7d821d4901 version: 0.0.0-develop.529 -->
Published 2026-11-13. Archive SHA-256 `464da82a1ec69cdcd13ce10dc89e294bd84c2b24213be91efa417685638d6cb6`.

- Change: Crop Sown ODK: Infestation Land ID not tied to Sowing rows; Type of Infestation single select, as on the web form (#295)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@aa9ac712314c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/aa9ac712314c6266c163943b8fc9eb7d821d4901)
- Changes since 0.0.0-develop.528: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d83273b5256b38f44650611165534c603cc09471...aa9ac712314c6266c163943b8fc9eb7d821d4901

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-297@sha256:624a1561242bde699a2f849ff0c4952d5578522747ec581af943cb53b27dd215` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-297@sha256:e261957fff1baf329fc3d270d22cd35d12adceac39eb5e161a2efc07002166df` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-297@sha256:f7a9a5f1b7d91b7ec4c34b16a4d7da9ac3f374f0163dc93d774e3a9369a5f26d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-297@sha256:f7a9a5f1b7d91b7ec4c34b16a4d7da9ac3f374f0163dc93d774e3a9369a5f26d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-297@sha256:e653edefc898a6cc2cda75969275f82004f9c4b570c44626a9be71e4a565ddeb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-297@sha256:ef90551b4735a1534703a48ccfe3cdc7d50c7afabb7bf95ad7984052a2ae9f05` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-297@sha256:f54edf2532af7c3ef97a2e7b3b57000c80a6dc4d96a694539f6950f6570b74f0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-297@sha256:a707d7af5271f72f3624f0d25d7cc1b8f2dacc5cb155db7658968c8d5e12adf2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:a06dfce9611bad47bfe315187960d2b8087dee21159e596667b7c36d79952903` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.529.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.528

<!-- source-commit: d83273b5256b38f44650611165534c603cc09471 version: 0.0.0-develop.528 -->
Published 2026-11-13. Archive SHA-256 `7c86e1a0aef0e8658f66c50707ce64b17db70961cdadd84adb65443cf038d37e`.

- Change: Reporting views run on a register without the legacy attribute table (#294)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d83273b5256b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d83273b5256b38f44650611165534c603cc09471)
- Changes since 0.0.0-develop.527: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/41216ae404cfa7193cc26271a28ea3f2ebc66bde...d83273b5256b38f44650611165534c603cc09471

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-295@sha256:dee67a9ed8663c3e9b4f76ecf12c4f8a8380542fa6763f6690b05602ef957ccc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-295@sha256:4b3f35ecb0f4e7290da52a08b909a8f78a87e63897b39f2d807ad5d841979312` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-295@sha256:7eb073975e09272daa78f4bd970e4205583b46ec49df0f1a237f45ab1461d017` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-295@sha256:7eb073975e09272daa78f4bd970e4205583b46ec49df0f1a237f45ab1461d017` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-295@sha256:c22451ee1f29949e1cfee3221285e1a1bdc2f043a7e5f9a248109d1ab3f7e748` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-295@sha256:af6dd11e7658b87b2775e41dd2b7a7f843ba11bc5a81201b2916a5e1ae45c596` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-295@sha256:6096a273acf81b30b0a0c1e65ebcae7de5ca145c83bde52e0af82799b3eba8d3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-295@sha256:edb3ab6e646bc925f2bdfee1a51d88372a5c034f1185bc20d60741d91b3859cb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:9330cf9c36f51f4f1d3749c1219eba02aa90648da74ef718a8a45f9fa1e2810f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.528.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.527

<!-- source-commit: 41216ae404cfa7193cc26271a28ea3f2ebc66bde version: 0.0.0-develop.527 -->
Published 2026-11-12. Archive SHA-256 `2413137ab2451cc07360078c89148a802b585f3d1d557be6bcf438837f9482f7`.

- Change: ci(refactor): add password protection to disposable database probe connections (S2115) (#277)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@41216ae404cf](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/41216ae404cfa7193cc26271a28ea3f2ebc66bde)
- Changes since 0.0.0-develop.526: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b19248bf81aca7a495b5bfa3c62527dda439c11a...41216ae404cfa7193cc26271a28ea3f2ebc66bde

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-294@sha256:3e774edb0fc86d48a093dade0d20c8d0e67906972a31e41a832dce24c7ada09c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-294@sha256:b153db32a0ffb078c5f31c975afa18e51b311476068ad7ea6beb61b116885dd0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-294@sha256:4f363faf633e224690639669c32142435711020b66807283d8d1fb553355f636` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-294@sha256:4f363faf633e224690639669c32142435711020b66807283d8d1fb553355f636` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-294@sha256:5c280636c963cc99734a2044df80df3801832cfab79b09c894300f6577766f18` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-294@sha256:72f26a11279a9b4616ed14b16362acc9915f00d41e0e0b0391bebfe1a972f12e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-294@sha256:e78b5767cf6541ef6d85b1aef5a2eca177afccae8cb02b219c87c3e32c7eb018` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-294@sha256:4c9d630a5511bf6d576cbdf094fa4c3d451205bb2b3603f7629cf996d8e9aac9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:0925f5b51a62cf42039ebde3badca8a8413e7a209ff9e11cb0b9181f09826201` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.527.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.526

<!-- source-commit: b19248bf81aca7a495b5bfa3c62527dda439c11a version: 0.0.0-develop.526 -->
Published 2026-11-12. Archive SHA-256 `287a682cfcc75d8d226550f946181433feaa56841895c354427ccb7c03c122e4`.

- Change: Staging connector on its qa name and the staging Gateway (#292)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b19248bf81ac](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b19248bf81aca7a495b5bfa3c62527dda439c11a)
- Changes since 0.0.0-develop.524: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/994e485c7a7325d289517c8d6dc7e24ada5d49c8...b19248bf81aca7a495b5bfa3c62527dda439c11a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-292@sha256:fccb6fd365144b605bc76b8e3d3ec3c86262baeac5b8464af092fbf9072c42b7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-292@sha256:5af77ec125aea1a6b882ef6cfb4c3315fa79c3a477f4cd198dde7239473c50fb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-292@sha256:eb33785da847c14e2327b797a1b429f08a8c7124ff522c8672e3aa38fff6f519` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-292@sha256:eb33785da847c14e2327b797a1b429f08a8c7124ff522c8672e3aa38fff6f519` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-292@sha256:26ec3f1150143320cb5726eaa311935621184177918b44530338f32503b17caa` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-292@sha256:78ab5544d33c000092715a0690e8bca0e6b71fc97f5ce40abd91eba47bb18292` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-292@sha256:79a37d59f2dd1fe49139731e91732b9cc364c496b64d473145acb4775216374b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-292@sha256:962996e8a43695cbde55299d12b036d7cc4ddd9b960695d466a302a50064ecb9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:4d8c0b447003606d1967f3ca555198a2f0189ce1e6087b5998dbb322321934cd` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.526.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.524

<!-- source-commit: 994e485c7a7325d289517c8d6dc7e24ada5d49c8 version: 0.0.0-develop.524 -->
Published 2026-11-12. Archive SHA-256 `d8f62adc0de7dd4f95b28aae3fd24b30e28949a142e5cbad3914d9664d948049`.

- Change: Staging Crop ODK definitions: data model ODK_TO_CROP_INTAKE, not the retired CSR_DATA_MODEL (#291)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@994e485c7a73](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/994e485c7a7325d289517c8d6dc7e24ada5d49c8)
- Changes since 0.0.0-develop.523: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/16c45325ab32e7d0769aca54252da53c91f0df6b...994e485c7a7325d289517c8d6dc7e24ada5d49c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-291@sha256:025723448e82f78179fefd452ced96e4e43a0d42be0cfd5f6f4eadc7facb0ec2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-291@sha256:3d46253958f91e32335fc80e0b78181ecd1f49fea74ae17d53f30949f75b31a3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-291@sha256:064e6e49fb203738752c4f6ed70f8787314c6c3ac4bca2a0835300e02f789233` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-291@sha256:064e6e49fb203738752c4f6ed70f8787314c6c3ac4bca2a0835300e02f789233` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-291@sha256:ae859f4e04fb68a0a67c512a8efe6cec79e63ced7f153b902788f4bb6b989957` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-291@sha256:a7f2f9df8eb1010d8ee8f92f971e16167c27989392dc4102052de9903c3adbbf` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-291@sha256:10d4bda515a491ea1d70c9e3daafa76cf185eb048cd4945a5cce35750280bcb8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-291@sha256:fcd168878474e6de19e7a256c265deaad1820b938a8135e28135de4d3b240a1f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:a771444f30b4340452057ae6cfa97b5f88561fb15ad5543cee32218348785fb8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.524.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.523

<!-- source-commit: 16c45325ab32e7d0769aca54252da53c91f0df6b version: 0.0.0-develop.523 -->
Published 2026-11-12. Archive SHA-256 `7ae252241fb629db807b68bd167b2efa5ae7c1c34eabedbff4ef1911b31376c0`.

- Change: Staging: deliver the Crop dashboard UI on every promotion (#290)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@16c45325ab32](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/16c45325ab32e7d0769aca54252da53c91f0df6b)
- Changes since 0.0.0-develop.522: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d58e59be05fde39e73bfc4915aef367e808bdc3b...16c45325ab32e7d0769aca54252da53c91f0df6b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-290@sha256:ca97d5df1b9f042af649dea2d8f2446e59c478d65b88324a88f6f4324cde7525` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-290@sha256:a2d7dafe16f9f7ed587ea55ffaf50129952dbde52aebf588430a38218991b100` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-290@sha256:a8c28aad8c38e65a61e39f6f4f109f2f13def531161672aaac1fdfba792574ab` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-290@sha256:a8c28aad8c38e65a61e39f6f4f109f2f13def531161672aaac1fdfba792574ab` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-290@sha256:83016ffb43c834cd36bbf24e0c890e535aa8cbdd9f76305273a19b265d595bd0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-290@sha256:02278cf09ec37bfc615a288baafb53d3a0839f8886168c69a459b569ca9bd12a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-290@sha256:bc6a85afb6a66f8c6fc59d0b8b931758091f4f73a9db01091f0c21ad0a69b9ef` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-290@sha256:7d5ea030d6c0825a1606a5c53d685fd13a86ab511fb281df39b5d40976d3504d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:e9bbd34bda84a21d2b52a106e7ba4a582b0fb350acca1732228a43640f7093f8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.523.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.522

<!-- source-commit: d58e59be05fde39e73bfc4915aef367e808bdc3b version: 0.0.0-develop.522 -->
Published 2026-11-12. Archive SHA-256 `b7f4606404d3e251d9187451b265f1cd955af01dcab27c5fcd7d98c9b4e5a1df`.

- Change: Sowing area: compare with the farmer's own Cultivation, not any farmer's land of the same name (#289)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d58e59be05fd](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d58e59be05fde39e73bfc4915aef367e808bdc3b)
- Changes since 0.0.0-develop.521: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/000d9c195548bfcc1cd57b1f808df87eb1d75227...d58e59be05fde39e73bfc4915aef367e808bdc3b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-289@sha256:e813075d3968fd6f7ef7e2fa4cc27f2ac9e17c647ac5f3dbd097dbcda0796e82` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-289@sha256:0ec004a2155e36f85a8c70250f8680178bbcddc2130b27ab9cb1a0d0ec4d88e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-289@sha256:9cc3f552e971fe35b9b8c694fb47d07337be114b5b7887588c8305f99c81ca94` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-289@sha256:9cc3f552e971fe35b9b8c694fb47d07337be114b5b7887588c8305f99c81ca94` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-289@sha256:7376a2d32fb8ea6dd62b714978f9509a00acb09a6e8231e128beb2c41d3e9f97` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-289@sha256:ce251cfe02e250d7dbae62b3e32d975bf6efada4dd71299166c1aa0e23d4e273` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-289@sha256:b60063434084530022af239caf4b1427292ab7c24274661a02e3056d48481954` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-289@sha256:bc77bfef10d0f7e7b129a9515ae637e20c787f4e72f06998e4112c7094c9ef07` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:e13882e26617c33e3fdafcd93a51f296b862f9763d244db6c1cf826aa2e0659c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.522.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.521

<!-- source-commit: 000d9c195548bfcc1cd57b1f808df87eb1d75227 version: 0.0.0-develop.521 -->
Published 2026-11-12. Archive SHA-256 `caa2de88ca7231a707416f15a7b6751b41f7ed0cb7e2a364303628a08bc87a92`.

- Change: db-seed: pin openg2p-data at the crop samples with pest control codes and cluster land ids (#285)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@000d9c195548](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/000d9c195548bfcc1cd57b1f808df87eb1d75227)
- Changes since 0.0.0-develop.520: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/37d1e75c05f1af3dbba3f81abc24fbef30bca41b...000d9c195548bfcc1cd57b1f808df87eb1d75227

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-288@sha256:bfdd069e64cdca54516bcd294802cec7569f9c6666c3a617c1097ce815ba1f2a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-288@sha256:9f24720fa219035369867fd836a959d224d648c2c7636b9deda9b1b35b0c085f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-288@sha256:7f6d25155f8b1180a4feb5f428e1db87285d188d80b0d339742e773ee7246182` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-288@sha256:7f6d25155f8b1180a4feb5f428e1db87285d188d80b0d339742e773ee7246182` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-288@sha256:5353fb70558451dac4c3c5a88d4482937ed674052dbc2182e3ebecd1f54ca429` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-288@sha256:ec349bdbb2575c2f73b1405d1432fcc0c9dcb9b17844f52772e64b01262c7edb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-288@sha256:3bd0fc9942a930fdf7ec93286734c4f5ef72eab5a97ea125991fa033415e0e0a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-288@sha256:70494a6c2b6bbba50d5f9904bb1014d0082cbfc6938899923efaf4809ed92b77` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:4095a241e1c391f450f2068732ccc8b4624d4836024ac66339d12ace03ba7d3c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.521.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.520

<!-- source-commit: 37d1e75c05f1af3dbba3f81abc24fbef30bca41b version: 0.0.0-develop.520 -->
Published 2026-11-12. Archive SHA-256 `44af2a4b4019f53c800046e086357e2ff67292a8ce882d4eb4a5683ebb0a04dd`.

- Change: Give the sample approvers their declared password after every deploy (#283)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@37d1e75c05f1](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/37d1e75c05f1af3dbba3f81abc24fbef30bca41b)
- Changes since 0.0.0-develop.519: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/63f88801416355011ae3f4f786c5debacabfd4b8...37d1e75c05f1af3dbba3f81abc24fbef30bca41b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-287@sha256:384b979e93c86ccaed4caace6bee5f9e8d92d720ad7f936171eccdb8cbddffac` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-287@sha256:1cba9d444c96cdc8e6b2205da043d630e6b74b02f86649a248a9d55c14d9df87` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-287@sha256:ba30d84b4f7706f48e0917ecad26228643a6026b40fdb3b82e5efb6d10ab4f8c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-287@sha256:ba30d84b4f7706f48e0917ecad26228643a6026b40fdb3b82e5efb6d10ab4f8c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-287@sha256:2918e43884c9cfb9e40cc43c12b4da495d01310088d9d915b8aed124a45f7502` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-287@sha256:88573ed487edcbf4c582c6d2aaefd25755607c31f580c7d1ced6704b1d577134` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-287@sha256:ffdda3688300ad7357e06b9b589e9dbacbd155b28d8f582de5c30bf065d923ba` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-287@sha256:74148f2e8bb7c50e3cffe97f4d94ce689abe91af73e1fecccd2f290d7b071419` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:b4c257687348555417aeb96ffc440e9b493821649ff795552a47248de17120aa` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.520.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.519

<!-- source-commit: 63f88801416355011ae3f4f786c5debacabfd4b8 version: 0.0.0-develop.519 -->
Published 2026-11-12. Archive SHA-256 `503bcb8fa87c562649d617d9c68f310b8adfb2ff937264a4db281f3b630917af`.

- Change: Staging connector moves to the qa.oanstaging.com scope (#276)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@63f888014163](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/63f88801416355011ae3f4f786c5debacabfd4b8)
- Changes since 0.0.0-develop.518: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9384c7f77f8eb5d4f3a83317e12802a82206e3e7...63f88801416355011ae3f4f786c5debacabfd4b8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-286@sha256:07b1646dd74aed5eaf7c7ea0f38450d6edd59be6a98fbc8fbe799737dce42890` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-286@sha256:0c22114ea7bbf10c65b0d58fd0ad0e5901e3fe8134a80cc80b2599c89431eec6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-286@sha256:5c6a3dfb66c77bcba33f5a289059f97f4d50dae0d222a8eeb3977fbcda0ddd3d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-286@sha256:5c6a3dfb66c77bcba33f5a289059f97f4d50dae0d222a8eeb3977fbcda0ddd3d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-286@sha256:1331cebadca09f25ee5641796f9680e47aa6e8346e0bec7826b0f6693ab3f738` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-286@sha256:984e29a220898b8a2faf8dc22c94466a993035b0f8bdeb1b80da773966c6b489` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-286@sha256:8e00d378bc8cb5283b9bfcec98fcd7d5b98aef4d7e175189932ab01a8059d442` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-286@sha256:b02af2d78ba216e7f01711f751564567b2bf1cfc4a5d77616786b30339acbc18` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:53e9941f6b9a36b02fb68df65397e1a22fa9d0948b7add796652ae21a3e78d6e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.519.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.518

<!-- source-commit: 9384c7f77f8eb5d4f3a83317e12802a82206e3e7 version: 0.0.0-develop.518 -->
Published 2026-11-12. Archive SHA-256 `b0a5369c0230b7ab4823f8a7b5438ed0c66449dff259a53dd376ff494df41bdf`.

- Change: Sample loader: no Address section; the land position goes on the Planning rows (#281)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9384c7f77f8e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9384c7f77f8eb5d4f3a83317e12802a82206e3e7)
- Changes since 0.0.0-develop.517: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/afb7129dee430ce96fc115bfa4b4057ab4d96653...9384c7f77f8eb5d4f3a83317e12802a82206e3e7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-284@sha256:f5b1a6587468ad163d1749dc827becff30f7191482672b05ac4dffe72e082c50` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-284@sha256:38d1bdf39008523a0560b1eec5cda335e709f60c5588b558baaf47578ef5b466` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-284@sha256:cddeba4f0e0507ebb3a3f0b20342268ad2dc12cb54c68b8b5ebc7d453990e7ca` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-284@sha256:cddeba4f0e0507ebb3a3f0b20342268ad2dc12cb54c68b8b5ebc7d453990e7ca` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-284@sha256:e8ae1143d40b4e8365d5edb65e18e08e11ad90393db5bcbbd436d89ac6f7dc2f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-284@sha256:d186ca892f87308a2b926cf4f2368bd5c37730756bf89fdb01a91c5e5d46c422` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-284@sha256:bf58c92b5b9b3895f50c8e784a2784937eaecc36be01c7baad58413f7f711b70` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-284@sha256:9bf8605576e41c9c0203d6329500a9f0fdc068ae65849db803464be53b616ee1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:c1b8bb9f522efda2f593143e3856248cc09b9a1f962e011f549c08bd6f0cd933` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.518.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.517

<!-- source-commit: afb7129dee430ce96fc115bfa4b4057ab4d96653 version: 0.0.0-develop.517 -->
Published 2026-11-12. Archive SHA-256 `dbe235fbd3cafd426136181d8dcf0aea7c2610712c4d9ca0d370677c90843a0b`.

- Change: db-seed: pin openg2p-data at the sample crop records with list codes (#279)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@afb7129dee43](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/afb7129dee430ce96fc115bfa4b4057ab4d96653)
- Changes since 0.0.0-develop.516: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1329040a210c6729c95818c55db2803743c18127...afb7129dee430ce96fc115bfa4b4057ab4d96653

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-283@sha256:49de9cf471190ff0855f7bf205a1bfc428311da86d156df7bfa3f34086ac7e93` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-283@sha256:b883a5343d7ae1c2e9a5ab05d4895bce1f3f0a8877cf66e235569b354366ac15` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-283@sha256:d71f7ae14362b882f1d2caa46a69050dc4950810564e642cf6acb51332600f26` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-283@sha256:d71f7ae14362b882f1d2caa46a69050dc4950810564e642cf6acb51332600f26` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-283@sha256:9c447a8874f9b3f973ed1442858bbc2ff132d579838d4aabd041add66d749fc8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-283@sha256:6919798848f4f98b424a3d97718a0963d9a0411c3e799bb2adc2abe7ed436d8a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-283@sha256:84cb048360b167d3c8658da625e120674e71410c07e360c8f9a3120856900fea` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-283@sha256:8530c5fa1b3e8fde9d0e0750cba534ef637bc600f1ba691939cbd8a101898325` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:9cc8f6e0f6a826db13a455150e6d19ffa6f818f75f350683fb2366b270dc8240` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.517.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.516

<!-- source-commit: 1329040a210c6729c95818c55db2803743c18127 version: 0.0.0-develop.516 -->
Published 2026-11-12. Archive SHA-256 `d66a89c6b13352368d4c4867e26b4d9547a8bf004b842f300cc25f0a38955974`.

- Change: Crop Sown: land rows for Cultivation, Sowing and Harvest, maps, ODK forms, FIN farmers (#278)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1329040a210c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1329040a210c6729c95818c55db2803743c18127)
- Changes since 0.0.0-develop.515: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2af99b4c005ca99de92ed6b35f964a5c7545e646...1329040a210c6729c95818c55db2803743c18127

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-282@sha256:f10695398e84ea5ff971bf91306371212175ca6d13f6695d3fa074c394340441` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-282@sha256:69bee3609edc36754c7f45eb2040f33f23f97b12109a1fbdd0bee37f3f1ab9e9` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-282@sha256:7d177e58e97de441ace30ad4d654e03e7453433f61242994ef962ae16ca00d69` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-282@sha256:7d177e58e97de441ace30ad4d654e03e7453433f61242994ef962ae16ca00d69` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-282@sha256:e402323d6b9f2722b2d4079469786e40632e59af17fa90089c727def73c3d4e7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-282@sha256:0ad8fecf32fc62600ddefdf25079782d51cb4504fdf1e9a589d529dccf817f1f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-282@sha256:c7fd89e72b9f8a83c58f0c8f099a9517b1cb2e668acdec70ed8580c58b854f0c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-282@sha256:5a9d223e3b63a7082ca3b7421a5f4de3f4953bf2d1093819643388114a7714b3` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:a4583570a1b843bce8df7f04e0ddf8dca54e172497c82de17a9ab2009884d04f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.516.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.515

<!-- source-commit: 2af99b4c005ca99de92ed6b35f964a5c7545e646 version: 0.0.0-develop.515 -->
Published 2026-11-11. Archive SHA-256 `89caa85ab5dbaf0486b4006feef1d342f4fb7e55fedc4617b797e7b7cb9068e7`.

- Change: AWE callback registration follows the registry's HMAC Secret (#274)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2af99b4c005c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2af99b4c005ca99de92ed6b35f964a5c7545e646)
- Changes since 0.0.0-develop.514: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6a554d1708b328d97db3307ecbbd44a33dd1b422...2af99b4c005ca99de92ed6b35f964a5c7545e646

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-281@sha256:774ab78dec7d1061511b6da5400cacfac44e88c20a272c49e60d0a05eebf032d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-281@sha256:24fd80e884c2ad1b6966c5fb2fcfdcb4953603d5611675fc68cab63393c1c574` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-281@sha256:05c7043065c3f3ea56db02797103bd7350106d4b347b23ec3ab95e95887c5849` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-281@sha256:05c7043065c3f3ea56db02797103bd7350106d4b347b23ec3ab95e95887c5849` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-281@sha256:3d7bc0d94d425c1d90afea524761908ac6e5079858c25b118a192c92b0de33ce` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-281@sha256:7096fca354f54f560e27251d9c69c7c76eeb64ad3e5feebce58d2fceffd5c77d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-281@sha256:83d1e05cc5b6c8fce61b33e9a43c606bbd606afe8ec5160ec4a39ca32beeda47` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-281@sha256:bb01176a357aa3cf79559dc410f0b64b0f7e4eb878595908aea6933ac8442890` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:64d16738ba49e1db08da6ee0188e10681917cfde3e80fd48257cf21c161cd7ee` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.515.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.514

<!-- source-commit: 6a554d1708b328d97db3307ecbbd44a33dd1b422 version: 0.0.0-develop.514 -->
Published 2026-11-11. Archive SHA-256 `b7ced36d76b29781776c56f9cbbe62620c5a76a89f623b6de5b3b151763fbbaf`.

- Change: Staging connector: sign Farmer-reference deliveries with the crop lookup key (#272)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6a554d1708b3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6a554d1708b328d97db3307ecbbd44a33dd1b422)
- Changes since 0.0.0-develop.513: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/36d4f2277c7a7ac82a8f4d77492fc50b0783fc28...6a554d1708b328d97db3307ecbbd44a33dd1b422

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-280@sha256:0673c76d312112cc2cfdf3e1bbb29f26feed32b3d4a324abeb1c286e51e6dba6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-280@sha256:e5f5849aca2fabfb148b3b759925f39cb5f065252479877a99194473f255dc6a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-280@sha256:1ea2439617bdb2d835fd3b22764c713ac51a202314c7a5f727ba9b977aecdbe5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-280@sha256:1ea2439617bdb2d835fd3b22764c713ac51a202314c7a5f727ba9b977aecdbe5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-280@sha256:d7c53851e888f3159647733cfa7d183d5ee1e8b19960350276994573f2b4f61f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-280@sha256:b4d48ae8ba15519657a0e43ec27805613fa132cbb916507ccbab8d93e627aef9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-280@sha256:448a628b9780f0dcb2824d2d514177fae9507a1bcb3c49b05b0651afd68c6388` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-280@sha256:ecefc598e0dc2527f72031ceaf16646ec649e1a59581dfad4af470da2942e372` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:627c6be725ae6c60554d601420daba483d4c8442fe5e4cf1a517dd90ca6e1cde` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.514.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.513

<!-- source-commit: 36d4f2277c7a7ac82a8f4d77492fc50b0783fc28 version: 0.0.0-develop.513 -->
Published 2026-11-10. Archive SHA-256 `0a57c991c7605deb69637e2b1d6b532ad331ee92dd28c3939b16d278135b352a`.

- Change: CI: on-demand agents: ECR layer cache, retry on agent loss, real Postgres readiness (#268)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@36d4f2277c7a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/36d4f2277c7a7ac82a8f4d77492fc50b0783fc28)
- Changes since 0.0.0-develop.512: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/a0e7ca371f0b3b1d8769cd899dd43841eafcd903...36d4f2277c7a7ac82a8f4d77492fc50b0783fc28

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-279@sha256:4992ed62d3c40daea3bcdcb1199aa4ead72eae69eb2a225282ae9564ae373bae` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-279@sha256:cc907e2e9abf307aa0a4d684eb6273bc9252976fb13af7b678614c6a000c309b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-279@sha256:3e8646709f326091db11cb87736a39d00e7ed041633c7164ab2fb4e0b8abe27f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-279@sha256:3e8646709f326091db11cb87736a39d00e7ed041633c7164ab2fb4e0b8abe27f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-279@sha256:2d0ae5f19fad8ef0e9c3901c9e157af8ff07ea9fe9e0ab148c2c5b2c94f9b9e0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-279@sha256:f160efa5edbeddfd1eb5d0c026ab650d4ff7e1cea393e4cb12cc365f83b23c34` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-279@sha256:8ceaccaa96c9dc7b6089bfcee4d1f28fc140ff0921e975ea228cdc2ff2fccb2b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-279@sha256:f10d60601ea34fd5152fd5fbf77e0ed9a4b1ed561859daf8fc76cc65688154d5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:c23273d0c79280dba3325ebb039f637f5fdf9417839ec5e656e5642eaef04a6a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.513.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.512

<!-- source-commit: a0e7ca371f0b3b1d8769cd899dd43841eafcd903 version: 0.0.0-develop.512 -->
Published 2026-11-10. Archive SHA-256 `3b7f73ab4e892fb761c4ae34ff22c8f874e464b60ec8f0479d65995982ffe329`.

- Change: Give the disposable test database room and wait for real queries before each test module (#270)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@a0e7ca371f0b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/a0e7ca371f0b3b1d8769cd899dd43841eafcd903)
- Changes since 0.0.0-develop.510: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/f2fa56046f5733f21771d77e06e679b3734a5008...a0e7ca371f0b3b1d8769cd899dd43841eafcd903

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-278@sha256:cffb66a6eeda085ba6e94b70500f8867ec1bb8c10174fee642a0709cf24fb1f3` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-278@sha256:8eac8c190a9f2aa39cd22845417e5cb182a7b9b86fa86e670abffce16e9aaf1a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-278@sha256:64dd67cd8b02cd208772a7246c24de2f592189d418f8c881a24db8b48ccae35b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-278@sha256:64dd67cd8b02cd208772a7246c24de2f592189d418f8c881a24db8b48ccae35b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-278@sha256:31bb736a1a19524ff690e38c30a0921cc0030f7898c3b7aabb9e275a284406a5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-278@sha256:d72ce73a7b1d92bad5313b337e9d577df4c0c7d49758fc2a1627be0f7aa059f6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-278@sha256:f570883303e36cd2a039b92b6829f4c05305b7af551dd1f7f89711d10d8e5c1e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-278@sha256:02e07c01d4917e69ea11248110b962e7e74c48245795816c0f0832a41321d124` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:14c354a0a42e740240b846bb1fa590a9b61090d56b8577dd3e191be2ebc91476` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.512.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.510

<!-- source-commit: f2fa56046f5733f21771d77e06e679b3734a5008 version: 0.0.0-develop.510 -->
Published 2026-11-10. Archive SHA-256 `33d2f5cfd04f46d4cd33515698d484fe2c09da86ee2bd2186b055a97e4f90636`.

- Change: Staging connector: drop the admin-auth keys that commonEnv never renders (#266)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@f2fa56046f57](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/f2fa56046f5733f21771d77e06e679b3734a5008)
- Changes since 0.0.0-develop.508: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7cd9b2c3dd5e238a105d760edc39f78fbacf86f5...f2fa56046f5733f21771d77e06e679b3734a5008

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-275@sha256:e1500b8c4782a462c83777409685d1491abb34edee9259a8bbafdc78028c6adc` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-275@sha256:b303af03dd7ccc828f9458a1ec02759b13e87c17e6dcecb61eb496ea1ad37ef7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-275@sha256:9703ac51636ab9019310994b41b1d79fc6499e521f483b6225ca52ccfb318c8a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-275@sha256:9703ac51636ab9019310994b41b1d79fc6499e521f483b6225ca52ccfb318c8a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-275@sha256:5f8f262a40da880a600096d8260a52a941d8258589182ab8dc614d7d8999de61` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-275@sha256:f7f6ea1b5d0275ef9138abb2258c1979cd910b2b3e4372bb7b1c2d327fcd72c7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-275@sha256:0ca823126d59ca8aab8493f406d7b3981f67638ec8812cf58f02c611e5c581d3` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-275@sha256:d4f9991e67fe41d7ac7afe7a7b07d46af4d1ac40312dcc3c5d800288b8f2b729` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:69c4d470e414a88726c541468a2d260711f17b66884d53dc79e1bfa26ce3ae0a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.510.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.508

<!-- source-commit: 7cd9b2c3dd5e238a105d760edc39f78fbacf86f5 version: 0.0.0-develop.508 -->
Published 2026-11-10. Archive SHA-256 `de0140c5b43a7bdb6daaf279963182de5357a27ccb6d9ab823cdd015eb0a83e3`.

- Change: Crop Sown: plot registered question, record header lock, Afaan Oromoo/Tigrinya routes, intake ID label, ODK forms on Master Data (#248)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7cd9b2c3dd5e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7cd9b2c3dd5e238a105d760edc39f78fbacf86f5)
- Changes since 0.0.0-develop.507: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8db1a47c847519997f1c5f21c6fc97f2a96f9d9d...7cd9b2c3dd5e238a105d760edc39f78fbacf86f5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-273@sha256:7aa2b5504a602b2dc83eb4d70f6ea2984448430e2ae9736bdf24a1264c857898` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-273@sha256:166939d8f1168f6d7205da98fe350f7f3e78f0a4e612009281c6339d1a1db2f5` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-273@sha256:c7ab9d28390ef652ecf8f0338d80a8fee38f6e39d4da28379bd1c834263f3d2d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-273@sha256:c7ab9d28390ef652ecf8f0338d80a8fee38f6e39d4da28379bd1c834263f3d2d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-273@sha256:2c7b0c7f0ade925041f1c4ec93940a29e27ed9dab1e33928d1085a167f06d9b7` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-273@sha256:9ee7d368e469ffcb62c855cf1437b5fd84ff6430063c65e6cc5a2ef4bf3f19b0` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-273@sha256:16ee6d05937112ef6b4c26bb87773d60b45028ea71c5e5c19eea11d5f1782e06` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-273@sha256:2898752095e40aaffb1d96d3e69392b37c378cadc37f31ea3afcb5b75e146c54` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:61ee44951c2d1842b3454e5e5df82351cfa967ebbf3f377d092499787cc99943` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.508.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.507

<!-- source-commit: 8db1a47c847519997f1c5f21c6fc97f2a96f9d9d version: 0.0.0-develop.507 -->
Published 2026-11-10. Archive SHA-256 `7b36a4e2079ab6b614f4500f9bc23f6842200849a5f9e7de6e0d183a11d6579e`.

- Change: Staging connector: expect the staging Keycloak issuer (#263)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8db1a47c8475](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8db1a47c847519997f1c5f21c6fc97f2a96f9d9d)
- Changes since 0.0.0-develop.506: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3a9b4df787dcfe30eba38a969cf4ac34fc3c90bd...8db1a47c847519997f1c5f21c6fc97f2a96f9d9d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-270@sha256:988099c5d872a8f2733beafe1385c1de15dd494da768a71cb406d97183669cd0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-270@sha256:148b58776eed7d072ddc6f621fd7282b43b62ae5c753edb65a65e59b0ce3237f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-270@sha256:1067fa46b08e2a702064d60c914f32dec5067f58cbecfaa376810c2c5feaa742` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-270@sha256:1067fa46b08e2a702064d60c914f32dec5067f58cbecfaa376810c2c5feaa742` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-270@sha256:cbc1c6e637031028d04b195e0c1a5321f972a0a7839d7d80e3f8bb8d98ccd5df` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-270@sha256:22b1898810c2785dd1981295a4c68c4e7c2b75946919a76c1f5418df5552e035` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-270@sha256:dc15203a17ee303ce6f1ac27b4550ffe5dfc27fad010a600514f73aa3fd2c29a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-270@sha256:6701e33f2b28fbe8f85526f4601de710b4c78c9e10a79b046b010ab486f8c211` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:9ac89fbf35bb645f761d7d1e5334ced71f5af2f59b6081ea71692e2703aa787f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.507.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.506

<!-- source-commit: 3a9b4df787dcfe30eba38a969cf4ac34fc3c90bd version: 0.0.0-develop.506 -->
Published 2026-11-10. Archive SHA-256 `ed711ae94c447cd96deb87d2bbebe3d07751d04bf4f2628c8544636ddafb341a`.

- Change: Staging connector: accept admin tokens from the staging Keycloak issuer (#262)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3a9b4df787dc](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3a9b4df787dcfe30eba38a969cf4ac34fc3c90bd)
- Changes since 0.0.0-develop.505: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2a96fa5136e033bfc030f096111f6ec5dddb617b...3a9b4df787dcfe30eba38a969cf4ac34fc3c90bd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-268@sha256:3ba3a42d29c4b40fe951aed2c95821887a8ad5953de56760471a685b238db5ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-268@sha256:b267c1245f0b489ce8feea1f3ed4df6a4b76d8a8f20a9b00813b87641b895d00` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-268@sha256:7a186f0f0fa3183fc2f93613bc069b6c934b25e3a710e9b02e47c1bce4ea6fde` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-268@sha256:7a186f0f0fa3183fc2f93613bc069b6c934b25e3a710e9b02e47c1bce4ea6fde` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-268@sha256:a407f9282be9699984d8a62b8c8c891e0d5e363fee12493afbfd02b2c3568f47` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-268@sha256:c45dcd17bf3a00fc974687823562141cc0079cadfec985e9c019f72ca672feb6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-268@sha256:f72e1a37d8ad3756d8d8adea0f64d9306cf50c5a4242fc513a13a481f6c5cc95` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-268@sha256:2847af4548dba935b8e9c498a798b1d04058fdae5d0e5dca26b842d997b6661b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:e409b894e68b02cb15f92f617024734d5230cc77e5ab73ecaa9865f571baf6c8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.506.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.505

<!-- source-commit: 2a96fa5136e033bfc030f096111f6ec5dddb617b version: 0.0.0-develop.505 -->
Published 2026-11-10. Archive SHA-256 `71c413fe84f4daff9d55f8618ded5b468cca28f6f65a73c2e68e6e004522951b`.

- Change: Add a load sample data option to the staging build (#261)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2a96fa5136e0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2a96fa5136e033bfc030f096111f6ec5dddb617b)
- Changes since 0.0.0-develop.504: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7880d51210c46b996070f8d8413c02bd284bf6b2...2a96fa5136e033bfc030f096111f6ec5dddb617b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-267@sha256:d61a704cd3ade249f487b66c2b98c2cb8b57973eae0745f03603bfe264a4f100` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-267@sha256:2bf3071e8fad12c92b5f3359da1cf0fc1fcdb0b53b0e51255dd1b8e30d2f6eb6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-267@sha256:e9db93628552c2935ec749d1193cd9993a769a3fc76bd1390b388c9a730bcd43` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-267@sha256:e9db93628552c2935ec749d1193cd9993a769a3fc76bd1390b388c9a730bcd43` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-267@sha256:0786a29d7467694afb6e55553c00e77b80198641c1b3e63bc379aa35cdfd3d95` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-267@sha256:fce2e4470e4ece07f63590b3918f2362ac83492889e379ca7bf2c9b982e25744` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-267@sha256:de06a5301153dfc6d41356188b95dbe30720c2197497cd231a50080eb1c7d50e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-267@sha256:fd5fd8f4c355b3bf1500d426fba808f2408805c1e6ff772ce295f144c12e2ae6` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:64b202f0f92754b8c5d3122497ffb49036b98c7cc8d749df92fc52c83f95d990` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.505.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.504

<!-- source-commit: 7880d51210c46b996070f8d8413c02bd284bf6b2 version: 0.0.0-develop.504 -->
Published 2026-11-10. Archive SHA-256 `9c9d8efce6b6380d8ba692d6bc7e57281da66b4c5944521b58d5e148c3be6ed8`.

- Change: Staging connector upgrade: parse on the build agents' bash 4.2 (#258)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7880d51210c4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7880d51210c46b996070f8d8413c02bd284bf6b2)
- Changes since 0.0.0-develop.503: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/98014b3200cd75c9fdc018143a39a622290b8590...7880d51210c46b996070f8d8413c02bd284bf6b2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-266@sha256:feae223e997182d8507a902c680f812256ca34a49e3f4f500dca6f3710932148` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-266@sha256:eca573befd47fc76888682d8719bfc84349ec1d45dcdaff6939757a71ff2bc86` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-266@sha256:bd3e8ec6f63f0534599698ddeef7d80fa76603bf6a568b2b19a2cf3a2b5be8ff` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-266@sha256:bd3e8ec6f63f0534599698ddeef7d80fa76603bf6a568b2b19a2cf3a2b5be8ff` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-266@sha256:f40d9599491d030de00b3875f90efb28902e72a5b6fed74a575aa3d4788e8913` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-266@sha256:85156a5fd5c605538cf8d4dd8232797b9d87ba1bd316a532b3381994468ad967` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-266@sha256:5b3bf8199becb1320d78527d1b6682afc6c0cee2ec0d83ddb6f4fb3f8805f5f8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-266@sha256:0fd057d3c61bf32e25f86f6366fce9b007a9293988c2b03100b298e5e8a70e17` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:a4d2d6bc6983c9d43e0b065d1495a7188aa0114067bd3c30ced06ace9a0ec76f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.504.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.503

<!-- source-commit: 98014b3200cd75c9fdc018143a39a622290b8590 version: 0.0.0-develop.503 -->
Published 2026-11-09. Archive SHA-256 `943d2e5baa113785cf3d238dc9da4f1f4ed406775294e6e47825dac0b7ba9b7e`.

- Change: Accept the farmer.profile.updates.v1 event name next to the three older names (#259)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@98014b3200cd](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/98014b3200cd75c9fdc018143a39a622290b8590)
- Changes since 0.0.0-develop.502: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4875c5686ee221a34bbbbda888521b4ff9673751...98014b3200cd75c9fdc018143a39a622290b8590

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-265@sha256:100fb98115826ea262b4441ec9fa7786a0c5f1da8ac76929e7451576849dce34` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-265@sha256:c399188596e1f3cec25332efd1abd7a74818f81839e261b670d8373cebe5c604` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-265@sha256:820dbd70ec0255162fd5ca94eb5ab2eff68b5514762c4edc458a5fdd89daf575` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-265@sha256:820dbd70ec0255162fd5ca94eb5ab2eff68b5514762c4edc458a5fdd89daf575` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-265@sha256:8532eedcb74258b0eb828b831496a4cc89517183c0ccc540e88e3c49765a4779` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-265@sha256:851f3a90d0373943fe52459da522978d576a6a8be333be8d566b9ff91e8207ee` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-265@sha256:bdc73a808207132ce5c09987b37cd1a398d8486115d76e76bd7bb863886fa42e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-265@sha256:0a9babd10f978770385248c7960bbd152be066cae26356df8465a92af8ca94df` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:8d7163fa174a19eb7986d5f9401d11a9f33e326ebdf3d46b8128322b79518b9a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.503.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.502

<!-- source-commit: 4875c5686ee221a34bbbbda888521b4ff9673751 version: 0.0.0-develop.502 -->
Published 2026-11-09. Archive SHA-256 `15673d6748379496610396db99e837fd83e39504abfc766ece057f63ac620904`.

- Change: Right-align and group every number widget in the crop register (#256)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4875c5686ee2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4875c5686ee221a34bbbbda888521b4ff9673751)
- Changes since 0.0.0-develop.500: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/97e9a92e1fb86f20019efb1241102554074d2826...4875c5686ee221a34bbbbda888521b4ff9673751

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-264@sha256:6e01e8c48df3d2c7157921f91fe57134082aba542ff3e19c19b5f08f702b2c41` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-264@sha256:865f3f0258fadd1980ec7c31658f9bc4756f54c82169889db34fb6aa38bf2669` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-264@sha256:219447fa5d01fbd63fb16a7df04b12b78432d118d5f6800f5bd5172fbab1432e` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-264@sha256:219447fa5d01fbd63fb16a7df04b12b78432d118d5f6800f5bd5172fbab1432e` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-264@sha256:c373ee24ba99893894180710f2aec3e8767addee68b14d50e3be239c69d342ad` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-264@sha256:f947a8e4115740e6caa307a0f153036efb007fcddedc14702511272cf3203ad3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-264@sha256:ce54c1733a1ed028f2a7ebc0d0d64a26ba257490e5eb16daae5e0beed9cc056b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-264@sha256:dab21bade2c7e15d6f4208d88b91f1e3e4758bbf635138f4608a0f6bf6e7d161` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:8eec376e37a164fe267f90f5cf6710ea88bfb0cd51e25922601c8448e8b97765` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.502.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.500

<!-- source-commit: 97e9a92e1fb86f20019efb1241102554074d2826 version: 0.0.0-develop.500 -->
Published 2026-11-08. Archive SHA-256 `529c882fc314ea5f8faf8d6a60725e726f7909fc707dc27b95507e4bacfff1e6`.

- Change: Operator job: a parameter to accept a deliberate connector chart change (#253)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@97e9a92e1fb8](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/97e9a92e1fb86f20019efb1241102554074d2826)
- Changes since 0.0.0-develop.499: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5287a40657f0b711cfd511ad809af7bc822c3dfd...97e9a92e1fb86f20019efb1241102554074d2826

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-262@sha256:b5443b0e56c10e288200c21789dbcfe0ef2bd0ac7f24d59f1c740dc5197bd0b7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-262@sha256:3a0b820e2ab6d44e9e3a69e8602a9f0d3f47d6949640bdfa8c77b3419f9794b8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-262@sha256:eb1f5ddd05fad9a63f0cae4655428a7c46c5c95c87e254b7b27090cf661cbeee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-262@sha256:eb1f5ddd05fad9a63f0cae4655428a7c46c5c95c87e254b7b27090cf661cbeee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-262@sha256:c79eb58105666e937558f43724c12bcf617890b99524aabe2e1c309aecd50864` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-262@sha256:8e656d962a466803f02dc43442aac79cf73832b207149cd159080c25eeba3b57` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-262@sha256:f2eeada6551ff6be1b1b3d4edf07914b1e50f33b7679c53aa05392d4c86d593c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-262@sha256:2dfde9e664de3d1a8f61a8149daede9889e57e3914703d163027046693218739` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:77e5859ab4b343b897b0d6cfe3c84220e27a6261fba8acf9204e4b0d7565af8c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.500.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.499

<!-- source-commit: 5287a40657f0b711cfd511ad809af7bc822c3dfd version: 0.0.0-develop.499 -->
Published 2026-11-08. Archive SHA-256 `9f4db2a252aa60eef4f6ae714b9a88356b2b54b1d43054a20a9d117983ed2122`.

- Change: Wait for every table the crop reporting views read before applying them (#252)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5287a40657f0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5287a40657f0b711cfd511ad809af7bc822c3dfd)
- Changes since 0.0.0-develop.498: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e1fa219edac4535eaf399e132fdba11b3bf27c7e...5287a40657f0b711cfd511ad809af7bc822c3dfd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-261@sha256:3923ea486955142fb3523f5c59474f99cd1dba899622de6f05e1fee9e9bb4c92` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-261@sha256:da43e16378e99d31296aadf3b67dab0b656b06c99e92b51284278ab84b70a09d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-261@sha256:04931900e042919e63f7419adf176d20fb5f7db00321cf37dd6b503a380f72ff` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-261@sha256:04931900e042919e63f7419adf176d20fb5f7db00321cf37dd6b503a380f72ff` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-261@sha256:0c8fe909264abf6bf653deef9848cd5aafe538f494f2014c5525811bb722d675` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-261@sha256:4e532ac2b307aa9313e086a41631ab076242c3df7b8535a821ade5eba77c6225` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-261@sha256:e3c90a234ea1c28e6a174912a14f1b1d6cf01cb643681d00e7523626ac4992ac` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-261@sha256:947d50fcdaf0987c670f6cac7986fab620052f7885e02e06ee7ca1deff657f6a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:2bc6e2ebd03ebeaad0cefcb0b6932ac742764215977b028f3b2d32c176e2b3e2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.499.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.498

<!-- source-commit: e1fa219edac4535eaf399e132fdba11b3bf27c7e version: 0.0.0-develop.498 -->
Published 2026-11-08. Archive SHA-256 `f9c0410e2a7b8f7f79e30cafc1f7df9ddc5662b36e334e99f3fb9571c3c3b990`.

- Change: Seed renames the Farmer-reference tables before it writes the archive (#251)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e1fa219edac4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e1fa219edac4535eaf399e132fdba11b3bf27c7e)
- Changes since 0.0.0-develop.496: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/bad56edad2ed14027813f8a553db2cace1c57fe3...e1fa219edac4535eaf399e132fdba11b3bf27c7e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-260@sha256:cba23ac0247fc39303214d8f0e10a94ff3ea0a3f8a5abb951cd9769cd195d9cf` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-260@sha256:095a0a7147e794599c6f1934bc2a2e8037aa7bcd87f91edea8859a0516c3a246` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-260@sha256:8e7197616ae2c7bbecd4f0790fe8e6e261d55e15266c5be230b544b4ad0f79de` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-260@sha256:8e7197616ae2c7bbecd4f0790fe8e6e261d55e15266c5be230b544b4ad0f79de` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-260@sha256:765ddf5f05e8a6f1a27ebedfe1023e97c4a07c907384300f76048454f3f95809` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-260@sha256:f474f32adedd629860465a6aca9effd7a32c3266133d3f656c9106ecc04581a9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-260@sha256:c6f859de3e83bf6f2b7b3d049091507fb13b559ef53241cfbf9d0523e3986150` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-260@sha256:cb9355c783e264a8245e9704ec41bd0fef0821dcaa6a3424607dcd65b9c42955` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:8955d245a35ce467a54520175199ba9c9946c49f31722b82d0d52b45dfaa2425` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.498.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.496

<!-- source-commit: bad56edad2ed14027813f8a553db2cace1c57fe3 version: 0.0.0-develop.496 -->
Published 2026-11-08. Archive SHA-256 `c28275cbcfa00b2c3f1b0e2d670b398c88f758c36bccd7038ba1813e98c64364`.

- Change: Upgrade the staging crop connector to the registry-connector image from the pipeline (#246)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@bad56edad2ed](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/bad56edad2ed14027813f8a553db2cace1c57fe3)
- Changes since 0.0.0-develop.494: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3ee052a6b0de1c3f3483538211f9983c71ed55d9...bad56edad2ed14027813f8a553db2cace1c57fe3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-259@sha256:3af039dd6d5c800b9a1874e607c76e2997454ed33a3060578ff2f1e7d0c78e32` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-259@sha256:6244496edce112cf9d2d54d1236cd6b7e106f9b6168d25d24385c6d835997fd3` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-259@sha256:973cce34830c7cd3f9542ee334087b399529acfc150191dfa724a7c6590746b7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-259@sha256:973cce34830c7cd3f9542ee334087b399529acfc150191dfa724a7c6590746b7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-259@sha256:4d355d67d612c2b481ebec3fc0dce52ec2070d8668fb0e8b3ece95821148000a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-259@sha256:d6a6ba154edfc975282d32c6e2aa2f9108615205cd8b0b0c3748c3fd8f3fa3b5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-259@sha256:b195269d39429c7c207cb95b8642292ad7a9d9404fe21cd1d792c0c8f4f302e2` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-259@sha256:3ebcd40a7ad167fd109617e45f8e786e9bb016909deaf56dfe6238c23ecfc257` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:6e17fbd42f233daef48ad671bcde54dfac2dbfa736bebf1b1238dbac1552ff97` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.496.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.494

<!-- source-commit: 3ee052a6b0de1c3f3483538211f9983c71ed55d9 version: 0.0.0-develop.494 -->
Published 2026-11-06. Archive SHA-256 `1f5b971e44603d9958d236edf9b384247929b12d760fe32b9c689da97cf9dabb`.

- Change: Crop chart refreshes its own ECR pull secret and stops loading seed images (#247)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3ee052a6b0de](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3ee052a6b0de1c3f3483538211f9983c71ed55d9)
- Changes since 0.0.0-develop.493: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4a4c2fa3a91e9205cee3e8950af638ec2b1004d7...3ee052a6b0de1c3f3483538211f9983c71ed55d9

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-258@sha256:d3fabe065f95a1d02d10733d557fcfdff87487a5c851812e67b73437ff291875` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-258@sha256:3217a3a89730711962021f0410a6c3a8697f3f8f615f7f9179151cb11891f87e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-258@sha256:cd91fd28780d48ba827dbd860e913d3ecb734839e830afcf2f5a3171b2846df5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-258@sha256:cd91fd28780d48ba827dbd860e913d3ecb734839e830afcf2f5a3171b2846df5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-258@sha256:10efd0a030e388344a71ada7d2e10d890f7e1b96fede3522023cb65f53ae5069` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-258@sha256:77e38563e1bceabe7528aae3b5d4b482f925557198fb4288e2d644fde0f829da` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-258@sha256:b640a620029f8c44a1d1ad216c6b8811ba6d6f4dbba4adb0a343b0bf4efdc7e0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-258@sha256:228dc21694adde6ac4d122551aa9129191e0a6abb505dc980ba004fa190f61d1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:f52df392e9f71f32d0a4810e7a1eb244f772732f86dc7593f96de2ac07269843` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.494.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.493

<!-- source-commit: 4a4c2fa3a91e9205cee3e8950af638ec2b1004d7 version: 0.0.0-develop.493 -->
Published 2026-11-06. Archive SHA-256 `d9aebefd1cced331a053b47fd4508cd07dddd9b158955e3eb66a328de4607c02`.

- Change: Declare crop connector definitions in git and apply them with a Helm hook (#245)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4a4c2fa3a91e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4a4c2fa3a91e9205cee3e8950af638ec2b1004d7)
- Changes since 0.0.0-develop.489: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/deabbfe47dca3509099d9e2b2af94a017c50fa44...4a4c2fa3a91e9205cee3e8950af638ec2b1004d7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-257@sha256:b27dbe6a8bab4dc7348dcbc036dbeb393cedfe339c5de167815b5657a1caf09a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-257@sha256:97c65e03be801aed35e201d91951f99dd1738e552c0ea2808c44b6cdec6bd285` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-257@sha256:d3e499f3e3acec9dc7b7c8259f5a30faf89bc5e067c0dcb5b4acb7a5bdb3121a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-257@sha256:d3e499f3e3acec9dc7b7c8259f5a30faf89bc5e067c0dcb5b4acb7a5bdb3121a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-257@sha256:7c592d594abc4edf721114e8c9df1a1b679a68d3d1371b03dcff533475babacc` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-257@sha256:00ca2509339f3f477f4953cab123645ebc30685352014d5d19c232fef92f5e5b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-257@sha256:d2f8116ec0691fab359d028c4565648f3c64db39b522c0a881f64714eca52f1d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-257@sha256:e1e1b3168e666605ae1e284ceff130606c253cd98578050be19e53cfbdf6dd1a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:af689fdb8e5d073b7c1f03d17404e5ee2d8b4d67c3c89963d22f1cd80f0eb3fa` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.493.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.489

<!-- source-commit: deabbfe47dca3509099d9e2b2af94a017c50fa44 version: 0.0.0-develop.489 -->
Published 2026-11-06. Archive SHA-256 `9831c87dae764bc62de0db2b63f155ecdcb20b6c22d215ef9e1c2bb892fba7aa`.

- Change: Run the browser tests on Ubuntu 24.04 (#244)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@deabbfe47dca](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/deabbfe47dca3509099d9e2b2af94a017c50fa44)
- Changes since 0.0.0-develop.488: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/fbe5a37e41f2e7a98ed9283b4825a0a5b4be6f4c...deabbfe47dca3509099d9e2b2af94a017c50fa44

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-256@sha256:0f5f1e74fad726d4709945c5719b10078b02b6c5e41b2081f23c3467fa94a992` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-256@sha256:8bb5e557cb651ff41e282b5d3e370becb26b2c76377a419b55aff0c21bcafb9d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-256@sha256:42a29700419ea5ca751cfffcfa572785941f4b95bbc87ed458663f04fb5871d7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-256@sha256:42a29700419ea5ca751cfffcfa572785941f4b95bbc87ed458663f04fb5871d7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-256@sha256:c1a0d4387c6b054f5989084acef5fc193cd328cd51b4ca49dd3fbde4e5d21f53` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-256@sha256:fbedb507075c91ef201dc623e297fd7586d7c44875c8187d15cbbcd965823de6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-256@sha256:380f6e9421dca37e7ace9fc3b60590199eb3ddc7b092abaffd6c3dbe4a877114` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-256@sha256:53681f7fa1f6267ec63daf4e4f367590a034bb14dc544cf8d59c1f27508e192f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:480562cd9d1fd5ffdd87142554d4e33cfd249e581a4119ff2be416e4e8fb31de` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.489.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.488

<!-- source-commit: fbe5a37e41f2e7a98ed9283b4825a0a5b4be6f4c version: 0.0.0-develop.488 -->
Published 2026-11-05. Archive SHA-256 `2dfcfcb93ca0c71ea8cfbb7ceb8d2537fb4ad5e2beb38e5122e31852f5afde9f`.

- Change: Merge pull request #239 from asmitonweb/use-pack-codes-for-growth-stage-and-severity
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@fbe5a37e41f2](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/fbe5a37e41f2e7a98ed9283b4825a0a5b4be6f4c)
- Changes since 0.0.0-develop.485: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/51d9894158b1b857e9573d927964a0c2f5a86bab...fbe5a37e41f2e7a98ed9283b4825a0a5b4be6f4c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-255@sha256:383c77d877c8bdbe38d85d6a099ee5b4763fca5e95b15954d2c26a78d1290e11` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-255@sha256:eb03adfffa98c300b269d27ec4cbdb2c0f1dc5baa0720eb4034a7ea9a1a7e583` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-255@sha256:9214470ac064d48575997cd1a392dffa8cd328108bb3a3c29ee5e5b527377c61` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-255@sha256:9214470ac064d48575997cd1a392dffa8cd328108bb3a3c29ee5e5b527377c61` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-255@sha256:24018e6c0d16fa4bb097ce3cec6ed6bf7f4672ef04039c720c4a1c812090048e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-255@sha256:ca0e2a791cde08f2e9796d6504640e783251c8bcbeef41cd7375c2431fb9cfa5` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-255@sha256:9db3c37c0731cb16bc0aecc26237cdf25a8b7ecb9f3a16c850502683069f128e` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-255@sha256:539614853774fe6ed2a947055f3cb2f512f0c9c594cd83227ce869442f17108d@sha256:397cef051fa9e4dc67262986363edbc91844ef23b85dceefd1024b3f4d15a782` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:bb332012424bf0bf5d54fdafaa6354b4479608fa8d4172896d7691f13ce7c622` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.488.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.485

<!-- source-commit: 51d9894158b1b857e9573d927964a0c2f5a86bab version: 0.0.0-develop.485 -->
Published 2026-11-05. Archive SHA-256 `b64af267a5c603d7bb187b6eff628d72410005471908e8eb844c6636a47ccc8f`.

- Change: Merge pull request #235 from asmitonweb/record-staging-history
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@51d9894158b1](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/51d9894158b1b857e9573d927964a0c2f5a86bab)
- Changes since 0.0.0-develop.469: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/e591be837fade714691def40905eacb39e6f42d4...51d9894158b1b857e9573d927964a0c2f5a86bab

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-253@sha256:1464abb0a75efc508bd41020d348723315442db697f7777875ab2fcef9bea8ca` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-253@sha256:45174ab70ddda5775ec8cadbc68d68cfc6576efb83d514e99f48c64078101d7b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-253@sha256:9c2b4e5e17d93d1a5a76fa971250d333963582e6330401570373eca73073e384` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-253@sha256:9c2b4e5e17d93d1a5a76fa971250d333963582e6330401570373eca73073e384` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-253@sha256:9606ad96110f79eb13675741e067384ce5de320ae89a075043686736f7871aae` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-253@sha256:0a3887b60ca84db33824be9458b67bf510f9df77af37d80a241672d304f1ff08` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-253@sha256:5b18400399c3a09e8bf13acb40a1d84af32edd0900597f37c1f6ec02bd40e3e0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-253@sha256:1cdc73b004c02e7d7902be03d901788e46d5781ad55792c53c1473ab5515c93a@sha256:397cef051fa9e4dc67262986363edbc91844ef23b85dceefd1024b3f4d15a782` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:b1a283783430fcd105da6997357dd93c1449d40656d254bfa3610e44c8c21387` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.485.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.469

<!-- source-commit: e591be837fade714691def40905eacb39e6f42d4 version: 0.0.0-develop.469 -->
Published 2026-11-05. Archive SHA-256 `542faac61a6720114a13a884d7be469643a4106d69953928009d423e5c3a5e35`.

- Change: Merge pull request #234 from asmitonweb/promote-staging-without-rebuilding
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@e591be837fad](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/e591be837fade714691def40905eacb39e6f42d4)
- Changes since 0.0.0-develop.467: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/791c66f9d0081c29641f6396581d7b9d62c2078f...e591be837fade714691def40905eacb39e6f42d4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-251@sha256:b3024a94ea05a2a5dab41a4cd6f91e951ee4f53a10372df9981c1fb15ad1a6aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-251@sha256:b3429e93a61de61bd72977603fde2658ea21db3fc932ebfe6afe3c9f0a7d6b99` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-251@sha256:ffc6eac9dc039e7965881d03b77eb01dc32ea35d4812ba9145c3cd60a384d025` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-251@sha256:ffc6eac9dc039e7965881d03b77eb01dc32ea35d4812ba9145c3cd60a384d025` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-251@sha256:ea73dfa94d197b9907a848f4ff8d3cbf44fd8a7910fe1dd9268640f68f7e9aa6` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-251@sha256:6caa12094505ddcf04d284c8737e47a7d3b95074c64dc83c229bb84177a89476` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-251@sha256:9f880764019a211eb2b50cd401a85c95c7e9accc481c9c575120183cd28afaac` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-251@sha256:599b6117db90c6d68842cd08e7d6a551cbd76eef9af6cd539eac28f8ca732a8f@sha256:397cef051fa9e4dc67262986363edbc91844ef23b85dceefd1024b3f4d15a782` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:dd2a9f31250ea0499dd4c9a5d35dda66a35c3eb08d1a4fce98b3576ca4531934` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.469.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

## 0.0.0-develop.467

<!-- source-commit: 791c66f9d0081c29641f6396581d7b9d62c2078f version: 0.0.0-develop.467 -->
Published 2026-11-05. Archive SHA-256 `e957a78f5ff9c68235f0ac121f8197edbf3ffe79eec115d1bd112435e8d2021a`.

- Change: Move the Crop chart into this repository and deploy the chart each build packages
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@791c66f9d008](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/791c66f9d0081c29641f6396581d7b9d62c2078f)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:develop-246@sha256:9e7e5ea1b13bb2be3cbbe033b01b99de24c1bbbbbb0db821b4d1807327e3ab0c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:develop-246@sha256:cbad0bfd8647b24f15a24f05480386466760ed0888b249f85247a63bdfe7ceef` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-246@sha256:c4b23d51503c8531377afae17cc92739fbffe069abb89d1f58cf728b787310b2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:develop-246@sha256:c4b23d51503c8531377afae17cc92739fbffe069abb89d1f58cf728b787310b2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:develop-246@sha256:2091e56f1c54ba59994611b8024a204d383be7596edfa4723d637d6a85e256c9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:develop-246@sha256:ce7e414e89fc981bc508cea702c15f187e54dfc63c4f288ab52f89f6d0217944` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:develop-246@sha256:0321540de125146a88bb2c4d937888a74e5eddc9b205330a0e246969368dfcd6` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:develop-246@sha256:297a7f704d80e56b9eedd784b728c272af138ce0ef781597e9f347751a63b047@sha256:397cef051fa9e4dc67262986363edbc91844ef23b85dceefd1024b3f4d15a782` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1027e7775505@sha256:dbf8bd31ed64a7a77459662958d4583443572baf3265c7d812fce9fe09646304` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/develop/openg2p-cropsown-registry-0.0.0-develop.467.tgz -n crop --reset-values -f environments/dev/values/cropsown.yaml --wait --timeout 15m
```

