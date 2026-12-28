# openg2p-participant-registry: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

## 0.1.1-staging.2

<!-- source-commit: 50beb9a62d119123420c282eb2916ed60abdbda6 version: 0.1.1-staging.2 -->
Published 2026-12-28. Archive SHA-256 `f5060b4165b8ccdc5f5a0c21f28059ad0439481b5f30f5c6bdd51c9293c652d3`.

- Change: Merge pull request #17 from nirmalnr/docs-staging-values
- Source: [Centre-for-Open-Societal-Systems/participant-registry@50beb9a62d11](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/50beb9a62d119123420c282eb2916ed60abdbda6)
- Changes since 0.1.0-staging.1: https://github.com/Centre-for-Open-Societal-Systems/participant-registry/compare/4fa91af57c810e1c8d70fae1038b68c8cf3f604e...50beb9a62d119123420c282eb2916ed60abdbda6

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.1-staging.2@sha256:7e65e066d9afbd167a4dc6c264c4b5bf14337bfb3437813d40b79758c0dae42b` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.1-staging.2@sha256:4acdb9739df10c9eacad2282de652301de5e6809d75cccd6a29e9d52a20dfde2` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.1-staging.2@sha256:313db1aa25990bb7d9404016611b43fb75d42f383fdf93949937749abcb2a2ee` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.1-staging.2@sha256:313db1aa25990bb7d9404016611b43fb75d42f383fdf93949937749abcb2a2ee` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.1-staging.2@sha256:d5bbfa704a6bfc177a95764e8e58c4efb3f76976a22c00d10ea338ce103fc647` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.1-staging.2@sha256:99e7e8b3acc8e56647a6cdba41ccc18f884004453c669b55767c525a35788ad4` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.1-staging.2@sha256:87b36bc7be285f9d2be3ac4a7c5a899942e3a7515d1f877f2ae21df1598ae9ff` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-participant-registry-0.1.1-staging.2.tgz -n participant-registry --reset-values -f environments/staging/values/participant-registry.yaml --wait --timeout 15m
```

## 0.1.0-staging.1

<!-- source-commit: 4fa91af57c810e1c8d70fae1038b68c8cf3f604e version: 0.1.0-staging.1 -->
Published 2026-12-24. Archive SHA-256 `6e00a83b5ace782706199dcebed97d08bf11dfdae0e460f38ff1fa751f84ae0c`.

- Change: Merge pull request #7 from nirmalnr/staging-deploy-account
- Source: [Centre-for-Open-Societal-Systems/participant-registry@4fa91af57c81](https://github.com/Centre-for-Open-Societal-Systems/participant-registry/commit/4fa91af57c810e1c8d70fae1038b68c8cf3f604e)

| Values path | Image |
| --- | --- |
| `registry.staffApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-api-1.2.2-rc.614:0.1.0-staging.1@sha256:a747832d62894a96c6d819b3177f3b5357399e2315e90cc25bc0314abea4c5c6` |
| `registry.partnerApi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/partner-api-1.2.2-rc.614:0.1.0-staging.1@sha256:bc9d9a62cf76c1a19df0fc1efc136b817a9aee09865176dd33e9391ed86dc20e` |
| `registry.celeryWorker.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-staging.1@sha256:8875caffeece43a16543142ab3e43890f48462060ee316ed3b425c9400097cde` |
| `registry.celeryBeat.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/celery-1.2.2-rc.614:0.1.0-staging.1@sha256:8875caffeece43a16543142ab3e43890f48462060ee316ed3b425c9400097cde` |
| `registry.dbSeed.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/db-seed-1.2.2-rc.614:0.1.0-staging.1@sha256:5d1ee748247f76bb849fda3cba0426bd687ae4e7ce8672627b3044475f4ee6d6` |
| `registry.sanity.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/sanity-tests-1.2.2-rc.614:0.1.0-staging.1@sha256:3397c40f86d944e6235c0766c1c3a3a6eaae3b913d82074a649f03cfb78d5f45` |
| `registry.staffUi.image` | `379220350808.dkr.ecr.ap-south-1.amazonaws.com/eoan/participant-registry/staff-ui-1.2.2-rc.614:0.1.0-staging.1@sha256:4f999edc569f6a9a88857176f6600ab276fbd076f96a2120b6f386be852e5777` |

Return to this version:

```sh
helm upgrade participant-reg https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository/staging/openg2p-participant-registry-0.1.0-staging.1.tgz -n participant-registry --reset-values -f environments/staging/values/participant-registry.yaml --wait --timeout 15m
```

