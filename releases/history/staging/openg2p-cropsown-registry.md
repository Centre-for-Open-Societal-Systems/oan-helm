# openg2p-cropsown-registry: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.28-staging.46

<!-- source-commit: 14d674baed2aa18ccfc5cba82f32f59af7e09b52 version: 1.0.28-staging.46 -->
Published 2026-12-31. Archive SHA-256 `3fd6b5b1161b3331d5b19e3b5c0a07dc0d66f1b6beec865282268732ffc4660e`.

- Change: Keep every key of a date typed after the date message (#615)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@14d674baed2a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/14d674baed2aa18ccfc5cba82f32f59af7e09b52)
- Changes since 1.0.28-staging.45: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff...14d674baed2aa18ccfc5cba82f32f59af7e09b52

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-staging.46@sha256:2218e2d458f8ed1e49fa889454df96354196f5202f91c7842a9c4c7fb3c69df1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-staging.46@sha256:061c409c4b9223c6152809e873b5ef99f6d50ceec24cfa89e40fd3d840f6b413` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-staging.46@sha256:6397d271c8ea327b0602889e14d128ea18b95f9311c56f5a5dd376eb683986f6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-staging.46@sha256:6397d271c8ea327b0602889e14d128ea18b95f9311c56f5a5dd376eb683986f6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-staging.46@sha256:e4906fea048f59d8da553c3da0a1aca59401185c56be696a3fd49e59dfca322c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-staging.46@sha256:682eff89198f42ff9aa1f963c1033bb1b731fc97d2eb472a6cf0caf87bc1e544` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-staging.46@sha256:53e97428404b76ad856619513a7503bffa612c7038ecc892eedd1deaf9bc8626` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-staging.46@sha256:8eb18ed88b219eb0be7ac74f86aaa541d1056170545a04a7987fa9aae6d2ea2d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-staging.46@sha256:b290a9da6c34ab185c813ee89c51add06690f7f48e05ad72df5865efd3caded8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.28-staging.46.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.28-staging.45

<!-- source-commit: 1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff version: 1.0.28-staging.45 -->
Published 2026-12-30. Archive SHA-256 `785905d4d1f844be9e85228befb8d2eb839dfe2a4515d817acac89dbe221e825`.

- Change: chore: bump release version to 1.0.28
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1f9f0602e1ce](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff)
- Changes since 1.0.27-staging.44: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/79cb578c943c9772256c43ec50324c33e8f0c24b...1f9f0602e1ce1e1a6759e7ab974576cdbaf9cdff

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.28-staging.45@sha256:1de23128d3b353ff71ba2242205e374a49abe8f951bc12d9406ad789d234e0e5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.28-staging.45@sha256:0ba1c7eec3658bbd62676121f39b97dbcc507c12876d675e761c56ab5e05020f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-staging.45@sha256:442950be263307b162aeea8bc716f4b0d135336270de82fc79fd4b06bbd2d8e7` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.28-staging.45@sha256:442950be263307b162aeea8bc716f4b0d135336270de82fc79fd4b06bbd2d8e7` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.28-staging.45@sha256:4636a3ff06da63035a97e2b86f33da755b3b01a40a7350ed4e62b6398b78ecf3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.28-staging.45@sha256:4591e2da9040f9ea8a8406e974ab48a51240754c3c2490fe5433c4b51f23c783` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.28-staging.45@sha256:a1da631bbbdc5d1b61fa25f2f0d0a0cd3a20699e5b9d79e0a350393d5fa2aa2a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.28-staging.45@sha256:3f3bea1c357d4f656d2d52246f5ed4468222f82f603c3e2b2f07124026d269aa` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.28-staging.45@sha256:c6b17113631d6f48c6f1264ec25ef90ef05de21347b19774f64fb92a32ba8d47` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.28-staging.45.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.27-staging.44

<!-- source-commit: 79cb578c943c9772256c43ec50324c33e8f0c24b version: 1.0.27-staging.44 -->
Published 2026-12-29. Archive SHA-256 `d4476dfee848a6f0839269453b5efbf19474f95cd0b46827c587bce695a0678e`.

- Change: Verify celery worker and beat import the intake hook in Images workflow (#468)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@79cb578c943c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/79cb578c943c9772256c43ec50324c33e8f0c24b)
- Changes since 1.0.26-rc.4: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/84b6ae2af3a306d837f5e7262c8721f1ed619fa7...79cb578c943c9772256c43ec50324c33e8f0c24b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.27-staging.44@sha256:8c9e56dea68cdf39e99124bf743d2400c3f843d78da46ed3359066c6e9ccaaef` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.27-staging.44@sha256:aec532ccab268e47e974eb060d69e43ebd761ee3baaef188e027145e56ce25ef` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-staging.44@sha256:a62919d9ca370ac389260b9fd9e008178938f9c5087cf010fd4b0290f7c8e038` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.27-staging.44@sha256:a62919d9ca370ac389260b9fd9e008178938f9c5087cf010fd4b0290f7c8e038` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.27-staging.44@sha256:400b3d28ccc70daaaa4aabb15cf77a067ffdedfa5366df2cee539d18f850e9b5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.27-staging.44@sha256:5c2fe347cef5c50346350a0e69dc0bfb3e0167d8fbc067b33dc98554f8c7a4c7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.27-staging.44@sha256:6a2df9f362d8cdf32957a8457e2d6fa715e176218698a06862e569a9ba9a3bed` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.27-staging.44@sha256:e4262276b5abc478578e2c49069bbbe3b8931247eefc50874853a89b34c8903a` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.27-staging.44@sha256:41102da2856a7ef225eb72ce48f2d109f8f34c6ca867925f766840a7bfaeff02` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.27-staging.44.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.26-rc.4

<!-- source-commit: 84b6ae2af3a306d837f5e7262c8721f1ed619fa7 version: 1.0.26-rc.4 -->
Published 2026-12-28. Archive SHA-256 `bd6d9666c5711ef96bd0777c787fd51facb55f9afecd075420d7557184d5a185`.

- Change: chore: bump release version to 1.0.26
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@84b6ae2af3a3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/84b6ae2af3a306d837f5e7262c8721f1ed619fa7)
- Changes since 1.0.26-staging.43: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/84b6ae2af3a306d837f5e7262c8721f1ed619fa7...84b6ae2af3a306d837f5e7262c8721f1ed619fa7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.26-rc.4@sha256:146e775a33682b25cf0a09f714b913d1a126e6bcda60b6eae61678a9d702e844` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.26-rc.4@sha256:746b3000cf88c7dc8df96362ef2abc0c13d5591270ca4add65d813309abc9027` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-rc.4@sha256:08e82dc5d06aab19f123d4c94504f708a8a421559cba37d95307e1c9bd44acd4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-rc.4@sha256:08e82dc5d06aab19f123d4c94504f708a8a421559cba37d95307e1c9bd44acd4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.26-rc.4@sha256:ca706bda2e941ae30217b1a0a1dc1e0317f12404352b1d49086f1d8aa97220ab` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.26-rc.4@sha256:f4f674309937ee9d5d6e2633ecea3193bf2f4131a49a20e0780f64d1ac6b33fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.26-rc.4@sha256:94315af23c822eb722276c9d870a526fc0420f9670846e6fd7f8ff2729808f50` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.26-rc.4@sha256:d135d002bfa7ad32aaf3d6ea72e316435ca7884117c3e0319e99b9d2f7ca3b83` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.26-rc.4@sha256:8092c7704e9adf2e427813e2680a73d45b725d5b76f102b0d334051d8084ac3f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.26-rc.4.tgz -n crop --reset-values -f environments/ati/values/crop.yaml --wait --timeout 15m
```

## 1.0.26-staging.43

<!-- source-commit: 84b6ae2af3a306d837f5e7262c8721f1ed619fa7 version: 1.0.26-staging.43 -->
Published 2026-12-28. Archive SHA-256 `3a4b8cb07f325bf2183adc4be8b2a368362dd6c8a26a1c2103107440e3a95be1`.

- Change: chore: bump release version to 1.0.26
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@84b6ae2af3a3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/84b6ae2af3a306d837f5e7262c8721f1ed619fa7)
- Changes since 1.0.25-staging.42: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/161fb95b7a430d3d26dbbe5b8ac69163e923f1a6...84b6ae2af3a306d837f5e7262c8721f1ed619fa7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.26-staging.43@sha256:146e775a33682b25cf0a09f714b913d1a126e6bcda60b6eae61678a9d702e844` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.26-staging.43@sha256:746b3000cf88c7dc8df96362ef2abc0c13d5591270ca4add65d813309abc9027` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-staging.43@sha256:08e82dc5d06aab19f123d4c94504f708a8a421559cba37d95307e1c9bd44acd4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.26-staging.43@sha256:08e82dc5d06aab19f123d4c94504f708a8a421559cba37d95307e1c9bd44acd4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.26-staging.43@sha256:ca706bda2e941ae30217b1a0a1dc1e0317f12404352b1d49086f1d8aa97220ab` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.26-staging.43@sha256:f4f674309937ee9d5d6e2633ecea3193bf2f4131a49a20e0780f64d1ac6b33fb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.26-staging.43@sha256:94315af23c822eb722276c9d870a526fc0420f9670846e6fd7f8ff2729808f50` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.26-staging.43@sha256:d135d002bfa7ad32aaf3d6ea72e316435ca7884117c3e0319e99b9d2f7ca3b83` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.26-staging.43@sha256:8092c7704e9adf2e427813e2680a73d45b725d5b76f102b0d334051d8084ac3f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.26-staging.43.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.25-staging.42

<!-- source-commit: 161fb95b7a430d3d26dbbe5b8ac69163e923f1a6 version: 1.0.25-staging.42 -->
Published 2026-12-28. Archive SHA-256 `c7f6cd412a9a8b3cc27289cfeeb993926b66042dbcaab72d20d638434d38dad1`.

- Change: chore: bump release version to 1.0.25
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@161fb95b7a43](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/161fb95b7a430d3d26dbbe5b8ac69163e923f1a6)
- Changes since 1.0.24-staging.41: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8670b3279dde498e6faf232ab1b5bded21aa5fac...161fb95b7a430d3d26dbbe5b8ac69163e923f1a6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.25-staging.42@sha256:5e6565c3bb5f8bbd2891fd903c162e46cec81b219184b9edfa6247f29d30c55c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.25-staging.42@sha256:7e40caa962b4cfec0c195ec16a7727d9952aa968584d54dc4ca86152a27af7fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-staging.42@sha256:9ec2442f83fa46ca45dddf3dff4c5c99558fd71bdbeab49a053017a3bf90c8d1` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.25-staging.42@sha256:9ec2442f83fa46ca45dddf3dff4c5c99558fd71bdbeab49a053017a3bf90c8d1` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.25-staging.42@sha256:0ae171d32c0f9f4b294800e1090253593520bbff845880d0ef2e48b763ff0227` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.25-staging.42@sha256:db3a2b43da6ada0bab64b7fa79ada296006be57d34b835b31697b9ccba24616a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.25-staging.42@sha256:9dfa9bad97539c8f4246ba3a323f1c18c0d3f31e7228f51cf8d9e13fbb75247d` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.25-staging.42@sha256:4f76c6f5f29e19b41a9a5c2dd8fe05fe12cbc31719383806777220c1859a3b5b` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.25-staging.42@sha256:c1388655c3c5814d9d00eea83c68bf78f15075a4e542b3cb983b259aee25df67` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.25-staging.42.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.24-staging.41

<!-- source-commit: 8670b3279dde498e6faf232ab1b5bded21aa5fac version: 1.0.24-staging.41 -->
Published 2026-12-28. Archive SHA-256 `7ff77579648834847244fedb309628fea65bb852223dddbd8de8979726494957`.

- Change: chore: bump release version to 1.0.24
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8670b3279dde](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8670b3279dde498e6faf232ab1b5bded21aa5fac)
- Changes since 1.0.23-staging.40: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2618486f51309d76bd285a8841f56e161bd8fb0d...8670b3279dde498e6faf232ab1b5bded21aa5fac

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.24-staging.41@sha256:e8a474358c1cb2577f8ba93f2f276f50d4b521f310073f77093431bd61b53eb4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.24-staging.41@sha256:783c68510e893229c3ca48cac1fa21d166279658b2903a52a90984eb656ef2cb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.24-staging.41@sha256:087340a1fa1cd1602234f3121dcaace8ba8a13688e8e1293b274b39aedb3325f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.24-staging.41@sha256:087340a1fa1cd1602234f3121dcaace8ba8a13688e8e1293b274b39aedb3325f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.24-staging.41@sha256:735ca0a318d09eff9cf4110e5114496c4749a36f46bca0a9371b4454b5d5d6f1` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.24-staging.41@sha256:9e6eac0622d66e1c74b32059a63d1c748478438af230750520d61d193b17bafc` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.24-staging.41@sha256:cd16af4cd277a03068ae981cf67388b8551838a14a9cd9e797c513c086c8f605` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.24-staging.41@sha256:d8b4aba440e64aed7efd9a5685a7a887504b62036ae7a0faeaf77e0d4658bbef` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.24-staging.41@sha256:6b4bb83eba0cc19dbdbbac2826aac4f982c152b452148928d0bd87c1080088fb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.24-staging.41.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.23-staging.40

