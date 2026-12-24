# openg2p-participant-registry: staging history

Newest first. Written by scripts/publish_channels.py. See docs/rollback.md before rolling back.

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

