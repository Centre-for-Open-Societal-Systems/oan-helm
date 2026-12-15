#!/usr/bin/env bash
# Deliver the standalone Novu release (release novu, namespace commons) and its bootstrap to New Dev from this checkout of main.
# Run by ci/jenkins/dev-commons.Jenkinsfile on every build of main, before the API key copy. It never touches the Commons base
# release (commons): Novu is a release of its own, from the OpenG2P chart novu.
#
# 1. The chart is the OpenG2P archive named by environments/dev/novu.chart ("<version> <sha256>"), downloaded from the OpenG2P Helm
#    repository and checked against that sha256. OpenG2P can republish a version, so the hash, not the version, decides what is
#    delivered. Values: environments/dev/values/novu.yaml, applied with --reset-values: everything is in git, and the passwords
#    are in Secrets that already exist in commons (commons-novu, commons-novu-mongodb, commons-novu-redis-password), which this
#    script only checks for by key name and never prints or changes.
# 2. The bootstrap is addons/novu-bootstrap with environments/dev/values/novu-bootstrap.yaml: a Job that stores the Development API
#    key in Secret commons-novu (nothing to do when it is there), and, only with SEED_NOVU_WORKFLOWS=true, a Job that loads the
#    Novu workflows. That Job replaces workflows of the same id, so it runs for that one delivery only: the next delivery renders
#    the bootstrap with --reset-values and the Job is gone. The record of a seeding run carries "novu-workflows=seed", so the same
#    request again finds nothing to do, and a normal run after it differs from the record and delivers again.
# 3. What New Dev runs is recorded in ConfigMap novu-delivery (pin, archive sha256, sha256 of both values files and of the bootstrap
#    chart, the seed marker, commit). If the cluster already runs exactly this, nothing is done; otherwise it is delivered, so a
#    failed or skipped delivery is caught up by the next build of main.
# 4. A server-side dry run, then helm upgrade --install --atomic --wait for each release: a failed upgrade is rolled back by Helm.
#    The record is written only after both succeeded.
#
# Needs KUBECONFIG, helm, kubectl, curl and python3. HELM_TIMEOUT defaults to 30m.
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
release=novu bootstrap=novu-bootstrap namespace=commons record=novu-delivery chart=novu
repository=${OPENG2P_HELM_REPOSITORY:-https://openg2p.github.io/openg2p-helm}
values="$root/environments/dev/values/novu.yaml"
bootstrap_chart="$root/addons/novu-bootstrap"
bootstrap_values="$root/environments/dev/values/novu-bootstrap.yaml"
read -r version sha < "$root/environments/dev/novu.chart" || true  # a missing final newline must not stop the script; the check below decides
[[ "$version" && "$sha" =~ ^[0-9a-f]{64}$ ]] || { echo "environments/dev/novu.chart must be '<version> <sha256>'" >&2; exit 1; }

seed=${SEED_NOVU_WORKFLOWS:-false}
case "$seed" in true|false) ;; *) echo "SEED_NOVU_WORKFLOWS must be true or false" >&2; exit 1 ;; esac

bootstrap_sha=$(cd "$bootstrap_chart" && find . -type f | LC_ALL=C sort | xargs sha256sum | sha256sum | cut -d' ' -f1)
wanted="chart=$version archive=$sha values=$(sha256sum "$values" | cut -d' ' -f1) bootstrap=$bootstrap_sha bootstrap-values=$(sha256sum "$bootstrap_values" | cut -d' ' -f1)"
[ "$seed" = true ] && wanted="$wanted novu-workflows=seed"
running=$(kubectl get configmap "$record" -n "$namespace" -o jsonpath='{.data.delivered}' 2>/dev/null || true)
if [ "$running" = "$wanted" ]; then
  echo "New Dev already runs $release $chart-$version with these values; nothing to deliver"
  exit 0
fi

# The release reads these Secrets and does not make them. Only the key names are looked at, never a value.
secret_keys() {  # secret_keys <name>: the key names of the Secret, one per line
  kubectl get secret "$1" -n "$namespace" -o go-template='{{range $key, $value := .data}}{{$key}}{{"\n"}}{{end}}'
}
require_keys() {  # require_keys <secret> <key>...
  local name=$1 have missing=() key; shift
  have=$(secret_keys "$name") || { echo "Secret $name is not in $namespace" >&2; exit 1; }
  for key in "$@"; do grep -qxF "$key" <<< "$have" || missing+=("$key"); done
  [ ${#missing[@]} -eq 0 ] || { echo "Secret $name has no key: ${missing[*]}" >&2; exit 1; }
}
require_keys commons-novu jwt-secret store-encryption-key novu-secret-key admin-email admin-password
require_keys commons-novu-mongodb mongodb-root-password mongodb-passwords mongoUrl
require_keys commons-novu-redis-password redis-password
echo "delivering $release $chart-$version ($bootstrap) to New Dev (it runs: ${running:-no record})"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
archive="$work/$chart-$version.tgz"
curl -fsSL --retry 3 -o "$archive" "$repository/$chart-$version.tgz"
echo "$sha  $archive" | sha256sum -c --quiet - \
  || { echo "$chart-$version.tgz from $repository does not match the pinned sha256" >&2; exit 1; }

timeout=${HELM_TIMEOUT:-30m}
novu_flags=(-n "$namespace" --reset-values -f "$values")
helm upgrade --install "$release" "$archive" "${novu_flags[@]}" --dry-run=server > /dev/null
helm upgrade --install "$release" "$archive" "${novu_flags[@]}" --atomic --wait --timeout "$timeout"

bootstrap_flags=(-n "$namespace" --reset-values -f "$bootstrap_values")
[ "$seed" = true ] && bootstrap_flags+=(--set workflows.enabled=true)
helm upgrade --install "$bootstrap" "$bootstrap_chart" "${bootstrap_flags[@]}" --dry-run=server > /dev/null
if ! helm upgrade --install "$bootstrap" "$bootstrap_chart" "${bootstrap_flags[@]}" --atomic --wait --timeout "$timeout"; then
  # The Jobs print workflow names and the result of each call, never the API key; they are kept until the next delivery.
  for job in "$bootstrap-api-key" "$bootstrap-workflows"; do
    kubectl get "job/$job" -n "$namespace" > /dev/null 2>&1 || continue
    echo "log of job/$job:"
    kubectl logs "job/$job" -n "$namespace" --all-containers --tail=50 || true
  done
  exit 1
fi

commit=$(git -C "$root" rev-parse HEAD 2>/dev/null || echo unknown)
kubectl create configmap "$record" -n "$namespace" --from-literal=delivered="$wanted" \
  --from-literal=commit="$commit" --dry-run=client -o yaml | kubectl apply -f -
echo "delivered $release $chart-$version and $bootstrap to New Dev ($commit)"