<!-- source-commit: 2618486f51309d76bd285a8841f56e161bd8fb0d version: 1.0.23-staging.40 -->
Published 2026-12-28. Archive SHA-256 `f1e0be913c882457834dd5399f13aaab83169c6294444c7776484fb0166e9f5f`.

- Change: chore: bump release version to 1.0.23
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2618486f5130](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2618486f51309d76bd285a8841f56e161bd8fb0d)
- Changes since 1.0.22-staging.39: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1fb606115fe6952ea9cd4815def21d16c19892e3...2618486f51309d76bd285a8841f56e161bd8fb0d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.23-staging.40@sha256:13530d2949a553c68a2c7ecf4387c094ee026f01ac2939961f3512961bb454e1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.23-staging.40@sha256:76d6fc97f2cb8cd65df57efca5f9f301c2ae1d4d4c277cc2a2aefb463fbc2975` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.23-staging.40@sha256:02e9a585b116fca9a3aa7935b0c1fde641dccf8f10d5d70339950f1a44301200` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.23-staging.40@sha256:02e9a585b116fca9a3aa7935b0c1fde641dccf8f10d5d70339950f1a44301200` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.23-staging.40@sha256:d4a4c5be750db98b430e978496a0d09863582a68be6dd5ea491d5d61889dd798` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.23-staging.40@sha256:f639daaa908e5856842b97f6da18caf7f95d3b318e934aa13af2ae9646771228` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.23-staging.40@sha256:3ff9694da8691d27deda6c005935a3d168119b55af68c23e477adea5a54445a5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.23-staging.40@sha256:d89d2f67434476e77ce81fe0d39e444473c516a6f1da4027e0c9f33c92311a0c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.23-staging.40@sha256:8a26868d59c3470a5c6f86be2151d23abdb6bc98dc73f7562ac041923d74e843` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.23-staging.40.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.22-staging.39

<!-- source-commit: 1fb606115fe6952ea9cd4815def21d16c19892e3 version: 1.0.22-staging.39 -->
Published 2026-12-27. Archive SHA-256 `1b0b48ac15395bed8646620d86cfea93f1154501757f93e5426ee1e4efb7a9a8`.

- Change: chore: bump release version to 1.0.22
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1fb606115fe6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1fb606115fe6952ea9cd4815def21d16c19892e3)
- Changes since 1.0.21-staging.38: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d0b6693f6067e50fe444387b68fc235962682bf8...1fb606115fe6952ea9cd4815def21d16c19892e3

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.22-staging.39@sha256:ef5859a7a1be90a6f5f462e918475c804473ae625bc298d02bc985931321635a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.22-staging.39@sha256:f1ff09d79d01489a799899453316fafce14880db040c67514c251610bf1c335e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-staging.39@sha256:7bedddcc5954410e68d25b9505da30d691e705c0df72583f9b621d2c6252412b` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.22-staging.39@sha256:7bedddcc5954410e68d25b9505da30d691e705c0df72583f9b621d2c6252412b` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.22-staging.39@sha256:80eed29a9480e1ba283277c07a3a658c069eac6e5bdce4e53c4b68d8786b29d9` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.22-staging.39@sha256:050242369657a5fc06374c48527346f1860d681fca82ee8b29636bdb462b5a91` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.22-staging.39@sha256:1b3bdc1975a1ababd77d93173f70ff487995f62904243326d748061993566264` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.22-staging.39@sha256:245d21a304c4d9d362193668806f2a0055d573701aedfa73afe2c493055cac3d` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.22-staging.39@sha256:4830f8d3e6930ab16ba61e4d1026f12ef39f740c16cf3bb3b39dc508ac65daf8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.22-staging.39.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.21-staging.38

<!-- source-commit: d0b6693f6067e50fe444387b68fc235962682bf8 version: 1.0.21-staging.38 -->
Published 2026-12-27. Archive SHA-256 `320c30563ee5fd242cce2669939254da79d621209780af202cc833caa19bd376`.

