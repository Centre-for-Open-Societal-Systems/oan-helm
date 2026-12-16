# ATI delivery: ati-platform and Commons through Jenkins

Job `Helm-and-Data/oan-helm-ati` (`ci/jenkins/ati.Jenkinsfile`, defined in `ci/jenkins/jobs/oan-helm-ati.xml`) delivers
one release to ATI (oan-cluster) from `main`, with exactly the pins of that commit. It runs the same install scripts
ATI was installed with by hand (`environments/ati/install/`), so a CI delivery and the runbook install the same thing.

| TARGET | Release / namespace | Pin |
| --- | --- | --- |
| `ati-platform` | `ati-platform` / `infra` | `charts/ati-platform`, as published in `environments/ati/repository/` |
| `commons-base` | `commons` / `commons` | `environments/ati/commons-base.chart` (`<version> <sha256>`) |
| `commons-services` | `commons-services` / `commons` | `environments/ati/commons-services.chart`, checked against `repository/SHA256SUMS`; images pinned by digest in `environments/ati/values/commons-services.yaml` |

| ACTION | What happens |
| --- | --- |
| `plan` | The install script's server dry run (`DIFF=1` / `DRY=1`): sha256 of the pin, hosts check, render. Changes nothing; no approval. |
| `deploy` | Checks green, admin approval, install, smoke check. If the install or the smoke check fails: `helm rollback` to the revision that ran before, smoke check again, build fails. Commons needs `BACKUP_REF` (Helm's rollback restores objects, not data). |
| `rollback` | Checks green, admin approval, `helm rollback` to `ROLLBACK_REVISION` (default: the previous revision), smoke check. |
| `smoke` | The smoke check only. |

Every action first checks the kubeconfig points at ATI's API server, and that the release exists and is `deployed`:
the first install and a failed release stay by hand. The smoke check (`scripts/ci/deliver_ati.sh`,
`scripts/ci/ati_smoke.py`): the release is `deployed`; every Deployment, StatefulSet and DaemonSet it renders rolls
out; every VirtualService and Gateway host answers HTTPS without a server error (`SMOKE_HTTP=0` skips the HTTP part if
the agent cannot reach ATI addresses). Each build archives `dist/ati-<target>.json` (commit, revisions before and after,
result, backup reference).

Only a build started by a person delivers; pushes and scans build and do nothing. To change what ATI runs, change the
pin in a pull request (for example the image references `consent-management`, `mds` and `openg2p-data` publish from
their `main`, by digest), merge it, then run `plan` and `deploy`.

Setup: create the job with `ci/jenkins/apply-job.sh oan-helm-ati prod-ati-platform-kubeconfig prod-commons-kubeconfig
oan-helm-fork-token`. `prod-ati-platform-kubeconfig` needs the rights ati-platform's objects need (infra, istio-system,
cluster-scoped); `prod-commons-kubeconfig` needs namespace `commons`. Both go through `rancher.ati.gov.et`.
