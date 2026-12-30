# openg2p-farmer-registry: main history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 1.0.16-main.7

<!-- source-commit: 823644b6ecf48da724f9d7867ba9f94f4205cd63 version: 1.0.16-main.7 -->
Published 2026-12-29. Archive SHA-256 `281fad68a1878e0e5188bdb1c347487eb1c6e46f2150edcf6cc0e33d219affe7`.

- Change: Merge pull request #550 from Centre-for-Open-Societal-Systems/staging
- Source: [Centre-for-Open-Societal-Systems/farmer-registry@823644b6ecf4](https://github.com/Centre-for-Open-Societal-Systems/farmer-registry/commit/823644b6ecf48da724f9d7867ba9f94f4205cd63)

| Values path | Image |
| --- | --- |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-ui-1.2.2-rc.625:1.0.16-main.7@sha256:6e9e3f133d2ee59d26afe8e6cdef2fbbace710214e611c0b37cf99a2f8106fab` |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/staff-api-1.2.2-rc.625:1.0.16-main.7@sha256:05679d108c8cd1d8c7842375e64b2417a9e46ae685125429d70be3991f94a9d5` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/partner-api-1.2.2-rc.625:1.0.16-main.7@sha256:70409e4e078c6c665a970fdd6e6120b553072f63acd862071512251daa1d247b` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-main.7@sha256:7d5408a0a11e225babb4a4df2f68314fbbac1f64dfe8bc095fc7086885385211` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/celery-1.2.2-rc.625:1.0.16-main.7@sha256:7d5408a0a11e225babb4a4df2f68314fbbac1f64dfe8bc095fc7086885385211` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/db-seed-1.2.2-rc.625:1.0.16-main.7@sha256:43340a1e8c3a63ff24481f1d79c509a352b948b6a4022cd057b7fb4620d6da70` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/sanity-tests-1.2.2-rc.625:1.0.16-main.7@sha256:856dff43c99d07bbda42da223f64fb71a6b299e338a1ed13cbd77874e02ab312` |
| `analytics.dashboards.image` | `apachesuperset.docker.scarf.sh/apache/superset:4.0.1` |
| `dashboardApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/farmer-registry/dashboard-api@sha256:fee4d5bfefd6cb16b1be0f4558b5170b21f0fdd3ac37c2789b4450d0a1385a97` |
| `dciSigning.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `dciSigning.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |
| `registrantAuth.images.kubectl` | `docker.io/alpine/k8s@sha256:b0523f0a244ddc4c8e055aa335c040d3d78b3ead5528f4544395f7f9f69c7b68` |
| `registrantAuth.images.postgres` | `docker.io/openg2p/postgresql@sha256:65b6faa9f30de7dc89f63f055a3dd3e4ba0334172ee95c8badf49da0d08ef1c0` |

Return to this version:

```sh
helm upgrade farmer-registry https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/main/openg2p-farmer-registry-1.0.16-main.7.tgz -n farmer --reset-values -f environments/ati/values/farmer.yaml --wait --timeout 15m
```

