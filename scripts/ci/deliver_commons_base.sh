#!/usr/bin/env bash
# Deliver the Commons base release (commons, chart openg2p-commons-base) to one environment from this checkout of main.
# Run through deliver_staging_commons_base.sh and deliver_dev_commons_base.sh by the Commons Jenkinsfiles.
#
#   deliver_commons_base.sh <staging|dev>
#
# 1. The chart is the OpenG2P archive named by environments/<env>/commons-base.chart ("<version> <sha256>"),
#    downloaded from the OpenG2P Helm repository and checked against that sha256. OpenG2P can republish a version, so
#    the hash, not the version, decides what is delivered.
# 2. Values: the release keeps its saved values (a full copy of the chart defaults with the environment's passwords), and
#    environments/<env>/values/commons-base.yaml is applied over them with --reuse-values. The saved values cannot be
#    rebuilt from git, so --reset-values is never used here.
# 3. --reuse-values does not pick up the defaults of a new chart version, so this delivers only the version the
#    release already runs. A chart version change is a reviewed manual upgrade; after it, the pin is moved to match.
# 4. What the environment runs is recorded in ConfigMap commons-base-delivery (pin, archive sha256, sha256 of the overlay,
#    commit). If the cluster already runs exactly this, nothing is done; otherwise it is delivered, so a failed or
#    skipped delivery is caught up by the next build of main.
# 5. A server-side dry run, then helm upgrade --reuse-values --atomic --wait: a failed upgrade is rolled back by Helm.
#    The record is written only after a successful upgrade.
# 6. Only with SEED_NOVU_WORKFLOWS=true (New Dev): the run also sets novu.workflowsJob.enabled=true, so the chart's job
#    loads the Novu workflows once. The job replaces workflows of the same id, so it is never left on: the overlay
#    keeps it false, and the record of such a run carries "novu-workflows=seed", so the next normal run differs from it
#    and re-applies the overlay (false) over the saved value. The script waits for the job and prints its log if it fails.
#
# Needs KUBECONFIG, helm, kubectl and curl. HELM_TIMEOUT defaults to 30m.
set -euo pipefail
env=${1:?usage: deliver_commons_base.sh <staging|dev>}
case "$env" in staging) label=staging ;; dev) label="New Dev" ;; *) echo "unknown environment: $env" >&2; exit 1 ;; esac
release=commons namespace=commons record=commons-base-delivery chart=openg2p-commons-base
repository=${OPENG2P_HELM_REPOSITORY:-https://openg2p.github.io/openg2p-helm}
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
values="$root/environments/$env/values/commons-base.yaml"
read -r version sha < "$root/environments/$env/commons-base.chart" || true  # a missing final newline must not stop the script; the check below decides
[[ "$version" && "$sha" =~ ^[0-9a-f]{64}$ ]] || { echo "environments/$env/commons-base.chart must be '<version> <sha256>'" >&2; exit 1; }

seed=${SEED_NOVU_WORKFLOWS:-false}
case "$seed" in true|false) ;; *) echo "SEED_NOVU_WORKFLOWS must be true or false" >&2; exit 1 ;; esac
if [ "$seed" = true ] && [ "$env" != dev ]; then
  echo "SEED_NOVU_WORKFLOWS is for New Dev only" >&2; exit 1
fi

values_sha=$(sha256sum "$values" | cut -d' ' -f1)
wanted="chart=$version archive=$sha values=$values_sha"
[ "$seed" = true ] && wanted="$wanted novu-workflows=seed"
running=$(kubectl get configmap "$record" -n "$namespace" -o jsonpath='{.data.delivered}' 2>/dev/null || true)
if [ "$running" = "$wanted" ]; then
  echo "$label already runs $release $chart-$version with these values; nothing to deliver"
  exit 0
fi

installed=$(helm list -n "$namespace" --filter "^$release\$" -o json | python3 -c 'import json,sys; r=json.load(sys.stdin); print(r[0]["chart"] if r else "")')
if [ "$installed" != "$chart-$version" ]; then
  echo "release $release runs '${installed:-nothing}', the pin is $chart-$version: --reuse-values cannot change the chart" \
       "version safely. Upgrade by hand (reviewed), then move environments/$env/commons-base.chart." >&2
  exit 1
fi
echo "delivering $release $chart-$version ($label runs: ${running:-no record})"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
archive="$work/$chart-$version.tgz"
curl -fsSL --retry 3 -o "$archive" "$repository/$chart-$version.tgz"
echo "$sha  $archive" | sha256sum -c --quiet - \
  || { echo "$chart-$version.tgz from $repository does not match the pinned sha256" >&2; exit 1; }

flags=(-n "$namespace" --reuse-values -f "$values")
[ "$seed" = true ] && flags+=(--set novu.workflowsJob.enabled=true)
helm upgrade "$release" "$archive" "${flags[@]}" --dry-run=server > /dev/null
helm upgrade "$release" "$archive" "${flags[@]}" --atomic --wait --timeout "${HELM_TIMEOUT:-30m}"

if [ "$seed" = true ]; then
  revision=$(helm list -n "$namespace" --filter "^$release\$" -o json | python3 -c 'import json,sys; print(json.load(sys.stdin)[0]["revision"])')
  job="$release-novu-workflows-$revision"
  if ! kubectl wait --for=condition=complete "job/$job" -n "$namespace" --timeout="${HELM_TIMEOUT:-30m}"; then
    # The job prints workflow names and the result of each call, never the API key.
    echo "$job did not finish; its log:"
    kubectl logs "job/$job" -n "$namespace" --all-containers --tail=50 || true
    exit 1
  fi
fi

commit=$(git -C "$root" rev-parse HEAD 2>/dev/null || echo unknown)
kubectl create configmap "$record" -n "$namespace" --from-literal=delivered="$wanted" \
  --from-literal=commit="$commit" --dry-run=client -o yaml | kubectl apply -f -
echo "delivered $release $chart-$version to $label ($commit)"
