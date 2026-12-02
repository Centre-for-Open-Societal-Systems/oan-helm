# ATI: requirements for merging `environments/ati` into upstream `main` (2026-12-02)

What has to be true for this branch, and every later ATI PR, to merge into
`Centre-for-Open-Societal-Systems/oan-helm` `main` and keep working. This document is only the list: none of the
changes below are made in this PR.

## Current state

| | |
|---|---|
| Source branch | `suresh2692/oan-helm` `ati-onprem` @ `f396c9ab` (16 commits), the branch Rancher's `ati-helm` repository reads |
| Scope | 70 new files, all under `environments/ati/`; nothing else in the repository changes |
| Base | upstream `main`; the branch is 169 commits behind it, with no overlapping files, so the merge has no conflicts |
| Upstream CI ("Validate Helm charts") | passed on this content (protected paths, `scripts/validate.py --package`, unit tests) |
| Merge | needs a maintainer with write access to upstream |

## 1. Required at merge

1. **Merge with "Create a merge commit"** (upstream's usual method), not squash or rebase. A squash or rebase gives
   the commits new ids, so `ati-onprem` is no longer part of `main`; the next PR from it then shows all 16 commits
   again and conflicts on every file changed since.
2. **The PR head must equal `suresh2692:ati-onprem`.** If the PR comes from a copy of the branch (another fork),
   commits pushed to `suresh2692:ati-onprem` after it was opened are not in the PR: push them to the copy before merging.

## 2. Required right after merge (one follow-up PR)

Three files still name the fork as the source of truth:

| File | Points at now | Change to |
|---|---|---|
| `RANCHER.md:13` (repository table) and `:28` ("Commit and push `ati-onprem`") | `https://raw.githubusercontent.com/suresh2692/oan-helm/ati-onprem/environments/ati/repository` | `https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/environments/ati/repository`; step 3 becomes "open a PR to upstream `main`; after it merges, Refresh `ati-helm`" |
| `install/publish-chart.sh:3` (comment) | same fork URL | same upstream URL (comment only) |
| `charts/ati-platform/app-readme.md:11` | "`suresh2692/oan-helm` repository, branch `ati-onprem`" | "`Centre-for-Open-Societal-Systems/oan-helm`, branch `main`" |

`app-readme.md` is inside the chart, so that PR must also **bump `Chart.yaml` to 0.5.1 and run
`install/publish-chart.sh`**. Otherwise `install/ati-platform.sh` refuses to run, because its `CHECK=1` compares the
chart source with the published package.

Then in Rancher: Apps → Repositories → `ati-helm` → Edit Config → set the Index URL to the upstream URL above → Save →
Refresh; Apps → Charts should list ATI platform 0.5.1. Switch only after the follow-up PR is on `main`: the upstream
URL returns 404 until `environments/ati/repository/index.yaml` is there. Until the switch, Rancher keeps reading the
fork, which still works but doesn't show versions published only upstream.

## 3. Rules for every later ATI PR

1. **Branch from current upstream `main`**: `git fetch upstream && git switch -c ati/<topic> upstream/main`. If
   `ati-onprem` stays in use, `git merge upstream/main` into it first.
2. **Touch only `environments/ati/**`.** Never the top-level `repository/`, `releases/artifacts.json`,
   `releases/current.yaml`, `releases/channels*.json|yaml`, `releases/history/` or `CHANGELOG.md`:
   `scripts/check_protected_paths.py` fails such a PR, and on `main` only `github-actions[bot]` may write them.
   `environments/ati/repository/` is not on that list.
3. **A chart change means a version bump and a publish in the same PR**: edit `charts/ati-platform`, bump `version`
   in `Chart.yaml`, run `install/publish-chart.sh`, and commit the new `.tgz` and `index.yaml`. A published version never
   changes. CI does not catch a missed publish, but `install/ati-platform.sh` then stops.
4. **Before pushing:**
   - `CHECK=1 environments/ati/install/publish-chart.sh` (the chart source matches the package)
   - `helm lint` / `helm template` of `charts/ati-platform` with `values/domain.yaml` + `values/ati-platform.yaml`
   - `python scripts/validate.py --package` and `python -m unittest discover -s scripts -p 'test_*.py'` (what CI runs)
5. **Install only from `main`.** Run `install/*.sh` from an upstream `main` checkout after the PR merges, so the cluster,
   Rancher and git show the same version.
6. **No secrets in git.** The `install/*-secrets.sh` scripts read files kept outside the repository; upstream
   `.gitignore` already ignores `private-values*.yaml`, `*.kubeconfig` and `.env*`.
7. **Values changed in Rancher go back to git** (`values/*.yaml`, by PR); otherwise the next scripted install
   reverts them (RANCHER.md, "Rule").

## 4. Open decisions for oan-helm maintainers

- [ ] **A hand-published Helm repository in `environments/ati/repository/`.** Upstream's rule is that packages are
  written only by `release.yaml` after a merge; ATI's folder passes CI only because it is not under the top-level
  `repository/`. Either (a) accept it as an environment-local repository and note it in CONTRIBUTING.md, or (b) move
  `ati-platform` to `charts/` and let `release.yaml` version and publish it (it must be added to `EXPECTED` in
  `scripts/validate.py`). Suggested: (a) now, (b) if more environments need their own charts.
- [ ] **Who merges ATI PRs**: add a CODEOWNERS entry for `environments/ati/`, or give the ATI maintainers write
  access, so urgent changes (for example a database-router change) don't wait.
- [ ] **Where ATI PRs come from**: opened by suresh from `suresh2692/oan-helm`, or with collaborators added on that
  fork. Opening a PR from someone else's fork fails with "must be a collaborator".

## 5. What was checked

| Check | Result |
|---|---|
| Upstream CI "Validate Helm charts" on this content | passed |
| Local merge into upstream `main` | clean, no conflicts |
| `helm lint charts/ati-platform` with the ATI values | passed (info only: no icon) |
| `helm template` with the ATI values | 53 objects, no errors |
| `repository/ati-platform-0.5.0.tgz` vs chart source | same (`Chart.yaml` only reordered by `helm package`) |
| Secret scan of the diff | no credentials; the db-router password is generated in the cluster |
| Upstream workflows triggered by these paths | none: `release.yaml` runs on `charts/**`, `publish-channels.yaml` on `repository/{develop,staging,release}/**` |
| References to the fork in `environments/ati` | 3 files (section 2) |
| Internal IPs and ECR account id in the docs | already present in `environments/staging`, so nothing newly exposed |
