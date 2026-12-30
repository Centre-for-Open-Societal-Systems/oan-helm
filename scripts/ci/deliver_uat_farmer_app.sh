#!/usr/bin/env bash
# Deliver the farmer app (releases farmer-app and farmer-app-gateway, namespace farmer-app) to UAT, ATI's oan-cluster,
# from this checkout of main. Run by ci/jenkins/uat-farmer-app.Jenkinsfile after a merge that moved a farmer app pin.
#
#   deliver_uat_farmer_app.sh          back up, install, verify
#   DRY=1 deliver_uat_farmer_app.sh    checks and server-side dry run only; nothing is written
#
# 1. The cluster must be oan-cluster (UID of its kube-system namespace), whatever address the kubeconfig uses.
# 2. The pins environments/ati/oan-farmer-app-{service,gateway}.chart must be release candidates (N.N.N-rc.N). If both
#    releases already run them, nothing is done. An older candidate than the running one is refused: migrations do not run
#    backwards. A release that Helm left pending is refused: somebody else is installing, or an install was killed.
# 3. environments/ati/install/farmer-app.sh with DRY=1.
# 4. The site database is backed up inside the cluster, to private/release-backups/ on the `sites` volume, and tested with
#    gzip -t. Not private/backups/: Frappe deletes its own backups there after about a day. The dump and the site config
#    hold credentials, so neither is copied to Jenkins. Nothing is installed when the backup fails. Old ones are kept.
# 5. farmer-app.sh for real, then: both releases deployed at the pins, every Deployment rolled out on the new image, and
#    the public API answers.
#
# There is no automatic rollback: Helm cannot undo a Frappe migration. A failure needs a person (FARMER-APP.md).
# Needs KUBECONFIG, helm, kubectl, curl and python3. HELM_TIMEOUT defaults to 20m.
set -euo pipefail
namespace=farmer-app site=farmer-app-service
cluster_uid=${UAT_CLUSTER_UID:-e58de696-0005-4ed7-971b-82a2b88596d8}
export HELM_TIMEOUT=${HELM_TIMEOUT:-20m}
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
installer="$root/environments/ati/install/farmer-app.sh"
die() { echo "STOP: $*" >&2; exit 1; }

# The installer's defaults only: a stray HELM, KUBECTL or REMOTE must not send it to another cluster than the one checked.
unset HELM KUBECTL REMOTE OAN_HELM_BASE OAN_APP_SOURCE

uid=$(kubectl get namespace kube-system -o jsonpath='{.metadata.uid}') || die "cannot read the cluster; is the kubeconfig valid?"
[ "$uid" = "$cluster_uid" ] || die "this kubeconfig is not for oan-cluster (kube-system UID $uid)"

pin() {  # pin <chart>: the version in environments/ati/<chart>.chart
  local version sha
  read -r version sha < "$root/environments/ati/$1.chart" || true
  [[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+-rc\.[0-9]+$ && "$sha" =~ ^[0-9a-f]{64}$ ]] \
    || die "environments/ati/$1.chart must be '<N.N.N-rc.N> <sha256>'"
  echo "$version"
}
app_version=$(pin oan-farmer-app-service)
gateway_version=$(pin oan-farmer-app-gateway)

releases() {  # one line per release of the namespace: <release> <status> <chart>-<version>
  helm list --deployed --failed --pending -n "$namespace" -o json \
    | python3 -c 'import json,sys; [print(r["name"], r["status"], r["chart"]) for r in json.load(sys.stdin)]'
}
delivered() {  # delivered <releases output>: both releases run their pins
  grep -qxF "farmer-app deployed oan-farmer-app-service-$app_version" <<< "$1" \
    && grep -qxF "farmer-app-gateway deployed oan-farmer-app-gateway-$gateway_version" <<< "$1"
}
before=$(releases)
echo "UAT runs:"; sed 's/^/  /' <<< "${before:-nothing}"
echo "pins: oan-farmer-app-service $app_version, oan-farmer-app-gateway $gateway_version"
if grep -qE '^farmer-app(-gateway)? pending-' <<< "$before"; then
  die "a release is pending: another install is running, or one was killed. Look at it before installing again"
