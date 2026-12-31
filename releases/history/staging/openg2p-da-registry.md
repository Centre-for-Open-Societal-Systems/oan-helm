# openg2p-da-registry: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.7-staging.12

<!-- source-commit: 3ae409d842869829a02b7c73522696ca976781b7 version: 1.0.7-staging.12 -->
Published 2026-12-31. Archive SHA-256 `ae2a672c09a76164f45ddbbb165c25b80662aaf9c00832af6c919cfc4281217f`.

- Change: Raise the version on develop after a promotion to staging (#161)
- Source: [Centre-for-Open-Societal-Systems/da-registry@3ae409d84286](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/3ae409d842869829a02b7c73522696ca976781b7)
- Changes since 1.0.6-staging.11: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/035e1d978da6b65239c8c90d3c9b2d775d2ac455...3ae409d842869829a02b7c73522696ca976781b7

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.7-staging.12@sha256:03f0b05179dad932048b1b34512516d1e4c648cfe05d788aec6638029a69c023` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.7-staging.12@sha256:96fa058ce80eafaa557561e366df14cf9086342068ea130e23845af4eadfd511` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.7-staging.12@sha256:0221a90e38660dd4fd5fdd25ed7362b681f06d8a486ae4b870d85f68b3e9e116` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.7-staging.12@sha256:0221a90e38660dd4fd5fdd25ed7362b681f06d8a486ae4b870d85f68b3e9e116` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.7-staging.12@sha256:b6eaae040f2c08ab5695382ecff62dd544ff87b304938799cffb378be1df3d89` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.7-staging.12@sha256:7d45b6744a597813532234ff8241e6eac65ff101136a30455f8e00f7ad077031` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.7-staging.12@sha256:a51e22b5ff5085b647568d0dedeb89ddbef4d7015015ed9aff84c8dcdd606c8c` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.7-staging.12.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.6-staging.11

<!-- source-commit: 035e1d978da6b65239c8c90d3c9b2d775d2ac455 version: 1.0.6-staging.11 -->
Published 2026-12-30. Archive SHA-256 `11f4429027aadfd4593f24ec14217f4515be529c7ea6d300323322e4c2cba285`.

- Change: chore: bump release version to 1.0.6
- Source: [Centre-for-Open-Societal-Systems/da-registry@035e1d978da6](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/035e1d978da6b65239c8c90d3c9b2d775d2ac455)
- Changes since 1.0.5-staging.10: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/5ef40956943b5069ee3cc6c652c4c69a015fd7d5...035e1d978da6b65239c8c90d3c9b2d775d2ac455

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.6-staging.11@sha256:3f173c60cd77ed857e1e0e2c3e3d0181681b1933fe7bcccfd518f9d046d4c4df` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.6-staging.11@sha256:3a14914c7b3b360c2b500d3be0550bb5be8041442e1f9a412f3ead7b662fe378` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-staging.11@sha256:2ab0264081e3d9555799b9bc719ac440e5da150d6e30ce1b304e86b239833194` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.6-staging.11@sha256:2ab0264081e3d9555799b9bc719ac440e5da150d6e30ce1b304e86b239833194` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.6-staging.11@sha256:701d4fe2d3140b3be492476bb2dc1ee1ce1d0a95b1011dcc9792e405841d7f14` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.6-staging.11@sha256:df64454377a4a2c58e71445ae7660113391d5cbd30352588093b5074058f07e3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.6-staging.11@sha256:42add42870c6d54e90acef8baa71299214a6d6852ecfde03b455d58a1a26a8ed` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.6-staging.11.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.5-staging.10

<!-- source-commit: 5ef40956943b5069ee3cc6c652c4c69a015fd7d5 version: 1.0.5-staging.10 -->
Published 2026-12-30. Archive SHA-256 `d50159b63fa1b2c7b596f7a4322a32280772b0bfc8140be4d26acd183174b3b3`.

- Change: chore: bump release version to 1.0.5
- Source: [Centre-for-Open-Societal-Systems/da-registry@5ef40956943b](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/5ef40956943b5069ee3cc6c652c4c69a015fd7d5)
- Changes since 1.0.4-staging.9: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/318879b92b87ebbb5f613c8cfb07ea4145011bd2...5ef40956943b5069ee3cc6c652c4c69a015fd7d5

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.5-staging.10@sha256:e982659205d60296f2bca0908e815a6f61ab435e77535d6c0eb75cd6d90d6c3f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.5-staging.10@sha256:924b45aba1fe9e558ec764f34a0327208320a06f27419750c4aca6a0ce6e878a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-staging.10@sha256:9303eac06ac3162db7e28f0049d468192fd4d9f037579470bb3cfc6708a07869` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.5-staging.10@sha256:9303eac06ac3162db7e28f0049d468192fd4d9f037579470bb3cfc6708a07869` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.5-staging.10@sha256:680d1e79d7afec3a2a1d1ce0f5627fc9c936539a7b432b0befa2d942eac55527` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.5-staging.10@sha256:6fbdc11f95dde15b5c6eee0ff46fe999eb1844978d58a3f2d0b81f50dc269161` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.5-staging.10@sha256:25924d6e7b8a70d76d9d18eaf69333e2206049102e7a30c99505e3e5f5c4df0c` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.5-staging.10.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.4-staging.9

<!-- source-commit: 318879b92b87ebbb5f613c8cfb07ea4145011bd2 version: 1.0.4-staging.9 -->
Published 2026-12-28. Archive SHA-256 `fca22431e0e2387e9f36c46c727b2da1027841df2cafaa66c661f05f9db7e140`.

- Change: chore: bump release version to 1.0.4
- Source: [Centre-for-Open-Societal-Systems/da-registry@318879b92b87](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/318879b92b87ebbb5f613c8cfb07ea4145011bd2)
- Changes since 1.0.3-staging.8: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2c1558628d26440b495a91057eef91c2104bc50e...318879b92b87ebbb5f613c8cfb07ea4145011bd2

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.4-staging.9@sha256:4859acb740b5cff432281ebe4178a3447d3143111968717c251c44bef3dec4a4` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.4-staging.9@sha256:7d87b223b5436fcdd1a339daa017827cd4e1a0175b552c62c059efdd58c85b6d` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-staging.9@sha256:17671f7154eef8fdc922af8627f1bc45d7a483bbc3b12faaebe3e6077c6b92e3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.4-staging.9@sha256:17671f7154eef8fdc922af8627f1bc45d7a483bbc3b12faaebe3e6077c6b92e3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.4-staging.9@sha256:953bfd3cb27051f680f5a5eb1d4c63b936d4cef44d06afa89975e34edffbab4f` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.4-staging.9@sha256:35e7b5e0a5c69e7996c572d7640f27337b38b1cc9d5db6f860402a3fe9129129` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.4-staging.9@sha256:cff4fbcecc957f7f895c7a63eebe39f11c5304e2ef800a5a568a8695a194f0a8` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.4-staging.9.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.3-staging.8

<!-- source-commit: 2c1558628d26440b495a91057eef91c2104bc50e version: 1.0.3-staging.8 -->
Published 2026-12-18. Archive SHA-256 `7d1dae627de00617887270f9e17866fb21571120af12db4f819229b53c40987c`.

- Change: chore: bump release version to 1.0.3
- Source: [Centre-for-Open-Societal-Systems/da-registry@2c1558628d26](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2c1558628d26440b495a91057eef91c2104bc50e)
- Changes since 1.0.2-staging.7: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/d17b942eb2a97acffabcc1a1a08ed56563e37cae...2c1558628d26440b495a91057eef91c2104bc50e

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.3-staging.8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.3-staging.8` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-staging.8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.3-staging.8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.3-staging.8` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.3-staging.8` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.3-staging.8` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.3-staging.8.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.2-staging.7

<!-- source-commit: d17b942eb2a97acffabcc1a1a08ed56563e37cae version: 1.0.2-staging.7 -->
Published 2026-12-16. Archive SHA-256 `8bccfd27a72b68005d7d3979e24dad740fc420064e85a870b5d3a283b11aff97`.

- Change: chore: bump release version to 1.0.2
- Source: [Centre-for-Open-Societal-Systems/da-registry@d17b942eb2a9](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/d17b942eb2a97acffabcc1a1a08ed56563e37cae)
- Changes since 1.0.1-staging.6: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b514a0752e12a2f183cdcf8d4b5a9e746e5e2831...d17b942eb2a97acffabcc1a1a08ed56563e37cae

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.2-staging.7@sha256:cdf9e3bdba6bd5978e223f168a386e7d780c5563faebce822a51a33f7f9565a6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.2-staging.7@sha256:4066c818cf127084f5f259ae54714d9a510f436f0f0a336bb2ec5210a69f028a` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-staging.7@sha256:1fe36cd448442edd9b037b4cc78e0c70a63e24e807ca34e4dba6093411603329` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.2-staging.7@sha256:1fe36cd448442edd9b037b4cc78e0c70a63e24e807ca34e4dba6093411603329` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.2-staging.7@sha256:5362d58bdd4d4528d1d66b062bd90ef289c39fc913f180e408cac053eb8e5a4a` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.2-staging.7@sha256:0de7996b6a4e399a3eb89f457da9c23b593cdc05f0a901d0b01e0f12234bcf06` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.2-staging.7@sha256:3e3d49b91a3192785692ae818037618a441faea733db4c949b81f4ebf3f26c79` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.2-staging.7.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.1-staging.6

<!-- source-commit: b514a0752e12a2f183cdcf8d4b5a9e746e5e2831 version: 1.0.1-staging.6 -->
Published 2026-12-16. Archive SHA-256 `f74e99cb772ebe0c1d2fbe652da3bfffc9732c0846073f4415bde1ff23a6c4a1`.

- Change: Merge pull request #123 from yash7473/feature/da-record-status
- Source: [Centre-for-Open-Societal-Systems/da-registry@b514a0752e12](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b514a0752e12a2f183cdcf8d4b5a9e746e5e2831)
- Changes since 1.0.1-staging.5: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/672622d351c01a1ba145d74019266491f2ab6eed...b514a0752e12a2f183cdcf8d4b5a9e746e5e2831

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-staging.6@sha256:5d7e69af262e2c9da59dba6561b214801a08a8c7c094e4658ae2fe6a8a8fd71f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-staging.6@sha256:53dfab1fdf0a42fea61492446adc84fd43de4788695712d5d7fac4de3928841e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.6@sha256:79a7a957ad09b601a230e0bffacff2d4014c2d74c4456c4b31884fb7ea241ed8` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.6@sha256:79a7a957ad09b601a230e0bffacff2d4014c2d74c4456c4b31884fb7ea241ed8` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-staging.6@sha256:8ea2ee4ec1bb76daa5e65857137afff761a0dc8fbe93505e2cc3d7c97995b657` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-staging.6@sha256:48ef3460fc87e5cacfc67d6ba929e0aaa0bac20a6a9224b465955cc46c0e074f` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-staging.6@sha256:4004f9c008ea068988c983dc8d15fa4f3d15be434cfa308ae4e43a8e47617ff9` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.1-staging.6.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.1-staging.5

<!-- source-commit: 672622d351c01a1ba145d74019266491f2ab6eed version: 1.0.1-staging.5 -->
Published 2026-12-15. Archive SHA-256 `ce0c1284ca9b5bcce879b09f516156e42089d8ee1b531d5e3a1d5cf5c96cb382`.

- Change: Offer the bulk upload sample file in the Import from file dialog (#114)
- Source: [Centre-for-Open-Societal-Systems/da-registry@672622d351c0](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/672622d351c01a1ba145d74019266491f2ab6eed)
- Changes since 1.0.1-staging.4: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/e3526249f843b6b8db8bde205467bd7402a033b4...672622d351c01a1ba145d74019266491f2ab6eed

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-staging.5@sha256:76729fd8e95001ebf9ad23d460fe812a7b4e850435faa0dd94fe0d2ab04d065f` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-staging.5@sha256:c3c5d8926f52642ef6fc8d36154eee9c4df273ac01e978ace85a63e3683dcbd7` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.5@sha256:4685a54d50ef186103a6631bc65856d8a38bcebba7b9c8a82713f06c3c3c2511` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.5@sha256:4685a54d50ef186103a6631bc65856d8a38bcebba7b9c8a82713f06c3c3c2511` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-staging.5@sha256:f3681e545aa786b69dbe8dd369a5c18619c62046974bd1815cb9f8be5591dc65` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-staging.5@sha256:588fc274828a6317c9af75e1c7b7a49dd32882035b924648a8b445be46c994e3` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-staging.5@sha256:226393942526b743d39a9370cbf66c0544c24583e046cb71ca3c3dcb9d3cf5e6` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.1-staging.5.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.1-staging.4

<!-- source-commit: e3526249f843b6b8db8bde205467bd7402a033b4 version: 1.0.1-staging.4 -->
Published 2026-12-12. Archive SHA-256 `b969b4b7cefd9a4fee9fbfd8c13a18b08b2205932eef73cb89c1794e483188b0`.

- Change: Merge pull request #109 from yash7473/fix/date-bounds-crash
- Source: [Centre-for-Open-Societal-Systems/da-registry@e3526249f843](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/e3526249f843b6b8db8bde205467bd7402a033b4)
- Changes since 1.0.1-staging.3: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/94f5b473d7fc5845d55228ba982c2114740cae72...e3526249f843b6b8db8bde205467bd7402a033b4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-staging.4@sha256:073dfc87bf81dbc1a3cc33ac2ab2eed3f19c52e1eb9e9dcec99b0f43ba02d748` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-staging.4@sha256:e848e2a78add053296e1f274b99ad619973f47a7d613c62298ffb3b1ba90c515` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.4@sha256:a1e45fdfe31489a1c26d0d1fcefa71f3d2bae40d1d00ddf2dee26d7ec3e0979f` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.4@sha256:a1e45fdfe31489a1c26d0d1fcefa71f3d2bae40d1d00ddf2dee26d7ec3e0979f` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-staging.4@sha256:e7b2c5ac1c2547b71331b9ead5bde8bfa6fc69b28d74fd76236327bc20ee2263` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-staging.4@sha256:1b478f952e51bb8f32a3f9165096e0ea0db881382b02f9a49b7179e583608bdd` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-staging.4@sha256:fe4050012d4c53d5c69d5dbd06f712b10f8c1f0d7b1c4094dfe1862b6726fdbf` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.1-staging.4.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.1-staging.3

<!-- source-commit: 94f5b473d7fc5845d55228ba982c2114740cae72 version: 1.0.1-staging.3 -->
Published 2026-12-08. Archive SHA-256 `8ee2c263beb9a05362e1aa11e018f23e5bfd2dd2a69c3fcb8a5b3e5374eeb66f`.

- Change: Remove unused schema_compat, pin local Keycloak, tighten extension metadata (#98)
- Source: [Centre-for-Open-Societal-Systems/da-registry@94f5b473d7fc](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/94f5b473d7fc5845d55228ba982c2114740cae72)
- Changes since 1.0.1-staging.2: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/c7ed73bc789fd71e19059a8318b2e9340aaa3848...94f5b473d7fc5845d55228ba982c2114740cae72

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-staging.3@sha256:358e93ce95d13060f84b2d54ae8176b1d16c04dcf0e834ec3662d214b9a2ac75` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-staging.3@sha256:aaac10040bd34285d3d3b6ac7b62adf9f75c8dc3438173cefbf0ef98c2269f87` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.3@sha256:e3a18cfdac518b6b4ff6a18c3b6e28c58124b6cea551d549f409ab8223b3b5f3` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.3@sha256:e3a18cfdac518b6b4ff6a18c3b6e28c58124b6cea551d549f409ab8223b3b5f3` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-staging.3@sha256:b8f7a28ca2fa322ae94606461dc81b0b294b4233ce2d0b3accf9f4f44a5e3ffa` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-staging.3@sha256:1a6f024da0f429a3663bd88332d2cb5071e33438b8cb12ac72100ccc49f04b54` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-staging.3@sha256:e9d0bd65d72f675a934137b20e2433e9a124abfa3a8e2a0524084bc99fbc696f` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.1-staging.3.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.1-staging.2

<!-- source-commit: c7ed73bc789fd71e19059a8318b2e9340aaa3848 version: 1.0.1-staging.2 -->
Published 2026-12-07. Archive SHA-256 `5f1f21fe8429da35ba9c22d997d6e4256b61dc7dee1bcdceb1799e6f33c84870`.

- Change: Merge pull request #95 from asmitonweb/docs/delivery-standard
- Source: [Centre-for-Open-Societal-Systems/da-registry@c7ed73bc789f](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/c7ed73bc789fd71e19059a8318b2e9340aaa3848)
- Changes since 1.0.1-staging.1: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/16794c901ad503bf476425ddfbcf188f3b56c0b8...c7ed73bc789fd71e19059a8318b2e9340aaa3848

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-staging.2@sha256:da7e56c9e475b6b4a8d65e94b96cd4a20a74536a69509e55624bef9974a346a8` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-staging.2@sha256:00466cf0e6ebf465b69a9864be86555acf163a05cebde77d5c7881c9c527f306` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.2@sha256:85900b679cd8142df6928ad17cb28fb188f857208d530e3c4501cedd92979269` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.2@sha256:85900b679cd8142df6928ad17cb28fb188f857208d530e3c4501cedd92979269` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-staging.2@sha256:034a619828a1a04e6c3d14105b1936e7eaf246ffd4c228eabde968ea4220677c` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-staging.2@sha256:d1ceba403deeaa9f56bfb228e7691764e770558554d30b4a2fdfae9c16790d37` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-staging.2@sha256:cbd9cb140b40cd331153edd599ec25740f9f141fb22fd64087588667bf7d893d` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.1-staging.2.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.1-staging.1

<!-- source-commit: 16794c901ad503bf476425ddfbcf188f3b56c0b8 version: 1.0.1-staging.1 -->
Published 2026-11-29. Archive SHA-256 `e71fa9ad8b6dfcf308125a39e9404e8566e74ad2d3b32fc05a810bc29029ca62`.

- Change: Merge pull request #90 from yash7473/feat/executive-officer-zone-location
- Source: [Centre-for-Open-Societal-Systems/da-registry@16794c901ad5](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/16794c901ad503bf476425ddfbcf188f3b56c0b8)
- Changes since 1.0.0-rc.101: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/f9a4aabe4080e8ac60829f2629565339f768d4a4...16794c901ad503bf476425ddfbcf188f3b56c0b8

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-api-1.2.2-rc.614:1.0.1-staging.1@sha256:5403fc3204da83a0aa9f56d8c866294393806a946bea7fc01c50d6ca6dd8d5c5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/partner-api-1.2.2-rc.614:1.0.1-staging.1@sha256:9697168ccc4340e0e5010f3e7f3f4c79f6c5fab335c37e3d1d47d90efab5f4d1` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.1@sha256:22d37312040171a6ef80a55ac5033741d9047ab011b91b4aaaeaa846165fad22` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/celery-1.2.2-rc.614:1.0.1-staging.1@sha256:22d37312040171a6ef80a55ac5033741d9047ab011b91b4aaaeaa846165fad22` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/db-seed-1.2.2-rc.614:1.0.1-staging.1@sha256:cbf3d3baf7db58486e19c5098847430a2c7edafdb40e632b3e1283af559a8bbd` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/sanity-tests-1.2.2-rc.614:1.0.1-staging.1@sha256:4291a3226147f6a379e7a669c2fb67c3420773aa9077b6b1da415f3013472da2` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/da-registry/staff-ui-1.2.2-rc.614:1.0.1-staging.1@sha256:1cc4debd5eac6164f23fda4a44cbdcb6753b61ce0daaf48caea3f1d2e3ee5841` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.1-staging.1.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.0-rc.101

<!-- source-commit: f9a4aabe4080e8ac60829f2629565339f768d4a4 version: 1.0.0-rc.101 -->
Published 2026-11-12. Archive SHA-256 `78099c39fcd75e58d59a9bea86149a9c8772efc3aa5f91f7785e949bebe1c6d9`.

- Change: Enter sample DAs as the signed-in submit user (#61)
- Source: [Centre-for-Open-Societal-Systems/da-registry@f9a4aabe4080](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/f9a4aabe4080e8ac60829f2629565339f768d4a4)
- Changes since 1.0.0-rc.97: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/2fb048e4f5f63e5004cdc88092535096d807367b...f9a4aabe4080e8ac60829f2629565339f768d4a4

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1.0.0-rc.101@sha256:70c7b38ea95006e5397893ebba0cc81f0c60ad99cf1a6bf10c0cfbb0245776f7` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1.0.0-rc.101@sha256:26a2e0ddc0af44d596b7d83d0e95486f9b8f23530ca589b4603be46ffd1d3ced` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.101@sha256:30e1ac7ee1fd7bb8169c3b504c77ab9cbfe7d5bff867c71bf22467bcd13a052d` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.101@sha256:30e1ac7ee1fd7bb8169c3b504c77ab9cbfe7d5bff867c71bf22467bcd13a052d` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1.0.0-rc.101@sha256:afc15f5ccb8fa2c5a27243ffc742b44587aedf9b6c0455a39f227810ae1a9e41` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1.0.0-rc.101@sha256:bc33f76efe83c4b61bd05b381e8c7b25abc3d7e490181334954be6aa38d62231` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.0-rc.101.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.0-rc.97

<!-- source-commit: 2fb048e4f5f63e5004cdc88092535096d807367b version: 1.0.0-rc.97 -->
Published 2026-11-12. Archive SHA-256 `b715bdb76e4a22d246adc89e90c6542d87b155a3e70cad6357cc88ff457b817e`.

- Change: Sample DA loader: sign the approvers in again (#58)
- Source: [Centre-for-Open-Societal-Systems/da-registry@2fb048e4f5f6](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/2fb048e4f5f63e5004cdc88092535096d807367b)
- Changes since 1.0.0-rc.91: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/b2eea8171fadc4c9dcb1c953e2511cc70ff87530...2fb048e4f5f63e5004cdc88092535096d807367b

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1.0.0-rc.97@sha256:7b2fa585607c276d1f1015a91d34939b302841b192dcf85aaca7f81d02f39103` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1.0.0-rc.97@sha256:b402b4463b4397fd16c39ccac4518322d6cd5633e6169c5ecbf916f9d97af26c` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.97@sha256:9fb1a2e82d7a8416a736722febbe4037c53de5d3d79d8abab2775006d1ad0978` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.97@sha256:9fb1a2e82d7a8416a736722febbe4037c53de5d3d79d8abab2775006d1ad0978` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1.0.0-rc.97@sha256:fe4bb519e56829293feb52249cfc211d584cdee55d7006eb9de5855a70510d6a` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1.0.0-rc.97@sha256:2e9775f55f12875fb0d8b683c71ff8e289d9941f9542d50b45fd05c1bef30282` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.0-rc.97.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.0-rc.91

<!-- source-commit: b2eea8171fadc4c9dcb1c953e2511cc70ff87530 version: 1.0.0-rc.91 -->
Published 2026-11-10. Archive SHA-256 `b58954286fa7e89f58d3dba6dfdf0d78da71529e07972d269ddb4874521bf523`.

- Change: Add a load sample data option to the staging build (#51)
- Source: [Centre-for-Open-Societal-Systems/da-registry@b2eea8171fad](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/b2eea8171fadc4c9dcb1c953e2511cc70ff87530)
- Changes since 1.0.0-rc.89: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/ea2fa29f43af527d4a7d8345f8b62db413d93408...b2eea8171fadc4c9dcb1c953e2511cc70ff87530

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1.0.0-rc.91@sha256:1e4f683b907e9c0293c1d28b6b4ff0dabecc12b7e53e83f30aa94e68c9625b51` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1.0.0-rc.91@sha256:a1b549c78151990dd29e5b620e52489efd1f0052478bcf422e430305f8d47722` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.91@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.91@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1.0.0-rc.91@sha256:cb8cfdc0dc07a826c089c9b33f6cc4f991d08c210a6f4022dff6413a5f20b6ef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1.0.0-rc.91@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.0-rc.91.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.0-rc.89

<!-- source-commit: ea2fa29f43af527d4a7d8345f8b62db413d93408 version: 1.0.0-rc.89 -->
Published 2026-11-10. Archive SHA-256 `423c90bf1cb2a645bcd00b510d75414313602fa3b6453e7f4a5bcb45e8dfd338`.

- Change: Right-align and group every number widget in the DA register (#49)
- Source: [Centre-for-Open-Societal-Systems/da-registry@ea2fa29f43af](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/ea2fa29f43af527d4a7d8345f8b62db413d93408)
- Changes since 1.0.0-rc.87: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/acf5e374a852bf6fe634de6f100dc4e7f845f058...ea2fa29f43af527d4a7d8345f8b62db413d93408

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1.0.0-rc.89@sha256:1e4f683b907e9c0293c1d28b6b4ff0dabecc12b7e53e83f30aa94e68c9625b51` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1.0.0-rc.89@sha256:a1b549c78151990dd29e5b620e52489efd1f0052478bcf422e430305f8d47722` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.89@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.89@sha256:39edbb87e7caa7cb3e8954c6e637e73169e5e42da64d126dc7abe8b03c093ce5` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1.0.0-rc.89@sha256:cb8cfdc0dc07a826c089c9b33f6cc4f991d08c210a6f4022dff6413a5f20b6ef` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1.0.0-rc.89@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.0-rc.89.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.0-rc.87

<!-- source-commit: acf5e374a852bf6fe634de6f100dc4e7f845f058 version: 1.0.0-rc.87 -->
Published 2026-11-08. Archive SHA-256 `bd75f833d358747446b2cbc2fcbb8987657fde2a57454bf75c815c1385e85de8`.

- Change: DA staging deploys on merge with no Build with Parameters (#47)
- Source: [Centre-for-Open-Societal-Systems/da-registry@acf5e374a852](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/acf5e374a852bf6fe634de6f100dc4e7f845f058)
- Changes since 1.0.0-rc.84: https://github.com/Centre-for-Open-Societal-Systems/da-registry/compare/9dc1ebfea8706c5d2d5332c1220210e15c407be8...acf5e374a852bf6fe634de6f100dc4e7f845f058

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1.0.0-rc.87@sha256:0d67b3258027f84a36137a9c9303ff9b31148e8f6091d2f67d0fc17a5d8e53ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1.0.0-rc.87@sha256:82527bb1fe813d1055b1cec04a1228cebeed8523b330a9dfff754e575b682a60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.87@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.87@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1.0.0-rc.87@sha256:0bf44c81d90d5012ecdfcb6c7837c1b79c9af0fc8191183a52a19d0a2c56853c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1.0.0-rc.87@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.0-rc.87.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

## 1.0.0-rc.84

<!-- source-commit: 9dc1ebfea8706c5d2d5332c1220210e15c407be8 version: 1.0.0-rc.84 -->
Published 2026-11-05. Archive SHA-256 `ae48b9fa2e20f097c7ba1d8943247737c79c2d9e4b8cfc5c5a938d92cae65a47`.

- Change: Merge pull request #43 from asmitonweb/promote-staging-without-rebuilding
- Source: [Centre-for-Open-Societal-Systems/da-registry@9dc1ebfea870](https://github.com/Centre-for-Open-Societal-Systems/da-registry/commit/9dc1ebfea8706c5d2d5332c1220210e15c407be8)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-api:1.0.0-rc.84@sha256:0d67b3258027f84a36137a9c9303ff9b31148e8f6091d2f67d0fc17a5d8e53ab` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/partner-api:1.0.0-rc.84@sha256:82527bb1fe813d1055b1cec04a1228cebeed8523b330a9dfff754e575b682a60` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.84@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/celery:1.0.0-rc.84@sha256:a1fb9d4ccbc8d86bf7265ea7fbdc58d05b234f4e236154bf0d1bea8eab09241a` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/db-seed:1.0.0-rc.84@sha256:0bf44c81d90d5012ecdfcb6c7837c1b79c9af0fc8191183a52a19d0a2c56853c` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/openg2p/da-registry/staff-ui:1.0.0-rc.84@sha256:2e7beae5f18882d342203f5b49bd2248ae13a5239bfd8ed0fa0a5780e1c40281` |

Return to this version:

```sh
helm upgrade da-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-da-registry-1.0.0-rc.84.tgz -n da-registry --reset-values -f environments/staging/values/da.yaml --wait --timeout 15m
```