- Change: Take the place of a crop record from the kebele name of its land (#551)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d0b6693f6067](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d0b6693f6067e50fe444387b68fc235962682bf8)
- Changes since 1.0.20-staging.37: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/3a307a264dda74e2e5dc83bb23b47f9155e24091...d0b6693f6067e50fe444387b68fc235962682bf8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.21-staging.38@sha256:27126b43e758d9ab6b0204c2cd6212c08894db03ce4ee021f4e1ff351e9b90fe` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.21-staging.38@sha256:40f1de36d443d3c2fe892aa14f89b77874596cbb600eb8188cfdc5bdfb6ba687` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-staging.38@sha256:24d332f12b408dd08e8b483945f3077c05cff47f82f4d212e9bbdd52fff48ab6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.21-staging.38@sha256:24d332f12b408dd08e8b483945f3077c05cff47f82f4d212e9bbdd52fff48ab6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.21-staging.38@sha256:556563ed2c7e6c511218a9ee92c40667975f13193d4e80df4c20f756c925fc1e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.21-staging.38@sha256:a300ec29807f32d0845889615369141c5f6a20bcda269b8977d2660f453f70ec` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.21-staging.38@sha256:0a64e98d594fc96938971b3af2066b87a579a0d7852ab28918a6ce85d21552ea` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.21-staging.38@sha256:5dbc32232178278d46bffe374943964eec13502f9d14e549e8e617a399c8e9fb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.21-staging.38@sha256:22b26f4815c07949eff6af47c1d942fa50d80257970225a7cbb6b66157f24841` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.21-staging.38.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.20-staging.37

<!-- source-commit: 3a307a264dda74e2e5dc83bb23b47f9155e24091 version: 1.0.20-staging.37 -->
Published 2026-12-27. Archive SHA-256 `79d73d2675c86bff003555618698a2bd1cd5a8d39fbc962271df505252402471`.

- Change: chore: bump release version to 1.0.20
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@3a307a264dda](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/3a307a264dda74e2e5dc83bb23b47f9155e24091)
- Changes since 1.0.19-staging.36: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4086776ff7cc74d488c4fd6e63ca78b35d937b47...3a307a264dda74e2e5dc83bb23b47f9155e24091

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.20-staging.37@sha256:a3a793788a2a752c392394410ed6c1f8bddf8596d12dde11b4fbd4e043319400` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.20-staging.37@sha256:b3147c2205790857fe315cc72029addb7ff06b9bd670046bfc49350af30458eb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.20-staging.37@sha256:0a95b5774bc96cc3e572f40bbe8413fdb235c3c5ca05688d2995e630b0333746` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.20-staging.37@sha256:0a95b5774bc96cc3e572f40bbe8413fdb235c3c5ca05688d2995e630b0333746` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.20-staging.37@sha256:3afb04ffcb9c6167b5c4e1f1a03bb338332f9125e3b3ea4a88028483a8d41349` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.20-staging.37@sha256:0a602ff2aa00bf9de65442978595f1536abe3939703d6627979e65259c90111f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.20-staging.37@sha256:2d796690d1b9311af85ba38b8c3a43b5baaba25f6abe4dd1bcc7d3f8c1a05ebe` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.20-staging.37@sha256:0dae2c7e5cf78b83a619c8282da3595f548364a04213276ebbef839d2f0b114f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.20-staging.37@sha256:c53475e87f5291cb68a71417963e74501600db0f4ac2e279b2c52fa18166d27a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.20-staging.37.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.19-staging.36

<!-- source-commit: 4086776ff7cc74d488c4fd6e63ca78b35d937b47 version: 1.0.19-staging.36 -->
Published 2026-12-27. Archive SHA-256 `1af33eedca092a0038f46d9e0f83d6d4152109ae84023496c883b98c0a6b8596`.

- Change: Serialize startup column conversion (#537)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4086776ff7cc](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4086776ff7cc74d488c4fd6e63ca78b35d937b47)
- Changes since 1.0.18-staging.35: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4506b0ab0792ddc2d15c0878447bf1c01e025f83...4086776ff7cc74d488c4fd6e63ca78b35d937b47

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.19-staging.36@sha256:72cfd64e7709ae8bffb806d7124d558cffb30f42905d3297d7b2be57699ef33e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.19-staging.36@sha256:51ef0d5602d3295c55dab0be6548d2b6d73cf710c37c2a616c320aa0b33a2c5d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-staging.36@sha256:7b324ba6ed46e07b3ac9ae57dd85bec90352c527a5005badd7080dcf48e8d5db` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.19-staging.36@sha256:7b324ba6ed46e07b3ac9ae57dd85bec90352c527a5005badd7080dcf48e8d5db` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.19-staging.36@sha256:efa87ffc64c2008db19ac99c2c82f25b5157def1ee59ac894986049b3f52a8a5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.19-staging.36@sha256:8438a390efa86e1c29c2df0337ff19aee9521f7eebf5b76162d42c99e0a7c5dd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.19-staging.36@sha256:e2932e3f2f34d467f9724426003e04623290b52a6a239c0fc3fa661dcb600e57` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.19-staging.36@sha256:edb7a299d92f659731266a68a7f168baa9d86378e862109fe23b68bdd7b34fd1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.19-staging.36@sha256:dcd9ca709928cd782197863b946e7841c306edcb6e33052082f499d4f895dcf0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.19-staging.36.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.18-staging.35

<!-- source-commit: 4506b0ab0792ddc2d15c0878447bf1c01e025f83 version: 1.0.18-staging.35 -->
Published 2026-12-26. Archive SHA-256 `42b5e02e9ea2cfe5ac444e5b0aeca78c7828067f83f577354681839c5e104446`.

- Change: chore: bump release version to 1.0.18
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4506b0ab0792](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4506b0ab0792ddc2d15c0878447bf1c01e025f83)
- Changes since 1.0.17-staging.34: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1ee3d5eced0346e5a38adc90554fc9f0eae8923b...4506b0ab0792ddc2d15c0878447bf1c01e025f83

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.18-staging.35@sha256:31da54a30aa6b69da36eb0b2b4e3231684edf14eaa060360a5ecac11ed6cd743` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.18-staging.35@sha256:b7e66102bdbb363b6a471ef6c524b46ec4cfc399d4eb8fea95e8f9feb14ecad0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-staging.35@sha256:e1b473bfdd2c5d5a6f0b32d0fe3297ee936d07bdb246805ab6fc165ce49a5053` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.18-staging.35@sha256:e1b473bfdd2c5d5a6f0b32d0fe3297ee936d07bdb246805ab6fc165ce49a5053` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.18-staging.35@sha256:81aa8bcd67755e238325845e096d4c38ae5b715fcc455bf0822762a9f8b8f6de` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.18-staging.35@sha256:7d241969df4be88606ee8394829f7653adef1bf846c76f27fd63218b83c4dffa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.18-staging.35@sha256:d536ae36539a9d3ee255ce413ac2d00d34a1067a1c8ea02d8ee44938daa3907a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.18-staging.35@sha256:99daf7acff03e3481a7df4d03078cdce946592e609e61ac5b89148f789ddc68c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.18-staging.35@sha256:8578d9d8ee020542ec682a5f25cef89c7cdede2babefc566defd9ac5e230117d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.18-staging.35.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-staging.34

<!-- source-commit: 1ee3d5eced0346e5a38adc90554fc9f0eae8923b version: 1.0.17-staging.34 -->
Published 2026-12-24. Archive SHA-256 `2760968afe5c3e6568a183e26e2ac6d25e6f77f4f69902c1a7235abf8a2981bf`.

- Change: List the crops of the chosen category and fill the crop's details (#509)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1ee3d5eced03](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1ee3d5eced0346e5a38adc90554fc9f0eae8923b)
- Changes since 1.0.17-staging.33: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c1de09ae2f1e26f88ce5ed5b526af6620ec50e86...1ee3d5eced0346e5a38adc90554fc9f0eae8923b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-staging.34@sha256:0cc58e9d51b4b86ccdce59b52da0c96ccefd43b52f89165949e37b6e34744e77` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-staging.34@sha256:0fb92fc8bfdfc8df7dad3ca53afa5e273a3c283706f4f08cce0ff3a9b6ebd4d6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-staging.34@sha256:62cce6b3e9fcca44baaf5320e190c78ddf0c653bd1cf7520b7b85472da402664` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-staging.34@sha256:62cce6b3e9fcca44baaf5320e190c78ddf0c653bd1cf7520b7b85472da402664` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-staging.34@sha256:c2744547ed6cd4dd5e130b33a28e71f6d4c01bbe449264c4f90c672cd192ec7c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-staging.34@sha256:53d366f56ef9caf2e59faa533ee8323b444f94403da2a88825adca4c818b1670` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-staging.34@sha256:0f3ff09d8836423633de0c49730b315a8a3e414f7afb230070e576acd2f1578c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-staging.34@sha256:5c88f61c9978aef4be161979dafc92ebef11446fbe9819ab28fe16835e52aa4c` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-staging.34@sha256:f600ed4eaa22e0fe12788c2d7aaf46d9a316408b60249afd420dc51446e2b8de` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.17-staging.34.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-staging.33

<!-- source-commit: c1de09ae2f1e26f88ce5ed5b526af6620ec50e86 version: 1.0.17-staging.33 -->
Published 2026-12-22. Archive SHA-256 `7aadb62c80d5ee869359670b4b64d961bad1ee6bdbe0118c4e7c1044142c6688`.

- Change: Stop the worker reusing database connections across its event loops (#489)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c1de09ae2f1e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c1de09ae2f1e26f88ce5ed5b526af6620ec50e86)
- Changes since 1.0.17-staging.32: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1f559de8608c470ab99d495bd1ef80ee92b961eb...c1de09ae2f1e26f88ce5ed5b526af6620ec50e86

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-staging.33@sha256:b2f15c10691277d4b4d010f381cd6684a98d9e03466f91679be6085d4815f8d2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-staging.33@sha256:7909fa10c4416f0558459cc9fa2a265f40f0495569c8070132839864930c4395` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-staging.33@sha256:e863bce9ec96452e384c0ef3d21735debc9e731a1cfd877dfaba28fd9cd17408` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-staging.33@sha256:e863bce9ec96452e384c0ef3d21735debc9e731a1cfd877dfaba28fd9cd17408` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-staging.33@sha256:5fa831a4535a92e1deac19cbbf9a615edd84565393a8cbf5048100af9328d733` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-staging.33@sha256:d1773e7219d20ebf9a01919eca21f399dff2ed7d4f45431a21fc5959c0db5ab3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-staging.33@sha256:9990244fd14987e03472c433f4fa67d1b1fad60fbc50ee9355c4d256ab6a9980` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-staging.33@sha256:7a25342281342edb3becccfe17c028e87bb76379e70fddcd7e4118cfc645f427` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-staging.33@sha256:3f8e2b730757a6f6a6ea8c77489ed19cd082effb7cb9ce230ccf42d0de1c59cb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.17-staging.33.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.17-staging.32

<!-- source-commit: 1f559de8608c470ab99d495bd1ef80ee92b961eb version: 1.0.17-staging.32 -->
Published 2026-12-22. Archive SHA-256 `0ffeea9abc38a105eede0293353ecd97f8b4cd5e1266a5c2f6f17f0bb9a2f9e5`.

- Change: Open submissions in List view; make Crop location read-only and fix negative coordinates in file import (#481)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1f559de8608c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1f559de8608c470ab99d495bd1ef80ee92b961eb)
- Changes since 1.0.16-staging.31: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/1c6976a86063012d2d873b0a39bf572d2d9332bd...1f559de8608c470ab99d495bd1ef80ee92b961eb

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.17-staging.32@sha256:d20f2766804229f811f106f468ff2a822d7c93e3e104748673e6de2702aea093` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.17-staging.32@sha256:4c29eb5c85a812fba7318dfe34ff5049f007369ba52cb416b345b9af3b28023e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-staging.32@sha256:5926560329f308d764c5cb31570070037c033750ae6594e948605d4f709bd3e4` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.17-staging.32@sha256:5926560329f308d764c5cb31570070037c033750ae6594e948605d4f709bd3e4` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.17-staging.32@sha256:1ce4df57dd512afdccc4d0c1f32acb2600c4fb7cbb760aae37652b8d3bf87c58` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.17-staging.32@sha256:246ed8833365226bfc96321fc7c4aeb548d916319a3e9d66dd412cf772e17576` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.17-staging.32@sha256:a34fb196e7461ab6b70765ab6e138b4d9ddfcb989fcd1228eefa8678e72e43c4` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.17-staging.32@sha256:8ff86fb84ee35d0c89f21463f36a011fc362edb17d44aa38e7ca0c5c32fb1e95` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.17-staging.32@sha256:723b0d396ea1ea7a5391e2cc53e25d64efc9d3bb5b43e65734faad9239094188` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.17-staging.32.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.16-staging.31

<!-- source-commit: 1c6976a86063012d2d873b0a39bf572d2d9332bd version: 1.0.16-staging.31 -->
Published 2026-12-21. Archive SHA-256 `7a58ed4e6e24a8c63e5daa274f4cbd1e59efc0217ebdf21d29939c4fb714ae7c`.

- Change: chore: bump release version to 1.0.16
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@1c6976a86063](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/1c6976a86063012d2d873b0a39bf572d2d9332bd)
- Changes since 1.0.15-staging.29: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58...1c6976a86063012d2d873b0a39bf572d2d9332bd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.16-staging.31@sha256:98cfe7d9782c3caee39ab5ae93cbe6707c2b759b25427757d9ea29bc91f7e279` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.16-staging.31@sha256:1b6c408c4461bb8b9c2c7ee55c126a26ed7a14f1b1fdc38e66321e2a07b981c4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-staging.31@sha256:75e5270859727b9354e27f79c38f96fe854beb569f018601dd374db26f78a3f2` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.16-staging.31@sha256:75e5270859727b9354e27f79c38f96fe854beb569f018601dd374db26f78a3f2` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.16-staging.31@sha256:03613c69a1efed9c1cf7e9dceac38aa41dc4cd533c2d5b7dc950929ad66c47ea` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.16-staging.31@sha256:628d8fb532ff623e01a73c95604028aa5e4a5054a03fa027c20cdd601e2d456a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.16-staging.31@sha256:602d98e71558c281d9ac9d3d6c07d81b9dfa41a65ba8919c836209ceaa2e6392` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.16-staging.31@sha256:7f74c5f51c85e92f606d474928df8ec126321acb133a0307a10660cc733ac9fa` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.16-staging.31@sha256:5f5d7fa9e69e93c33c59ca6fbec79e2356829fdabd064aa48f8858548a88987e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.16-staging.31.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.15-staging.29

<!-- source-commit: bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58 version: 1.0.15-staging.29 -->
Published 2026-12-21. Archive SHA-256 `ba920f3994c3d6c40fe212ec0fe46876a8c7fd46dd4b818221c44b6b519a54a7`.

- Change: Include fayda_fin in CropSown and Farmer construct_search_text (#473)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@bee60ddb0dd3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58)
- Changes since 1.0.14-staging.28: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/766c3778a830e866e42cf74c96d0cf2a560419c8...bee60ddb0dd3eac4cfb3b3e791f1423da2a5ed58

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.15-staging.29@sha256:ea724afd86b87f0c98a0c575de49160444b5ec9993437ac93c525b2bc13be32e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.15-staging.29@sha256:28196a4f4b0bfeac21257a6caf43d3c41d915c759decdad2cfa7e22c58520e2e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.15-staging.29@sha256:2822d97b3efaa471e35a625c988e03ecce1c9f748f63e7efa58d4a71ec1e3278` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.15-staging.29@sha256:2822d97b3efaa471e35a625c988e03ecce1c9f748f63e7efa58d4a71ec1e3278` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.15-staging.29@sha256:4e2bc2a91d4e3c7bdc8847407c2888a2b5eae43eb7bea2f3ed77050c594b139c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.15-staging.29@sha256:d5a88037e038eda401e53e11143a50654b0b6174d3548379378fa38127b8e360` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.15-staging.29@sha256:76998afc0a221140ec192ed8e7f0324e605ba446fddbffc0232c479d677a93a6` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.15-staging.29@sha256:c0e0c08e40e58c74145b19ab83073e185c2f18b3f7e60798a8f0007115eb69cb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.15-staging.29@sha256:55d3bbf7cbcd50b4bfbbd69318f34efe95f5508a2e739812a52d0e6a72f2632b` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.15-staging.29.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.14-staging.28

<!-- source-commit: 766c3778a830e866e42cf74c96d0cf2a560419c8 version: 1.0.14-staging.28 -->
Published 2026-12-21. Archive SHA-256 `9421efda2d9fd954999d0ff54d83e3a6f98deca016c0f6bdba698a8cfce883ce`.

- Change: Sync staging into develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@766c3778a830](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/766c3778a830e866e42cf74c96d0cf2a560419c8)
- Changes since 1.0.13-staging.27: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d...766c3778a830e866e42cf74c96d0cf2a560419c8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.14-staging.28@sha256:130e3c9aef5cab066ac3d98efce32d770065cb6090f34b9bb712214ed49ec5b1` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.14-staging.28@sha256:437978b657578a9cfb7011961558ae049ccb33c96c775f0299e45a6a296fe93a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.14-staging.28@sha256:ac7f61692d1b3e63744e09bf09e7183d6abc73c26b7f190c3b30aeefc5905901` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.14-staging.28@sha256:ac7f61692d1b3e63744e09bf09e7183d6abc73c26b7f190c3b30aeefc5905901` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.14-staging.28@sha256:88c3ca11a6c8b90eba12fa6c3fc73351edee0788a3f6438ac3b0be3443345588` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.14-staging.28@sha256:5777e78df91873f1eec50db6b7afce0c0b8189de5a8baa595d2ae0f59fd06e85` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.14-staging.28@sha256:fbfa756dfb6eb3d98c0ec25ec9dd5ed9d30acbbdbb91f6189e77a119dbffa95f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.14-staging.28@sha256:3e2c490b76cf26b8278aa5b64ea8105a1f61000b328207470dd2cfa46ff688d4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.14-staging.28@sha256:9a36405cb9ff9c41dcfe618fcb77323bf9bd4b894b18e93027ee67bf29c3c73a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.14-staging.28.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.13-staging.27

<!-- source-commit: ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d version: 1.0.13-staging.27 -->
Published 2026-12-21. Archive SHA-256 `731b6a95baefc28edad11aaa084d6aedb8a90c52f13f41dad2092af7ef291c4d`.

- Change: chore: bump release version to 1.0.13
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ca3c2dcb6771](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d)
- Changes since 1.0.12-staging.26: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7b73829bc80eaacd41990e6fcd3fc63b1a06b729...ca3c2dcb6771a98c9e1694816c4f1e0a2f4eea7d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.13-staging.27@sha256:d5bffbd03e97819d884bbfcd15be1635a1241d3424fa047a28af358bf477362b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.13-staging.27@sha256:a1dcfbc25275697cf119696045d7cbf24326d1eab1853b579a48bebead84c0e1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.13-staging.27@sha256:fc1428f7a950b15274185887024e5db66d839ba38295587a6d2acf4b5f2e1116` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.13-staging.27@sha256:fc1428f7a950b15274185887024e5db66d839ba38295587a6d2acf4b5f2e1116` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.13-staging.27@sha256:b6c76d11057990fb9642fb2149a36b5729ffe40dabeaee0df3f55a85cd1f9b94` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.13-staging.27@sha256:aa2595dad8e8bd2250723006e27f6145b222c19fe4e4bd8efab3c6976f018c1a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.13-staging.27@sha256:0870f4a24662b8d543b743dba306ca27ecce0dfb5735f0a8db88f656a3b85089` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.13-staging.27@sha256:0541a40306a17204f29ade3622bd4db7508b1a4f05c0b728a8cfe56fbacacf47` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.13-staging.27@sha256:1b99cacf3cf39e9fb116b917fdb20653f88fe8b99ff1d3d7c3f5529272d0cdf1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.13-staging.27.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.12-staging.26

<!-- source-commit: 7b73829bc80eaacd41990e6fcd3fc63b1a06b729 version: 1.0.12-staging.26 -->
Published 2026-12-21. Archive SHA-256 `b91b93d73928eb9b99536504a40b30b9f82019213b094e96539d86caa3051a07`.

- Change: Show Ethiopian calendar labels for Crop year (#463)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7b73829bc80e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7b73829bc80eaacd41990e6fcd3fc63b1a06b729)
- Changes since 1.0.11-staging.25: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40...7b73829bc80eaacd41990e6fcd3fc63b1a06b729

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.12-staging.26@sha256:f2bf41e6c642973314b914f3c1f15a2369457f2162559b2f7195bf29ab88336c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.12-staging.26@sha256:9f204b52df174d7664dc1d526394de0e8631776d459ca120767282fa2b00794c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.12-staging.26@sha256:3bb9c73ba4f4ca1d396bb1f6e41b8de12e6574a6d77cd5bb8ebe615bc29d2b70` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.12-staging.26@sha256:3bb9c73ba4f4ca1d396bb1f6e41b8de12e6574a6d77cd5bb8ebe615bc29d2b70` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.12-staging.26@sha256:a9cdaaa3c5f3aa1b21d72e3195530d4cf287c65226172a345fdfba1fd93c70e0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.12-staging.26@sha256:7fd006e21a2bbd81b9bfe58d5940acac3b98d461b6e5ab6d3d345d78ccbbbc14` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.12-staging.26@sha256:a57683da549edf0da4dae47121abf2e2e05894ed7253fa249fd9f8c3cb26b20f` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.12-staging.26@sha256:05648874e1dee4d8d53f1b3c892d2c228bf393b1f57559571cc252ec84f8770f` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.12-staging.26@sha256:7982fae86e46c329c362375471f1d0a255182a264f93d32a38abd37d08ee7736` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.12-staging.26.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.11-staging.25

<!-- source-commit: ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40 version: 1.0.11-staging.25 -->
Published 2026-12-19. Archive SHA-256 `eac14dd3234b69c7a00da31fa3855ea4e8430ea05111a5175ac40ea8a970fef4`.

- Change: Test Sowing and Harvest date checks for every Clustered and Independent pairing (#459)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@ddc7d3ccddf9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40)
- Changes since 1.0.10-staging.24: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d82722920f8b6b200a2f1b9b492986b107d98847...ddc7d3ccddf9b7ba24787cb858a556ca6f6cbf40

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.11-staging.25@sha256:f7c11ac7c46e3e8c1ce5ebeceac353592b7edc66ccfca2a2f62e559a45223d91` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.11-staging.25@sha256:b608e9d476a507091901bded672824954d04c8210f1dc5c5e710162de15e32fc` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-staging.25@sha256:f7d28bc7f85d70448d3178c4c8ff99a2ba75e04d02ac0877a4fcfac266e9cdba` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.11-staging.25@sha256:f7d28bc7f85d70448d3178c4c8ff99a2ba75e04d02ac0877a4fcfac266e9cdba` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.11-staging.25@sha256:ba0f64807cd6f1a1e1c70ce465a9eb12583e7d192817356aa79e8fb9f5f8f5a3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.11-staging.25@sha256:26c2a3d369fe8e0eb6c3b75d29602e76cc86578ef721405ab146f6f45fdaf20b` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.11-staging.25@sha256:27b958afb13cb7c9a189e2765f698a3411d516fe3eb13d9961f60b356a699055` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.11-staging.25@sha256:0d6e5c5413721e8019d3b9798921a798bd8174ddf462936bf90ffc12f827cab9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.11-staging.25@sha256:6d9937128bf7bd01edb92a59754b9f2aadb7590671296864c2a7b221a9e8a1c7` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.11-staging.25.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.10-staging.24

<!-- source-commit: d82722920f8b6b200a2f1b9b492986b107d98847 version: 1.0.10-staging.24 -->
Published 2026-12-19. Archive SHA-256 `bfcafc268f7d3e6db461d78170682627d13135262a69460382c78c2a6df0ed73`.

- Change: chore: bump release version to 1.0.10
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d82722920f8b](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d82722920f8b6b200a2f1b9b492986b107d98847)
- Changes since 1.0.9-staging.23: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/16d78afa36df9473c1c98beecbafe0f6335f63bd...d82722920f8b6b200a2f1b9b492986b107d98847

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.10-staging.24@sha256:c8848a7ad79afd789fba40d99837085eb5c00842b158979389a6b846db067b60` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.10-staging.24@sha256:81aeafd653b54250ed775c40bb8ae182fb88e288c3c5a1f7001d9e741fb89e2f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.10-staging.24@sha256:d9317158dabc8ae8151f61ca8fe7900d3cc4705a499aaaa6266fc17c8219d311` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.10-staging.24@sha256:d9317158dabc8ae8151f61ca8fe7900d3cc4705a499aaaa6266fc17c8219d311` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.10-staging.24@sha256:3af0f5c3e69de9805ab57fe321209adf962472dab8f5bbbc9881af664b9af760` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.10-staging.24@sha256:685bd77cb515f0ee1f22200b8b0ace6af879dc0c658936dda14fdc0495452c6c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.10-staging.24@sha256:e95695d3de71aaf06cf6ffb36e0fdbb775f6aa695dc079773b1d2e98a2d2c212` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.10-staging.24@sha256:a187d292008c6a5f3bad1a93a01702272de686c5bdc00931e58f1f875f852a38` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.10-staging.24@sha256:7fda087de2ce2be4cef3d9f0cf9d73db199e2a6b79bafc5b584744019a54f2f2` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.10-staging.24.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.9-staging.23

<!-- source-commit: 16d78afa36df9473c1c98beecbafe0f6335f63bd version: 1.0.9-staging.23 -->
Published 2026-12-19. Archive SHA-256 `8367b75d5e9611916be546b72ba85ed9341c2d0c475e90f288f6e37b4c95031c`.

- Change: chore: bump release version to 1.0.9
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@16d78afa36df](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/16d78afa36df9473c1c98beecbafe0f6335f63bd)
- Changes since 1.0.8-staging.22: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6d46f6b88fb4e63476f5aa3b7b70a2bb74856173...16d78afa36df9473c1c98beecbafe0f6335f63bd

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.9-staging.23@sha256:b52e13e2f92f7c3b50a1654e8d8b5300f320d9fdc685b782f80196967686d19e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.9-staging.23@sha256:d7646672993903e71deb49dd7af927dcb20b5d37a8730a83891903d278d24668` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.9-staging.23@sha256:111aa50112591e9b21953a959c1bd4ca975d5741cd5ef18d7f1625f993801b24` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.9-staging.23@sha256:111aa50112591e9b21953a959c1bd4ca975d5741cd5ef18d7f1625f993801b24` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.9-staging.23@sha256:d0908e80c5338be2130311c5610ca3529a22d90f4fa64f40d12c78b7b2c36409` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.9-staging.23@sha256:c296e128998cba93f795e273542d2ece0e19f00a7a8ffe82522ad73712c84504` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.9-staging.23@sha256:1c8c5da61037394e9b8c8f1561143d16373df374ca040741aa2140538421b3f8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.9-staging.23@sha256:6d0b2d9ee4bc854b9bae727fa5154366ce5955beef23c2f54aa9418465919de1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.9-staging.23@sha256:089f2c0b4ee69f0b779325f72aae8963683eed778c63738b70a01c4847c8620d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.9-staging.23.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.8-staging.22

<!-- source-commit: 6d46f6b88fb4e63476f5aa3b7b70a2bb74856173 version: 1.0.8-staging.22 -->
Published 2026-12-19. Archive SHA-256 `7c94dadaa04ba6fc6d79a016cdbe0611868e93573976bf570474a1163e23345f`.

- Change: chore: bump release version to 1.0.8
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6d46f6b88fb4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6d46f6b88fb4e63476f5aa3b7b70a2bb74856173)
- Changes since 1.0.7-staging.21: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c3edb9dd35b0fed1071c95a1023388259fa6a173...6d46f6b88fb4e63476f5aa3b7b70a2bb74856173

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.8-staging.22@sha256:c6a2f84ac309cac0f66399821de692b5f79ccbcc6222f5c83111e6dd32b28be2` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.8-staging.22@sha256:913cb9914b6d40b6ba63954bde8a107913f74f76687a5e64e42f52d600e6e8ba` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-staging.22@sha256:1065e8cbfcbd48a9db810e020c77aa5bd83c1d27a2cad9fd2a37c29418afe617` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.8-staging.22@sha256:1065e8cbfcbd48a9db810e020c77aa5bd83c1d27a2cad9fd2a37c29418afe617` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.8-staging.22@sha256:5bb4c2a1c68c30fe2c8144e3f27bfcd639b7a4a15a53c690288f38425ab12231` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.8-staging.22@sha256:5b1ea1a10c973915352db870430d72cd2c2faa70b5a2df4f62afd32966dbb443` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.8-staging.22@sha256:28d52bb6f6c0a4c449f06c0c2b9566e14f284db51829d32828e8f1634fd9f74a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.8-staging.22@sha256:a7bd9c6bdf042029ee7f64d2d7cba6b69c5e006d0706d6b44ad0897c6666a086` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.8-staging.22@sha256:c88a58f4870b0b0bd7a1677d8dc549061436f33b34a41f3d724596209375e30a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.8-staging.22.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.7-staging.21

<!-- source-commit: c3edb9dd35b0fed1071c95a1023388259fa6a173 version: 1.0.7-staging.21 -->
Published 2026-12-18. Archive SHA-256 `c4cb15ec3b137d8ea1c54b7f0057d71b89280faa3f5e0c7a8ee38583554cab46`.

- Change: Refuse a Sowing crop that Cultivation did not record for the land (#443)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c3edb9dd35b0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c3edb9dd35b0fed1071c95a1023388259fa6a173)
- Changes since 1.0.6-staging.20: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d15c4d67e817319ed941e2a14b605007e51f714f...c3edb9dd35b0fed1071c95a1023388259fa6a173

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.7-staging.21@sha256:3d0b395ac52df526042ee98b6273b3dc5fbe25a609535c3efac3c9efbce5fbe7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.7-staging.21@sha256:adc3b9dabf05730abd0aa63ed4788589350ed33837278baf47cb0eb51dd6845e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-staging.21@sha256:a6e2df0454a9db9e3716a01cad17fdadb09d5ed3397e5fa5474501d4de411c6d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.7-staging.21@sha256:a6e2df0454a9db9e3716a01cad17fdadb09d5ed3397e5fa5474501d4de411c6d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.7-staging.21@sha256:f52d8710b77b0673673246001f9195ae2d383e5864e1b40bf57178ac8335afa3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.7-staging.21@sha256:7d8e015465c2ea5f17007245401e610723eee07cd5c3591c19acfaad8bd8bd4e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.7-staging.21@sha256:24851d89aabaedb4d02418fd492506a54b028f61fcda8e76a616ecfd7ceee57a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.7-staging.21@sha256:b3f244c4225fa0065edbc9f0ae450f714af47560037b77b0d02d2e9188d1eba4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.7-staging.21@sha256:a69a8c56d5c1f9d8f4eae3118f407ef13f9bf6c9d29ad73d47d95bd8bf0750a8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.7-staging.21.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.6-staging.20

<!-- source-commit: d15c4d67e817319ed941e2a14b605007e51f714f version: 1.0.6-staging.20 -->
Published 2026-12-18. Archive SHA-256 `bfaa8093e59b2a227951f4646bcd499921b499428874e42cb9b5bc5c0a7dd2ff`.

- Change: chore: bump release version to 1.0.6
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d15c4d67e817](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d15c4d67e817319ed941e2a14b605007e51f714f)
- Changes since 1.0.5-staging.19: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/54b59ac12efea1fde8f77acadc0d1310a623ba74...d15c4d67e817319ed941e2a14b605007e51f714f

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.6-staging.20@sha256:2601a4a90f8d3cc9a3008f15774c470a2d7e1464c43c5041c720a55640ca9f7e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.6-staging.20@sha256:c04dc92d27740bb13d0001871a055b16edc8c861489473bc125f29d669e83ede` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-staging.20@sha256:0f7c5bc76610b6ac52af7af853b883fafa11a4f915ec3c2589b332b3d0b58f81` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.6-staging.20@sha256:0f7c5bc76610b6ac52af7af853b883fafa11a4f915ec3c2589b332b3d0b58f81` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.6-staging.20@sha256:bad97639e6c90ce00b472343badf90c7f7146bebcb07271a550192ddf20519bb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.6-staging.20@sha256:57c2f9a2f3e078be1de612785190a23f46c663cef957f641527fe8b246b7e543` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.6-staging.20@sha256:ec4c03c74e59a1dcd8ccdc98afca55c49491651285b29704a3b6d01230f4af69` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.6-staging.20@sha256:22ca94c6d80f41c713c7e016eab01dbdca836f8721d3374736505ce140d9f435` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.6-staging.20@sha256:04334b1ec12a1dd68edf1a87832ceaf50c94cd2c7b122678ff8d7ea41cf3f5a8` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.6-staging.20.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.5-staging.19

<!-- source-commit: 54b59ac12efea1fde8f77acadc0d1310a623ba74 version: 1.0.5-staging.19 -->
Published 2026-12-17. Archive SHA-256 `539647c160cd85e6cf017c27c9f5a3ed92ebaab126cd9efb8b167e107b0e159f`.

- Change: Refuse a Land ID over 50 characters on the server; seed check by label too (#421)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@54b59ac12efe](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/54b59ac12efea1fde8f77acadc0d1310a623ba74)
- Changes since 1.0.4-staging.18: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/c3e266062135d4b3d3bbfc25214a326ce1aa1db2...54b59ac12efea1fde8f77acadc0d1310a623ba74

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.5-staging.19@sha256:192e42001bbbf7ef2aaa790cfa17778da8fe314f0749f5fa2781f9b2c974b175` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.5-staging.19@sha256:5fa9ea6826c38a86d58d7508057f172977f89af427de806b3163597fb63c400f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-staging.19@sha256:233568ae50c502f5e1b52abd13c2905402ebe4ee435acdf5c7fa10b5bceea205` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.5-staging.19@sha256:233568ae50c502f5e1b52abd13c2905402ebe4ee435acdf5c7fa10b5bceea205` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.5-staging.19@sha256:29f5f56fffa6fd530fa636f626d69df0d4ce34f9d32f7fcfd9919f869c3c86ac` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.5-staging.19@sha256:51a4430801e5ce7ebad830f65ab1dd54be1418d5c8ec48d93e7c35ec9c410e6e` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.5-staging.19@sha256:9eb1b50604b0b6251c933fd5011fe41cd05bf3671f8ec28b99492f9094b19b03` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.5-staging.19@sha256:a38976168f4c6db82959cd461d6364ee90179b77e41f9a9a663c3cef5a51c313` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.5-staging.19@sha256:2dc64b876b9284f212fb93d125ac063f748cafff31031118389e3faabbbb13eb` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.5-staging.19.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.4-staging.18

<!-- source-commit: c3e266062135d4b3d3bbfc25214a326ce1aa1db2 version: 1.0.4-staging.18 -->
Published 2026-12-17. Archive SHA-256 `d7a403b060d4c4cc5aed8ba3c0fefaf121405733da614b2165af769f7c7c0436`.

- Change: Refuse a section when its Production season cannot be found or read (#414)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@c3e266062135](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/c3e266062135d4b3d3bbfc25214a326ce1aa1db2)
- Changes since 1.0.3-staging.16: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/aa051a534aa0dd75c722edf228654d7e4d0fd71d...c3e266062135d4b3d3bbfc25214a326ce1aa1db2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.4-staging.18@sha256:e57758b3a4c1d8cdb5377c6d02723552a66390631112a2ff2152a54ef53b330c` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.4-staging.18@sha256:3a012f8a445daa579cacc7fea8839c3c55f86e3d2080943f86441c9576036c1f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-staging.18@sha256:691d3b1a35a6fcf4dd161973c3a56730fb9a46c8ded3fab4f276ab7f16ee6a2c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.4-staging.18@sha256:691d3b1a35a6fcf4dd161973c3a56730fb9a46c8ded3fab4f276ab7f16ee6a2c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.4-staging.18@sha256:1ef1631b19e3e6ee0c058c479f4593018dd06aaab33f12982bf999e84b70820a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.4-staging.18@sha256:88b8755d3bcc2c8ffc5cee4d4c065dd51fa2019b76162effbce8ad7ec6fdfde1` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.4-staging.18@sha256:2444b93128ece2e0486dc53a5c6234398a6fdab56d5116318f864dbe5771f9ca` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.4-staging.18@sha256:478b5eb4dfcdf7af1bfd05955413fa9fff518b6182a4dd2a2615ef91b74417eb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.4-staging.18@sha256:c1afe88e57382a8a7daef8a869df57c9daad99c52c217619b84f9a7242b331fc` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.4-staging.18.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.3-staging.16

<!-- source-commit: aa051a534aa0dd75c722edf228654d7e4d0fd71d version: 1.0.3-staging.16 -->
Published 2026-12-15. Archive SHA-256 `bf9a2523439945932382e47073071cb79d06c844ffa83479efa4c0c23f96614b`.

- Change: Configure connector issuer at runtime (#396)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@aa051a534aa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/aa051a534aa0dd75c722edf228654d7e4d0fd71d)
- Changes since 1.0.2-staging.14: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/56e5ffd3faa0e2f483d1a978da5b69b504614552...aa051a534aa0dd75c722edf228654d7e4d0fd71d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.3-staging.16@sha256:5c1834581ab479fd4e2b3b8feab79f88a3460da8b6d21c0cd7f79af9e1cbf4aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.3-staging.16@sha256:f185bd350791812721c8997c35d06e8c6b80044609feadbdf20f908e2764967b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-staging.16@sha256:002d8703dfb7c55aa931dce4797c55ba7eb94cf903f47f1ca5ee78107ac3566a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.3-staging.16@sha256:002d8703dfb7c55aa931dce4797c55ba7eb94cf903f47f1ca5ee78107ac3566a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.3-staging.16@sha256:805037b0c25b78dde0391bbc734a0131923e8202661d36f37f7e68f5e6c8ce69` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.3-staging.16@sha256:1195a0e9fe85452c3638b9b4b53e48d263098aedf5933f7cc6206b7b3500ed67` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.3-staging.16@sha256:08f3a853d83fa72a0b321598798ccab98b2edf6098a9001241e94303d30b65de` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.3-staging.16@sha256:256e2ab5b42b198d8c8d4f0075ff0cfd33c85f3a5663183c95db2a903ec87a71` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.3-staging.16@sha256:029e73e88fcdc59d10d77284f5dde2d53e930f7cd821745669e3673f82b336df` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.3-staging.16.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-staging.14

<!-- source-commit: 56e5ffd3faa0e2f483d1a978da5b69b504614552 version: 1.0.2-staging.14 -->
Published 2026-12-15. Archive SHA-256 `af2fb98f117191490da021cb091ae2d2eccabba9139c4bc4d8f5abfc79c5b4c9`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@56e5ffd3faa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/56e5ffd3faa0e2f483d1a978da5b69b504614552)
- Changes since 1.0.2-staging.13: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/56e5ffd3faa0e2f483d1a978da5b69b504614552...56e5ffd3faa0e2f483d1a978da5b69b504614552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-staging.14@sha256:05388fdaf82a6e4f0a4482b04e7380c710fe20475a816686b3152051f25678aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-staging.14@sha256:d85387872d0ca0d5da107a6a791b6ced7f22c302cc4f9fb65868a1b34746972c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.14@sha256:3ef9fca036f21a1e30d75b9bd1edd458cba15416d039cb13bc8e4b791ab1d7a5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.14@sha256:3ef9fca036f21a1e30d75b9bd1edd458cba15416d039cb13bc8e4b791ab1d7a5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-staging.14@sha256:ae5081975926dc5f55cba9910adce316b29fb3392cf48712fb212e1cf8530609` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.14@sha256:39d214f6dfe6b2495c43cd7835c6ab5e3b1b4f8f3be02c56f2cde51b07658d38` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.14@sha256:9cd240dd4c203170dd397afe0b569f14aad3e034b17a1051069333ab59721b20` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-staging.14@sha256:795e88be425bf401fbdad7c39e713ce7063f0ea8b30a6690f03dccd6cf6b65a8` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-staging.14@sha256:3d756da926067f34334ec2dda66869106da8b9e43676fdbcd476eddb56c8c2c0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.2-staging.14.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-staging.13

<!-- source-commit: 56e5ffd3faa0e2f483d1a978da5b69b504614552 version: 1.0.2-staging.13 -->
Published 2026-12-15. Archive SHA-256 `4c57e88a06e530e847abfbb365ecd119922a63ab19aa0579cb2dc51d0ad2d51c`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@56e5ffd3faa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/56e5ffd3faa0e2f483d1a978da5b69b504614552)
- Changes since 1.0.2-staging.12: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/56e5ffd3faa0e2f483d1a978da5b69b504614552...56e5ffd3faa0e2f483d1a978da5b69b504614552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-staging.13@sha256:05388fdaf82a6e4f0a4482b04e7380c710fe20475a816686b3152051f25678aa` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-staging.13@sha256:d85387872d0ca0d5da107a6a791b6ced7f22c302cc4f9fb65868a1b34746972c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.13@sha256:3ef9fca036f21a1e30d75b9bd1edd458cba15416d039cb13bc8e4b791ab1d7a5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.13@sha256:3ef9fca036f21a1e30d75b9bd1edd458cba15416d039cb13bc8e4b791ab1d7a5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-staging.13@sha256:ae5081975926dc5f55cba9910adce316b29fb3392cf48712fb212e1cf8530609` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.13@sha256:39d214f6dfe6b2495c43cd7835c6ab5e3b1b4f8f3be02c56f2cde51b07658d38` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.13@sha256:9cd240dd4c203170dd397afe0b569f14aad3e034b17a1051069333ab59721b20` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-staging.13@sha256:795e88be425bf401fbdad7c39e713ce7063f0ea8b30a6690f03dccd6cf6b65a8` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-staging.13@sha256:3d756da926067f34334ec2dda66869106da8b9e43676fdbcd476eddb56c8c2c0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.2-staging.13.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-staging.12

<!-- source-commit: 56e5ffd3faa0e2f483d1a978da5b69b504614552 version: 1.0.2-staging.12 -->
Published 2026-12-15. Archive SHA-256 `5784c1b35bd4be4f211ee6b59426bd4a22a67d732b47d4d6275bf982fdee9ecf`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@56e5ffd3faa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/56e5ffd3faa0e2f483d1a978da5b69b504614552)
- Changes since 1.0.2-staging.11: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/56e5ffd3faa0e2f483d1a978da5b69b504614552...56e5ffd3faa0e2f483d1a978da5b69b504614552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-staging.12@sha256:6336cbee6802666ff86eea63afd278d422c27cea68c3c4b20cd1449f0a824b0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-staging.12@sha256:3709f3259ab44c019cf71e38da5182779902a42ed5f7b48c484682ab8bedd7db` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.12@sha256:0c8da0758003b8c32a51fbf58613fd7390432c419c3cff346cdf6bf9e6e96abb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.12@sha256:0c8da0758003b8c32a51fbf58613fd7390432c419c3cff346cdf6bf9e6e96abb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-staging.12@sha256:fdd04d8dc8c7db7bed4e1a628dcf807653faa528bea4ff23220eb579d51df82e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.12@sha256:71e427b0c8b9298bb61ed50cf7e155754f6840f50b0bcabcca9578fddc89852c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.12@sha256:ed2bf721c044fc413f88fc296a3899311591b63e11dadec048a642fc18dc78f5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-staging.12@sha256:1bd38afc759d3e541a756a73b1d603b1eb3aff393116010aca5b2a4fad4e5361` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-staging.12@sha256:3ac6b18ef3e28aa65f9cb5720d889a3bef2e41f3b0b5613b7188010d3ce7a3f5` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.2-staging.12.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.2-staging.11