fi
grep -q '^farmer-app ' <<< "$before" || die "release farmer-app is not installed: the first install is by hand (FARMER-APP.md)"
if [ "${DRY:-0}" != 1 ] && delivered "$before"; then
  echo "UAT already runs both pins; nothing to deliver"
  exit 0
fi
not_older() {  # not_older <release> <chart> <pinned version>
  local running
  running=$(sed -n "s/^$1 [^ ]* $2-\([0-9.]*-rc\.[0-9]*\)\$/\1/p" <<< "$before")
  [ -z "$running" ] || [ "$(printf '%s\n%s\n' "$running" "$3" | sort -V | tail -n 1)" = "$3" ] \
    || die "$2 $3 is older than $running on UAT: database migrations do not run backwards"
}
not_older farmer-app oan-farmer-app-service "$app_version"
not_older farmer-app-gateway oan-farmer-app-gateway "$gateway_version"

echo "== dry run"
planned=$(DRY=1 sh "$installer")
echo "$planned"
# The installer pipes Helm's dry run into a listing, so a Helm error there does not reach its exit status.
grep -qE '[0-9] Deployment farmer-app-frappe-gunicorn$' <<< "$planned" && grep -qE '[0-9] ApisixRoute ' <<< "$planned" \
  || die "the dry run did not render both releases"
if [ "${DRY:-0}" = 1 ]; then
  echo "dry run only: nothing was changed"
  exit 0
fi

echo "== database backup"
backup="private/release-backups/$(date -u +%Y%m%dT%H%M%SZ)-before-$app_version"
kubectl exec -n "$namespace" deploy/farmer-app-frappe-gunicorn -c gunicorn -- bash -c '
  set -euo pipefail
  umask 077
  cd /home/frappe/frappe-bench
  target="$PWD/sites/$1/$2"
  mkdir -p "$target"
  bench --site "$1" backup --backup-path "$target" > /dev/null
  dump=$(ls "$target"/*database.sql.gz)
  gzip -t "$dump"
  [ "$(gzip -dc "$dump" | head -c 1000 | wc -c)" -eq 1000 ]
  echo "backup verified: $dump ($(stat -c %s "$dump") bytes)"
' backup "$site" "$backup" || die "the database backup failed; nothing was installed"

echo "== install"
sh "$installer" || die "the install failed. UAT may be partly updated and the database migrated; do not roll back blindly. Backup: $backup on the sites volume"

echo "== verify"
after=$(releases)
sed 's/^/  /' <<< "$after"
delivered "$after" || die "the releases do not run the pins after the install"
deployments=$(kubectl get deployments -n "$namespace" -l app.kubernetes.io/instance=farmer-app -o name)
[ -n "$deployments" ] || die "no Deployment of release farmer-app found"
for deployment in $deployments; do
  kubectl rollout status -n "$namespace" "$deployment" --timeout=5m
  image=$(kubectl get -n "$namespace" "$deployment" -o jsonpath='{.spec.template.spec.containers[0].image}')
  tag=${image##*/}; tag=${tag#*:}; tag=${tag%%@*}
  [ "$tag" = "$app_version" ] || die "$deployment runs image tag $tag, not $app_version"
done

value() { awk -v k="$1:" '$1 == k { gsub(/["\047]/, "", $2); print $2; exit }' "$root/environments/ati/values/domain.yaml"; }
url="https://farmer-app-service$(value hostSuffix).$(value baseDomain)/v1/auth/me"
# Without a token the API answers 401: APISIX routed the call to Frappe.
for attempt in 1 2 3 4 5 6 7 8 9 10; do
  code=$(curl -s -o /dev/null -w '%{http_code}' -m 10 "$url" || true)
  echo "attempt $attempt: $url -> $code"
  case $code in
    2??|401|403) echo "delivered farmer app $app_version, gateway $gateway_version to UAT. Backup: $backup"; exit 0 ;;
  esac
  sleep "${POLL_SECONDS:-6}"
done
die "installed, but the API does not answer at $url"