<!-- source-commit: 56e5ffd3faa0e2f483d1a978da5b69b504614552 version: 1.0.2-staging.11 -->
Published 2026-12-15. Archive SHA-256 `3e17f91a9027b6abba18fb0d6fddc38ceace409f5eaf16b3b7fc77b931a826e6`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@56e5ffd3faa0](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/56e5ffd3faa0e2f483d1a978da5b69b504614552)
- Changes since 1.0.0-staging.9: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/957884ecd7d96243ce4681ebed9f527231373826...56e5ffd3faa0e2f483d1a978da5b69b504614552

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.2-staging.11@sha256:6336cbee6802666ff86eea63afd278d422c27cea68c3c4b20cd1449f0a824b0e` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.2-staging.11@sha256:3709f3259ab44c019cf71e38da5182779902a42ed5f7b48c484682ab8bedd7db` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.11@sha256:0c8da0758003b8c32a51fbf58613fd7390432c419c3cff346cdf6bf9e6e96abb` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.2-staging.11@sha256:0c8da0758003b8c32a51fbf58613fd7390432c419c3cff346cdf6bf9e6e96abb` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.2-staging.11@sha256:fdd04d8dc8c7db7bed4e1a628dcf807653faa528bea4ff23220eb579d51df82e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.2-staging.11@sha256:71e427b0c8b9298bb61ed50cf7e155754f6840f50b0bcabcca9578fddc89852c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.2-staging.11@sha256:ed2bf721c044fc413f88fc296a3899311591b63e11dadec048a642fc18dc78f5` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.2-staging.11@sha256:1bd38afc759d3e541a756a73b1d603b1eb3aff393116010aca5b2a4fad4e5361` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.2-staging.11@sha256:3ac6b18ef3e28aa65f9cb5720d889a3bef2e41f3b0b5613b7188010d3ce7a3f5` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.2-staging.11.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.9

<!-- source-commit: 957884ecd7d96243ce4681ebed9f527231373826 version: 1.0.0-staging.9 -->
Published 2026-12-13. Archive SHA-256 `fdc7bbe753e0e1ae9c5bc747c9e841b424f4bd85c4ec36edc24369bee665810c`.

- Change: G2R-827 G2R-828: fill the farmer name at approval; one active record per farmer, year and season (#372)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@957884ecd7d9](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/957884ecd7d96243ce4681ebed9f527231373826)
- Changes since 1.0.0-staging.8: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/12eb553d52753d734393ebcb515244bdeef23674...957884ecd7d96243ce4681ebed9f527231373826

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.625:1.0.0-staging.9@sha256:892a67f102e02ab3a613338f6714cf045539de46cf6bb278018349c4bea0ac56` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.625:1.0.0-staging.9@sha256:e0972b88c0ddddae5a6d167c6f99297b872a8d9ab17e8079730c2e8f429603c4` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-staging.9@sha256:465c26225e03746285233f5fee81a7452309a65ae4b6e18458832556d6484760` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.625:1.0.0-staging.9@sha256:465c26225e03746285233f5fee81a7452309a65ae4b6e18458832556d6484760` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.625:1.0.0-staging.9@sha256:9414e399503e40c3aa438e171350eb46acc7e3644b37f961d7abd7663ac07180` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.625:1.0.0-staging.9@sha256:81bbf1dc53fe1c4f1ece96f1ff8d3ec1bd969939dd6834d2caf5fb3685567513` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.625:1.0.0-staging.9@sha256:a9a987393bae315526f49ddd91334a05f54d3cff96217438fd96d3630ff44a50` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.9@sha256:b5b72a1ece0ef900196397e9bb659330fa73069746979d6699e9bb989b88b9eb` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.9@sha256:b1f2815f42a1c381590bca9fe11d85571b1b030a65cba273ecfdb0eed706ec07` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.9.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.8

<!-- source-commit: 12eb553d52753d734393ebcb515244bdeef23674 version: 1.0.0-staging.8 -->
Published 2026-12-12. Archive SHA-256 `8b726f2f2564b8c1fa59aca13ae421a2de6bca8a0d21374e2bbd54ae3db0a7c2`.

- Change: Search the Farmer Registry for a Farmer ID with the expression search that returns the whole record (#366)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@12eb553d5275](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/12eb553d52753d734393ebcb515244bdeef23674)
- Changes since 1.0.0-staging.6: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/12eb553d52753d734393ebcb515244bdeef23674...12eb553d52753d734393ebcb515244bdeef23674

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.8@sha256:f43ad3cb0ad2566d155b88f902f931839689cc1470607d5a6dfcc29cee295071` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.8@sha256:109dc25a219ef88809c66cce2881698fc1b451b2102ffa37c7306452154389a6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.8@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.8@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.8@sha256:e4fb5843eea96cad77b90f48811367bd3fbbfcedb9fe29190c15914e56b6b4b0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.8@sha256:475b9ddc0937b24eb57e85f5cd31c1d2d6a7cfc1aa206609d6eadc2776e4bbd7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.8@sha256:0653920a4856c080fb3525b828d2af2690482823920f648ccbdb1eed08d3638a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.8@sha256:c25b20d9d123d98597d2c1f15aa4deb7f833b99df399c377e08d33eb0e6ac309` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.8@sha256:477e6fe18f209dd414e062b0b319137d3f539910ccb6764e612bf71abd1e9bf3` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.8.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.6

<!-- source-commit: 12eb553d52753d734393ebcb515244bdeef23674 version: 1.0.0-staging.6 -->
Published 2026-12-10. Archive SHA-256 `0aa81abd14b0a76d2fcfe0e07ac736608f9186a6194a0aa5794a91f2e68f3ce8`.

- Change: Search the Farmer Registry for a Farmer ID with the expression search that returns the whole record (#366)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@12eb553d5275](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/12eb553d52753d734393ebcb515244bdeef23674)
- Changes since 1.0.0-staging.5: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/12eb553d52753d734393ebcb515244bdeef23674...12eb553d52753d734393ebcb515244bdeef23674

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.6@sha256:f43ad3cb0ad2566d155b88f902f931839689cc1470607d5a6dfcc29cee295071` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.6@sha256:109dc25a219ef88809c66cce2881698fc1b451b2102ffa37c7306452154389a6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.6@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.6@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.6@sha256:e4fb5843eea96cad77b90f48811367bd3fbbfcedb9fe29190c15914e56b6b4b0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.6@sha256:475b9ddc0937b24eb57e85f5cd31c1d2d6a7cfc1aa206609d6eadc2776e4bbd7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.6@sha256:0653920a4856c080fb3525b828d2af2690482823920f648ccbdb1eed08d3638a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.6@sha256:c25b20d9d123d98597d2c1f15aa4deb7f833b99df399c377e08d33eb0e6ac309` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.6@sha256:477e6fe18f209dd414e062b0b319137d3f539910ccb6764e612bf71abd1e9bf3` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.6.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.5

<!-- source-commit: 12eb553d52753d734393ebcb515244bdeef23674 version: 1.0.0-staging.5 -->
Published 2026-12-10. Archive SHA-256 `538939162b54502b096f073de8eab7f37ba0bc2715ddb11e4c810fc577475adc`.

- Change: Search the Farmer Registry for a Farmer ID with the expression search that returns the whole record (#366)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@12eb553d5275](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/12eb553d52753d734393ebcb515244bdeef23674)
- Changes since 1.0.0-staging.4: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9c16dbaa704130e606615c55f70e619adb108c94...12eb553d52753d734393ebcb515244bdeef23674

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.5@sha256:f43ad3cb0ad2566d155b88f902f931839689cc1470607d5a6dfcc29cee295071` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.5@sha256:109dc25a219ef88809c66cce2881698fc1b451b2102ffa37c7306452154389a6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.5@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.5@sha256:48ead1c40da019cee53643716a17fa2d300c9cf6ae77cb4260be8ff9b4ed8026` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.5@sha256:e4fb5843eea96cad77b90f48811367bd3fbbfcedb9fe29190c15914e56b6b4b0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.5@sha256:475b9ddc0937b24eb57e85f5cd31c1d2d6a7cfc1aa206609d6eadc2776e4bbd7` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.5@sha256:0653920a4856c080fb3525b828d2af2690482823920f648ccbdb1eed08d3638a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.5@sha256:c25b20d9d123d98597d2c1f15aa4deb7f833b99df399c377e08d33eb0e6ac309` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.5@sha256:477e6fe18f209dd414e062b0b319137d3f539910ccb6764e612bf71abd1e9bf3` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.5.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.4

<!-- source-commit: 9c16dbaa704130e606615c55f70e619adb108c94 version: 1.0.0-staging.4 -->
Published 2026-12-10. Archive SHA-256 `b2af09ab00a58072117ab1d587185a80e2692ba564062fc855c9717f0f1f93b9`.

- Change: Name the header fields of the Farmer Registry's answer that differ (#364)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9c16dbaa7041](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9c16dbaa704130e606615c55f70e619adb108c94)
- Changes since 1.0.0-staging.3: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9c16dbaa704130e606615c55f70e619adb108c94...9c16dbaa704130e606615c55f70e619adb108c94

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.4@sha256:03e28d90465fdfa22317afc84c6f556de87bfe39c8de1dd5e4d40462bcd5aecd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.4@sha256:6ab0f4f4e3218c468cd5935c3e3f416c35d6806f1a4b9336ba307e79c24ad859` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.4@sha256:3085c16c6443b8f62cb267704cd2fa5f603e2c71e755ab4b05007afb66de0318` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.4@sha256:3085c16c6443b8f62cb267704cd2fa5f603e2c71e755ab4b05007afb66de0318` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.4@sha256:16a0435947ed44c5d2a77bca626a9b9f7d0496f3601280e5243ab86cde3d6ec5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.4@sha256:315095438d99381dd689509ee808e9f42097bc437c841688c7341d303ed4b6a4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.4@sha256:2d10eb614e7cf6a175dd835312e85dfb85355f8f51251c234ee1414a2141fa73` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.4@sha256:8edf09cc7481ac689bd6a0741c2f4df0489e65af2266ab2e55b06c0493ae1289` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.4@sha256:898876aa354ea2dd2759f87c2095c4019940a9f50238f4c87202395a589e674e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.4.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.3

<!-- source-commit: 9c16dbaa704130e606615c55f70e619adb108c94 version: 1.0.0-staging.3 -->
Published 2026-12-09. Archive SHA-256 `2bf22c03e64d9318b1f994867b39e0aca8f88e6856baae58a4313a6324128950`.

- Change: Name the header fields of the Farmer Registry's answer that differ (#364)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9c16dbaa7041](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9c16dbaa704130e606615c55f70e619adb108c94)
- Changes since 1.0.0-staging.1: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/d1dbb09ae1036f7305d441cc8898563ff18cccd1...9c16dbaa704130e606615c55f70e619adb108c94

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.3@sha256:03e28d90465fdfa22317afc84c6f556de87bfe39c8de1dd5e4d40462bcd5aecd` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.3@sha256:6ab0f4f4e3218c468cd5935c3e3f416c35d6806f1a4b9336ba307e79c24ad859` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.3@sha256:3085c16c6443b8f62cb267704cd2fa5f603e2c71e755ab4b05007afb66de0318` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.3@sha256:3085c16c6443b8f62cb267704cd2fa5f603e2c71e755ab4b05007afb66de0318` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.3@sha256:16a0435947ed44c5d2a77bca626a9b9f7d0496f3601280e5243ab86cde3d6ec5` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.3@sha256:315095438d99381dd689509ee808e9f42097bc437c841688c7341d303ed4b6a4` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.3@sha256:2d10eb614e7cf6a175dd835312e85dfb85355f8f51251c234ee1414a2141fa73` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.3@sha256:8edf09cc7481ac689bd6a0741c2f4df0489e65af2266ab2e55b06c0493ae1289` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.3@sha256:898876aa354ea2dd2759f87c2095c4019940a9f50238f4c87202395a589e674e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.3.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.1

<!-- source-commit: d1dbb09ae1036f7305d441cc8898563ff18cccd1 version: 1.0.0-staging.1 -->
Published 2026-12-08. Archive SHA-256 `49963f2e0e3752d6acb1ea5cc78f6e38f2e93831384d6af142ddee1fe76c6c3c`.

- Change: Start the sample loader test clock when the tests start (#359)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@d1dbb09ae103](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/d1dbb09ae1036f7305d441cc8898563ff18cccd1)
- Changes since 1.0.0-staging.60: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209...d1dbb09ae1036f7305d441cc8898563ff18cccd1

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.1@sha256:a0734134ddde1228a1030fb9c84b21db4b7d0106601dae683af32bcfc7341ea7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.1@sha256:562f81082f5963e28a7e20d4cc616a34b8c63ac7579648f4941f1a5a56963f56` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.1@sha256:772479613231832bea99a77bd019284f1695a4c6f78b043fdea8752383d90b50` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.1@sha256:772479613231832bea99a77bd019284f1695a4c6f78b043fdea8752383d90b50` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.1@sha256:ff5b363d773c61ef32630319a4a9621b4857bdf77d6091c2f3dba465c9bd606e` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.1@sha256:287b111f9623a6dbed5f2cc64863a2174ab90b465d6ab5ca8143c80f81f1e3d3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.1@sha256:308f63c41caaae68758eb712013c2228eb85cee579f91ee341e6671f549ddc63` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.1@sha256:e900a9e854545ba0a8f4be9a1920ab60d936d8b10569acc1b7424bdc72c624c4` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.1@sha256:95258b30993187d0c56096dfbc09e042f824a4b4f8ab0647f80647ea68e00a93` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.1.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-staging.60

<!-- source-commit: 8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209 version: 1.0.0-staging.60 -->
Published 2026-11-30. Archive SHA-256 `36698e49a95d9fc66da55c3fbd279b26136dd7dc5f582a0616a8ec59562a424f`.

- Change: Merge pull request #322 from rithikharavi-ai/develop
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8e3bb0e45ea6](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209)
- Changes since 1.0.0-rc.553: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7da87f704f10a5c38af9c663a470b44a73c4ce86...8e3bb0e45ea6e7ba7df855720bdc3869cb6ad209

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-api-1.2.2-rc.614:1.0.0-staging.60@sha256:2e835fb5497398c4c7208ad6beecafd9db0b60a8806f15737b8ee44338391802` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/partner-api-1.2.2-rc.614:1.0.0-staging.60@sha256:1aeaf91fc19c98a0b41286a64e81552cba1f138f390c1a4f37b418cf8090da24` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.60@sha256:86e7d0b622e774abf93c98949ea283848004e5e901457816561886c2924e7d1c` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/celery-1.2.2-rc.614:1.0.0-staging.60@sha256:86e7d0b622e774abf93c98949ea283848004e5e901457816561886c2924e7d1c` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/db-seed-1.2.2-rc.614:1.0.0-staging.60@sha256:7ed15c78e35e0c6ea5cba5dfcfd51a4d478f9c2ef5b8300fdb6384e4cb892b02` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/staff-ui-1.2.2-rc.614:1.0.0-staging.60@sha256:0a5a7f4f3c0c79ad2fb8bdf45a313db7d0128ed2c072e71ece6e41f4fbf3d1e3` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/sanity-tests-1.2.2-rc.614:1.0.0-staging.60@sha256:1c846d32b411b697b2e0a302f0746de5388f59157a0e2c65ed9fe6ba9a745a16` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-api:1.0.0-staging.60@sha256:b75b918ccde482707998f15dfb20f032a891ca73f46a440158cbcc3523397781` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/cropsown-registry/dashboard-ui:1.0.0-staging.60@sha256:2c9a08870a3efb5e8ddcaae5e50676d149c03f758de3c9f1579de6410e3383d0` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-staging.60.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.553

<!-- source-commit: 7da87f704f10a5c38af9c663a470b44a73c4ce86 version: 1.0.0-rc.553 -->
Published 2026-11-17. Archive SHA-256 `79806176ef3e901ec86304436f36a2be63d7b8e3e97f420520892f6b9e4d1d1d`.

- Change: One Postman collection for the three registries, passing on New Dev (#306)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7da87f704f10](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7da87f704f10a5c38af9c663a470b44a73c4ce86)
- Changes since 1.0.0-rc.548: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/4b796a51a1fe53e032cce4e65c5f80d4899d4a30...7da87f704f10a5c38af9c663a470b44a73c4ce86

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.553@sha256:24ad7f0a8eaa13efe2c4fa6a962c4a5f29fa46bacc34f77192b0377783b4117a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.553@sha256:be49737a4de1dde3fca9c6fca700b6948556e055ebe63512f7e4d76cc08e87c0` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.553@sha256:37819f81590db71fdd64bc75854b772eb578838f080d715a7743181f783de5f6` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.553@sha256:37819f81590db71fdd64bc75854b772eb578838f080d715a7743181f783de5f6` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.553@sha256:07368b4088f8ce4806d7e83d149835ba872e55ee8b231a50a86d9ce7b0f12e09` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.553@sha256:3819114817167414bea72f1dab750f51498fbf793b52a8ac4be405e1566f2807` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.553@sha256:5b30146c2c0166acd78355c10c357fb6c445e1f46f7caad7753e01cdefb8a045` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.553@sha256:39fc54127c051f9cb55cfedb5be4c00531393629c8108a03c84fc56fcddb1f6e` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.553@sha256:5c3f0e5114cdcd0d338a434a785bfc4da04fb9c39e8e4dba13df750a445fdc3d` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.553.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.548

<!-- source-commit: 4b796a51a1fe53e032cce4e65c5f80d4899d4a30 version: 1.0.0-rc.548 -->
Published 2026-11-16. Archive SHA-256 `c32c60bf2cc077d41aeb9f0f7eab8981ef6165c5858a810b1e4a0af5a76b7587`.

- Change: Staging Crop connector: pull with the refreshed cropsown-ecr secret (#300)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@4b796a51a1fe](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/4b796a51a1fe53e032cce4e65c5f80d4899d4a30)
- Changes since 1.0.0-rc.546: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/5fdc5e0539292209787eed3a69770a02e80d988c...4b796a51a1fe53e032cce4e65c5f80d4899d4a30

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.548@sha256:32879f6e6eb3a8fd9ce04cf4410693cff5796245e65a98cd465bb213567ca608` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.548@sha256:0b6943e400b2cb7b90da6d34155578d5b6df99871534ae75fda9052995d91553` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.548@sha256:226df2c522355284dd0bc6c41418483a24a5612de22ff965e06bb963f28b82bd` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.548@sha256:226df2c522355284dd0bc6c41418483a24a5612de22ff965e06bb963f28b82bd` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.548@sha256:37a16c46f9bc72d3c978935ee8497bc5ccdde129d83f4f714a0a6323b84210e0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.548@sha256:302cb7804722f8a132d2acab230980dd866590586869c3287483174d3fd799f6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.548@sha256:65195e15748c5fc66d8ccea4c05eb3c9e2967494cafe6610865a8c0a337e2517` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.548@sha256:90afe36cbd12efecdebaf973fd0341f766c11a3ecbb068e8ab54bad683e49bdf` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.548@sha256:031db5a476daf90b9882ce2955dd929cf4b558d280023b401f6bd97fbe04c9e1` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.548.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.546

<!-- source-commit: 5fdc5e0539292209787eed3a69770a02e80d988c version: 1.0.0-rc.546 -->
Published 2026-11-16. Archive SHA-256 `2a52f687b61e19a2c100b7beeb2325014f7fc207aa1f9b56588aef7da735a783`.

- Change: Updates on ID generation
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@5fdc5e053929](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/5fdc5e0539292209787eed3a69770a02e80d988c)
- Changes since 1.0.0-rc.543: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/aa9ac712314c6266c163943b8fc9eb7d821d4901...5fdc5e0539292209787eed3a69770a02e80d988c

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.546@sha256:2164c4808b6b11eed2beb1a61f070ec0d2f7e6fe91c46c319a7759a2fd4cd547` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.546@sha256:4d134c4581e10cc6031f247f9f0f5feddc4b9c4b585a268f8dc903ca45a0038f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.546@sha256:30077feb769f6fb924e735b059098ddac9da4e8ea1bf492affcb77de13e84061` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.546@sha256:30077feb769f6fb924e735b059098ddac9da4e8ea1bf492affcb77de13e84061` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.546@sha256:d4f8bcb9ec16d06d21d0f9255f7150e43a35b84252790b90a1d838063eb64570` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.546@sha256:8d1531642a201b98804c12a683938c9bf8afb5221186ae57e80d06e9eb5a1821` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.546@sha256:683eefba5aa96c4e7716201048076fae31cd41cfbef456fb62a2145aeb239328` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.546@sha256:8accb47c1e918ac3b864f8715896cbb8030d98e5cb8394b008e2d92998b0eaba` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.546@sha256:ad3ea8502100012f6a9e4a416f405d925c198b3144d888f5a60c671da07ec460` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.546.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.543

<!-- source-commit: aa9ac712314c6266c163943b8fc9eb7d821d4901 version: 1.0.0-rc.543 -->
Published 2026-11-13. Archive SHA-256 `4efde6b86e3c228b31abd39c2db90ee36023947fae078174b9a77cf881487fb5`.

- Change: Crop Sown ODK: Infestation Land ID not tied to Sowing rows; Type of Infestation single select, as on the web form (#295)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@aa9ac712314c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/aa9ac712314c6266c163943b8fc9eb7d821d4901)
- Changes since 1.0.0-rc.539: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/b19248bf81aca7a495b5bfa3c62527dda439c11a...aa9ac712314c6266c163943b8fc9eb7d821d4901

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.543@sha256:624a1561242bde699a2f849ff0c4952d5578522747ec581af943cb53b27dd215` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.543@sha256:e261957fff1baf329fc3d270d22cd35d12adceac39eb5e161a2efc07002166df` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.543@sha256:f7a9a5f1b7d91b7ec4c34b16a4d7da9ac3f374f0163dc93d774e3a9369a5f26d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.543@sha256:f7a9a5f1b7d91b7ec4c34b16a4d7da9ac3f374f0163dc93d774e3a9369a5f26d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.543@sha256:e653edefc898a6cc2cda75969275f82004f9c4b570c44626a9be71e4a565ddeb` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.543@sha256:ef90551b4735a1534703a48ccfe3cdc7d50c7afabb7bf95ad7984052a2ae9f05` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.543@sha256:f54edf2532af7c3ef97a2e7b3b57000c80a6dc4d96a694539f6950f6570b74f0` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.543@sha256:a707d7af5271f72f3624f0d25d7cc1b8f2dacc5cb155db7658968c8d5e12adf2` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.543@sha256:a06dfce9611bad47bfe315187960d2b8087dee21159e596667b7c36d79952903` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.543.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.539

<!-- source-commit: b19248bf81aca7a495b5bfa3c62527dda439c11a version: 1.0.0-rc.539 -->
Published 2026-11-12. Archive SHA-256 `add5eaa86b8c7c54a2998b6f96e6fb186ba3a1baefc550deb7a72cabb110e7d1`.

- Change: Staging connector on its qa name and the staging Gateway (#292)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@b19248bf81ac](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/b19248bf81aca7a495b5bfa3c62527dda439c11a)
- Changes since 1.0.0-rc.533: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/000d9c195548bfcc1cd57b1f808df87eb1d75227...b19248bf81aca7a495b5bfa3c62527dda439c11a

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.539@sha256:fccb6fd365144b605bc76b8e3d3ec3c86262baeac5b8464af092fbf9072c42b7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.539@sha256:5af77ec125aea1a6b882ef6cfb4c3315fa79c3a477f4cd198dde7239473c50fb` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.539@sha256:eb33785da847c14e2327b797a1b429f08a8c7124ff522c8672e3aa38fff6f519` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.539@sha256:eb33785da847c14e2327b797a1b429f08a8c7124ff522c8672e3aa38fff6f519` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.539@sha256:26ec3f1150143320cb5726eaa311935621184177918b44530338f32503b17caa` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.539@sha256:78ab5544d33c000092715a0690e8bca0e6b71fc97f5ce40abd91eba47bb18292` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.539@sha256:79a37d59f2dd1fe49139731e91732b9cc364c496b64d473145acb4775216374b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.539@sha256:962996e8a43695cbde55299d12b036d7cc4ddd9b960695d466a302a50064ecb9` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.539@sha256:4d8c0b447003606d1967f3ca555198a2f0189ce1e6087b5998dbb322321934cd` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.539.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.533

<!-- source-commit: 000d9c195548bfcc1cd57b1f808df87eb1d75227 version: 1.0.0-rc.533 -->
Published 2026-11-12. Archive SHA-256 `d11b3e304a99dbbde60b32be5f2ba5f14c004b8b3828944b9747ee119a38f2e6`.

- Change: db-seed: pin openg2p-data at the crop samples with pest control codes and cluster land ids (#285)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@000d9c195548](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/000d9c195548bfcc1cd57b1f808df87eb1d75227)
- Changes since 1.0.0-rc.530: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/63f88801416355011ae3f4f786c5debacabfd4b8...000d9c195548bfcc1cd57b1f808df87eb1d75227

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.533@sha256:bfdd069e64cdca54516bcd294802cec7569f9c6666c3a617c1097ce815ba1f2a` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.533@sha256:9f24720fa219035369867fd836a959d224d648c2c7636b9deda9b1b35b0c085f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.533@sha256:7f6d25155f8b1180a4feb5f428e1db87285d188d80b0d339742e773ee7246182` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.533@sha256:7f6d25155f8b1180a4feb5f428e1db87285d188d80b0d339742e773ee7246182` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.533@sha256:5353fb70558451dac4c3c5a88d4482937ed674052dbc2182e3ebecd1f54ca429` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.533@sha256:ec349bdbb2575c2f73b1405d1432fcc0c9dcb9b17844f52772e64b01262c7edb` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.533@sha256:3bd0fc9942a930fdf7ec93286734c4f5ef72eab5a97ea125991fa033415e0e0a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.533@sha256:70494a6c2b6bbba50d5f9904bb1014d0082cbfc6938899923efaf4809ed92b77` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.533@sha256:4095a241e1c391f450f2068732ccc8b4624d4836024ac66339d12ace03ba7d3c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.533.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.530

<!-- source-commit: 63f88801416355011ae3f4f786c5debacabfd4b8 version: 1.0.0-rc.530 -->
Published 2026-11-12. Archive SHA-256 `756bdcfd77cf6381c837d1b94c5b13fc3ced10ceb505eea945b61655e2a5876a`.

- Change: Staging connector moves to the qa.oanstaging.com scope (#276)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@63f888014163](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/63f88801416355011ae3f4f786c5debacabfd4b8)
- Changes since 1.0.0-rc.528: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/9384c7f77f8eb5d4f3a83317e12802a82206e3e7...63f88801416355011ae3f4f786c5debacabfd4b8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.530@sha256:07b1646dd74aed5eaf7c7ea0f38450d6edd59be6a98fbc8fbe799737dce42890` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.530@sha256:0c22114ea7bbf10c65b0d58fd0ad0e5901e3fe8134a80cc80b2599c89431eec6` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.530@sha256:5c6a3dfb66c77bcba33f5a289059f97f4d50dae0d222a8eeb3977fbcda0ddd3d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.530@sha256:5c6a3dfb66c77bcba33f5a289059f97f4d50dae0d222a8eeb3977fbcda0ddd3d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.530@sha256:1331cebadca09f25ee5641796f9680e47aa6e8346e0bec7826b0f6693ab3f738` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.530@sha256:984e29a220898b8a2faf8dc22c94466a993035b0f8bdeb1b80da773966c6b489` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.530@sha256:8e00d378bc8cb5283b9bfcec98fcd7d5b98aef4d7e175189932ab01a8059d442` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.530@sha256:b02af2d78ba216e7f01711f751564567b2bf1cfc4a5d77616786b30339acbc18` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.530@sha256:53e9941f6b9a36b02fb68df65397e1a22fa9d0948b7add796652ae21a3e78d6e` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.530.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.528

<!-- source-commit: 9384c7f77f8eb5d4f3a83317e12802a82206e3e7 version: 1.0.0-rc.528 -->
Published 2026-11-12. Archive SHA-256 `511e31535b4d2d9557660b995681e246d2efb7badbbd18d9dbefdd156d8895fb`.

- Change: Sample loader: no Address section; the land position goes on the Planning rows (#281)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@9384c7f77f8e](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/9384c7f77f8eb5d4f3a83317e12802a82206e3e7)
- Changes since 1.0.0-rc.526: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/afb7129dee430ce96fc115bfa4b4057ab4d96653...9384c7f77f8eb5d4f3a83317e12802a82206e3e7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.528@sha256:f5b1a6587468ad163d1749dc827becff30f7191482672b05ac4dffe72e082c50` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.528@sha256:38d1bdf39008523a0560b1eec5cda335e709f60c5588b558baaf47578ef5b466` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.528@sha256:cddeba4f0e0507ebb3a3f0b20342268ad2dc12cb54c68b8b5ebc7d453990e7ca` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.528@sha256:cddeba4f0e0507ebb3a3f0b20342268ad2dc12cb54c68b8b5ebc7d453990e7ca` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.528@sha256:e8ae1143d40b4e8365d5edb65e18e08e11ad90393db5bcbbd436d89ac6f7dc2f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.528@sha256:d186ca892f87308a2b926cf4f2368bd5c37730756bf89fdb01a91c5e5d46c422` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.528@sha256:bf58c92b5b9b3895f50c8e784a2784937eaecc36be01c7baad58413f7f711b70` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.528@sha256:9bf8605576e41c9c0203d6329500a9f0fdc068ae65849db803464be53b616ee1` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.528@sha256:c1b8bb9f522efda2f593143e3856248cc09b9a1f962e011f549c08bd6f0cd933` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.528.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.526

<!-- source-commit: afb7129dee430ce96fc115bfa4b4057ab4d96653 version: 1.0.0-rc.526 -->
Published 2026-11-12. Archive SHA-256 `0477236dca96af02e7ad75103a80aaed75e0f82261355956e380af2f0ae8f6f8`.

- Change: db-seed: pin openg2p-data at the sample crop records with list codes (#279)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@afb7129dee43](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/afb7129dee430ce96fc115bfa4b4057ab4d96653)
- Changes since 1.0.0-rc.523: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/2af99b4c005ca99de92ed6b35f964a5c7545e646...afb7129dee430ce96fc115bfa4b4057ab4d96653

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.526@sha256:49de9cf471190ff0855f7bf205a1bfc428311da86d156df7bfa3f34086ac7e93` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.526@sha256:b883a5343d7ae1c2e9a5ab05d4895bce1f3f0a8877cf66e235569b354366ac15` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.526@sha256:d71f7ae14362b882f1d2caa46a69050dc4950810564e642cf6acb51332600f26` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.526@sha256:d71f7ae14362b882f1d2caa46a69050dc4950810564e642cf6acb51332600f26` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.526@sha256:9c447a8874f9b3f973ed1442858bbc2ff132d579838d4aabd041add66d749fc8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.526@sha256:6919798848f4f98b424a3d97718a0963d9a0411c3e799bb2adc2abe7ed436d8a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.526@sha256:84cb048360b167d3c8658da625e120674e71410c07e360c8f9a3120856900fea` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.526@sha256:8530c5fa1b3e8fde9d0e0750cba534ef637bc600f1ba691939cbd8a101898325` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.526@sha256:9cc8f6e0f6a826db13a455150e6d19ffa6f818f75f350683fb2366b270dc8240` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.526.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.523

<!-- source-commit: 2af99b4c005ca99de92ed6b35f964a5c7545e646 version: 1.0.0-rc.523 -->
Published 2026-11-11. Archive SHA-256 `0314fb84cb8f61bd72dfeeed93c7cb490de815fdb8ca5089efb2aa976f142b98`.

- Change: AWE callback registration follows the registry's HMAC Secret (#274)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@2af99b4c005c](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/2af99b4c005ca99de92ed6b35f964a5c7545e646)
- Changes since 1.0.0-rc.521: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/6a554d1708b328d97db3307ecbbd44a33dd1b422...2af99b4c005ca99de92ed6b35f964a5c7545e646

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.523@sha256:774ab78dec7d1061511b6da5400cacfac44e88c20a272c49e60d0a05eebf032d` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.523@sha256:24fd80e884c2ad1b6966c5fb2fcfdcb4953603d5611675fc68cab63393c1c574` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.523@sha256:05c7043065c3f3ea56db02797103bd7350106d4b347b23ec3ab95e95887c5849` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.523@sha256:05c7043065c3f3ea56db02797103bd7350106d4b347b23ec3ab95e95887c5849` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.523@sha256:3d7bc0d94d425c1d90afea524761908ac6e5079858c25b118a192c92b0de33ce` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.523@sha256:7096fca354f54f560e27251d9c69c7c76eeb64ad3e5feebce58d2fceffd5c77d` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.523@sha256:83d1e05cc5b6c8fce61b33e9a43c606bbd606afe8ec5160ec4a39ca32beeda47` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.523@sha256:bb01176a357aa3cf79559dc410f0b64b0f7e4eb878595908aea6933ac8442890` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.523@sha256:64d16738ba49e1db08da6ee0188e10681917cfde3e80fd48257cf21c161cd7ee` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.523.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.521

<!-- source-commit: 6a554d1708b328d97db3307ecbbd44a33dd1b422 version: 1.0.0-rc.521 -->
Published 2026-11-11. Archive SHA-256 `a73484f29a2894d82c1effe37213148db9c7a151b6125a98c5bb9284427cb800`.

- Change: Staging connector: sign Farmer-reference deliveries with the crop lookup key (#272)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@6a554d1708b3](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/6a554d1708b328d97db3307ecbbd44a33dd1b422)
- Changes since 1.0.0-rc.519: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/36d4f2277c7a7ac82a8f4d77492fc50b0783fc28...6a554d1708b328d97db3307ecbbd44a33dd1b422

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.521@sha256:0673c76d312112cc2cfdf3e1bbb29f26feed32b3d4a324abeb1c286e51e6dba6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.521@sha256:e5f5849aca2fabfb148b3b759925f39cb5f065252479877a99194473f255dc6a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.521@sha256:1ea2439617bdb2d835fd3b22764c713ac51a202314c7a5f727ba9b977aecdbe5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.521@sha256:1ea2439617bdb2d835fd3b22764c713ac51a202314c7a5f727ba9b977aecdbe5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.521@sha256:d7c53851e888f3159647733cfa7d183d5ee1e8b19960350276994573f2b4f61f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.521@sha256:b4d48ae8ba15519657a0e43ec27805613fa132cbb916507ccbab8d93e627aef9` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.521@sha256:448a628b9780f0dcb2824d2d514177fae9507a1bcb3c49b05b0651afd68c6388` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.521@sha256:ecefc598e0dc2527f72031ceaf16646ec649e1a59581dfad4af470da2942e372` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.521@sha256:627c6be725ae6c60554d601420daba483d4c8442fe5e4cf1a517dd90ca6e1cde` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.521.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.519

<!-- source-commit: 36d4f2277c7a7ac82a8f4d77492fc50b0783fc28 version: 1.0.0-rc.519 -->
Published 2026-11-11. Archive SHA-256 `cfc60a6dc6da0bbc25d69d1491b2852dbef3556845953a2b3cc9dba1f120d8d6`.

- Change: CI: on-demand agents: ECR layer cache, retry on agent loss, real Postgres readiness (#268)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@36d4f2277c7a](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/36d4f2277c7a7ac82a8f4d77492fc50b0783fc28)
- Changes since 1.0.0-rc.512: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/8db1a47c847519997f1c5f21c6fc97f2a96f9d9d...36d4f2277c7a7ac82a8f4d77492fc50b0783fc28

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.519@sha256:4992ed62d3c40daea3bcdcb1199aa4ead72eae69eb2a225282ae9564ae373bae` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.519@sha256:cc907e2e9abf307aa0a4d684eb6273bc9252976fb13af7b678614c6a000c309b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.519@sha256:3e8646709f326091db11cb87736a39d00e7ed041633c7164ab2fb4e0b8abe27f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.519@sha256:3e8646709f326091db11cb87736a39d00e7ed041633c7164ab2fb4e0b8abe27f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.519@sha256:2d0ae5f19fad8ef0e9c3901c9e157af8ff07ea9fe9e0ab148c2c5b2c94f9b9e0` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.519@sha256:f160efa5edbeddfd1eb5d0c026ab650d4ff7e1cea393e4cb12cc365f83b23c34` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.519@sha256:8ceaccaa96c9dc7b6089bfcee4d1f28fc140ff0921e975ea228cdc2ff2fccb2b` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.519@sha256:f10d60601ea34fd5152fd5fbf77e0ed9a4b1ed561859daf8fc76cc65688154d5` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.519@sha256:c23273d0c79280dba3325ebb039f637f5fdf9417839ec5e656e5642eaef04a6a` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.519.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.512

<!-- source-commit: 8db1a47c847519997f1c5f21c6fc97f2a96f9d9d version: 1.0.0-rc.512 -->
Published 2026-11-10. Archive SHA-256 `8bf27f0a16895c95ef705f88e7e697ebe624770a12f542644bc17f657d7e29a0`.

- Change: Staging connector: expect the staging Keycloak issuer (#263)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@8db1a47c8475](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/8db1a47c847519997f1c5f21c6fc97f2a96f9d9d)
- Changes since 1.0.0-rc.508: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/7880d51210c46b996070f8d8413c02bd284bf6b2...8db1a47c847519997f1c5f21c6fc97f2a96f9d9d

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.512@sha256:988099c5d872a8f2733beafe1385c1de15dd494da768a71cb406d97183669cd0` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.512@sha256:148b58776eed7d072ddc6f621fd7282b43b62ae5c753edb65a65e59b0ce3237f` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.512@sha256:1067fa46b08e2a702064d60c914f32dec5067f58cbecfaa376810c2c5feaa742` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.512@sha256:1067fa46b08e2a702064d60c914f32dec5067f58cbecfaa376810c2c5feaa742` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.512@sha256:cbc1c6e637031028d04b195e0c1a5321f972a0a7839d7d80e3f8bb8d98ccd5df` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.512@sha256:22b1898810c2785dd1981295a4c68c4e7c2b75946919a76c1f5418df5552e035` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.512@sha256:dc15203a17ee303ce6f1ac27b4550ffe5dfc27fad010a600514f73aa3fd2c29a` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.512@sha256:6701e33f2b28fbe8f85526f4601de710b4c78c9e10a79b046b010ab486f8c211` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.512@sha256:9ac89fbf35bb645f761d7d1e5334ced71f5af2f59b6081ea71692e2703aa787f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.512.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.508

<!-- source-commit: 7880d51210c46b996070f8d8413c02bd284bf6b2 version: 1.0.0-rc.508 -->
Published 2026-11-10. Archive SHA-256 `a1865db8af0b1313b746d19aa4ee5c3b8bba68f98f8fb898bcee256f5fb516df`.

- Change: Staging connector upgrade: parse on the build agents' bash 4.2 (#258)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@7880d51210c4](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/7880d51210c46b996070f8d8413c02bd284bf6b2)
- Changes since 1.0.0-rc.503: https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/compare/97e9a92e1fb86f20019efb1241102554074d2826...7880d51210c46b996070f8d8413c02bd284bf6b2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.508@sha256:feae223e997182d8507a902c680f812256ca34a49e3f4f500dca6f3710932148` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.508@sha256:eca573befd47fc76888682d8719bfc84349ec1d45dcdaff6939757a71ff2bc86` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.508@sha256:bd3e8ec6f63f0534599698ddeef7d80fa76603bf6a568b2b19a2cf3a2b5be8ff` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.508@sha256:bd3e8ec6f63f0534599698ddeef7d80fa76603bf6a568b2b19a2cf3a2b5be8ff` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.508@sha256:f40d9599491d030de00b3875f90efb28902e72a5b6fed74a575aa3d4788e8913` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.508@sha256:85156a5fd5c605538cf8d4dd8232797b9d87ba1bd316a532b3381994468ad967` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.508@sha256:5b3bf8199becb1320d78527d1b6682afc6c0cee2ec0d83ddb6f4fb3f8805f5f8` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.508@sha256:0fd057d3c61bf32e25f86f6366fce9b007a9293988c2b03100b298e5e8a70e17` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.508@sha256:a4d2d6bc6983c9d43e0b065d1495a7188aa0114067bd3c30ced06ace9a0ec76f` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.508.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

## 1.0.0-rc.503

<!-- source-commit: 97e9a92e1fb86f20019efb1241102554074d2826 version: 1.0.0-rc.503 -->
Published 2026-11-08. Archive SHA-256 `aa5b6dbba51d4e41a90e83470576300eca39947398ea975338e048fa74c40988`.

- Change: Operator job: a parameter to accept a deliberate connector chart change (#253)
- Source: [Centre-for-Open-Societal-Systems/cropsown-regsitry@97e9a92e1fb8](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/commit/97e9a92e1fb86f20019efb1241102554074d2826)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-api:1.0.0-rc.503@sha256:b5443b0e56c10e288200c21789dbcfe0ef2bd0ac7f24d59f1c740dc5197bd0b7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/partner-api:1.0.0-rc.503@sha256:3a0b820e2ab6d44e9e3a69e8602a9f0d3f47d6949640bdfa8c77b3419f9794b8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.503@sha256:eb1f5ddd05fad9a63f0cae4655428a7c46c5c95c87e254b7b27090cf661cbeee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/celery:1.0.0-rc.503@sha256:eb1f5ddd05fad9a63f0cae4655428a7c46c5c95c87e254b7b27090cf661cbeee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/db-seed:1.0.0-rc.503@sha256:c79eb58105666e937558f43724c12bcf617890b99524aabe2e1c309aecd50864` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/staff-ui:1.0.0-rc.503@sha256:8e656d962a466803f02dc43442aac79cf73832b207149cd159080c25eeba3b57` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/sanity-tests:1.0.0-rc.503@sha256:f2eeada6551ff6be1b1b3d4edf07914b1e50f33b7679c53aa05392d4c86d593c` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-api:1.0.0-rc.503@sha256:2dfde9e664de3d1a8f61a8149daede9889e57e3914703d163027046693218739` |
| `dashboardUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/cropsown-registry/dashboard-ui:1.0.0-rc.503@sha256:77e5859ab4b343b897b0d6cfe3c84220e27a6261fba8acf9204e4b0d7565af8c` |

Return to this version:

```sh
helm upgrade cropsown-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-cropsown-registry-1.0.0-rc.503.tgz -n crop --reset-values -f environments/staging/values/cropsown.yaml --wait --timeout 15m
```

