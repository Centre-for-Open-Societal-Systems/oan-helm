#!/usr/bin/env bash
# Deliver one application to UAT, ATI's oan-cluster, from this checkout. Run by ci/jenkins/uat-app.Jenkinsfile after a
# merge that moved a pin of that application (environments/ati/<chart>.chart), and by the main build of an application
# repository from the branch of its release pull request.
#
#   deliver_uat_app.sh farmer-app|da-app|identitygovernance [<release>...]          back up, install, verify
#   DRY=1 deliver_uat_app.sh farmer-app|da-app|identitygovernance [<release>...]    checks and server-side dry run only; nothing is written
#
# With releases named, the others are neither read nor checked nor installed. An application built from two repositories
# needs that: the release branch of one holds whatever pin main has for the other, which can be older than what UAT runs
# while the other's pull request is still open.
#
# 1. The cluster must be oan-cluster (UID of its kube-system namespace), whatever address the kubeconfig uses.
# 2. Only releases that do not run their pin yet are installed, each on its own (ONLY=<release> of the installer); when all
#    do, nothing is done. A pin to install must be a release candidate (N.N.N-rc.N) that is known to be no older than what
#    runs, since migrations do not run backwards (not_older below); when that cannot be told, a person installs it by
#    hand. A pending release (another install is running, or one was killed) is refused, and so is a failed one unless
#    RETRY_FAILED=1.
# 3. The application's installer in environments/ati/install/ with DRY=1.
# 4. Whenever the Frappe release is installed, its site database is backed up inside the cluster, to private/release-backups/ on the
#    `sites` volume, and tested with gzip -t. Not private/backups/: Frappe deletes its own backups there after about a
#    day. The dump and the site config hold credentials, so neither is copied to Jenkins. Nothing is installed when the
#    backup fails. Old ones are kept.
# 5. The installer for real, then: the releases deployed at their pins, every Deployment rolled out on the new image, and
#    the public addresses answer.
#
# It only upgrades: it never uninstalls a release or deletes a site, volume or Secret. There is no automatic rollback
# either: Helm cannot undo a Frappe migration, so a failure needs a person (environments/ati/<APP>.md).
# Needs KUBECONFIG, helm, kubectl, curl and python3. HELM_TIMEOUT defaults to 20m.
set -euo pipefail
die() { echo "STOP: $*" >&2; exit 1; }
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
value() { awk -v k="$1:" '$1 == k { gsub(/["\047]/, "", $2); print $2; exit }' "$root/environments/ati/values/domain.yaml"; }
domain="$(value hostSuffix).$(value baseDomain)"

# releases: "<release> <chart> <a line its dry run must list>", in install order. urls: "<release> <address that must answer>".
# frappe: the release whose site database is backed up first; empty for an application without one.
case ${1:-} in
  farmer-app)
    namespace=farmer-app frappe=farmer-app site=farmer-app-service
    releases=("farmer-app oan-farmer-app-service Deployment farmer-app-frappe-gunicorn"
              "farmer-app-gateway oan-farmer-app-gateway ApisixRoute service-v1")
    urls=("farmer-app https://farmer-app-service$domain/v1/auth/me"
          "farmer-app-gateway https://farmer-app-service$domain/v1/auth/me") ;;
  da-app)
    namespace=da-app frappe=da-services site="da-services$domain"
    releases=("da-services oan-da-services Deployment da-services-frappe-gunicorn"
              "da-services-gateway oan-da-services-gateway ApisixRoute service-v1"
              "da-app-ui oan-da-app-ui Deployment da-app-ui")
    urls=("da-services https://da-services$domain/v1/auth/me"
          "da-services-gateway https://da-services$domain/v1/auth/me"
          "da-app-ui https://da-app$domain/") ;;
  identitygovernance)
    # No Frappe and no database of its own (its users and roles are in Keycloak), so there is nothing to back up.
    namespace=identitygovernance frappe='' site=''
    releases=("identitygovernance oan-identitygovernance-service Deployment identitygovernance-oan-identitygovernance-service"
              "identitygovernance-gateway oan-identitygovernance-gateway ApisixRoute rbac"
              "identitygovernance-ui oan-identitygovernance-ui Deployment identitygovernance-ui")
    urls=("identitygovernance https://identitygovernance-service$domain/ping"
          "identitygovernance-gateway https://identitygovernance-service$domain/ping"
          "identitygovernance-ui https://identitygovernance$domain/") ;;
  *) die "usage: deliver_uat_app.sh farmer-app|da-app|identitygovernance [<release>...]" ;;
esac
app=$1
shift
named=$#
if [ "$named" -gt 0 ]; then
  for name in "$@"; do
    printf '%s\n' "${releases[@]}" | grep -q "^$name " || die "$app has no release $name"
  done
  chosen=()
  for entry in "${releases[@]}"; do
    for name in "$@"; do
      if [ "${entry%% *}" = "$name" ]; then chosen+=("$entry"); break; fi
    done
  done
  releases=("${chosen[@]}")
fi
installer="$root/environments/ati/install/$app.sh"
cluster_uid=${UAT_CLUSTER_UID:-e58de696-0005-4ed7-971b-82a2b88596d8}
export HELM_TIMEOUT=${HELM_TIMEOUT:-20m}
# The installer's defaults only: a stray HELM, KUBECTL or REMOTE must not send it to another cluster than the one checked.
unset HELM KUBECTL REMOTE ONLY OAN_HELM_BASE OAN_HELM_CHANNEL OAN_APP_SOURCE

uid=$(kubectl get namespace kube-system -o jsonpath='{.metadata.uid}') || die "cannot read the cluster; is the kubeconfig valid?"
[ "$uid" = "$cluster_uid" ] || die "this kubeconfig is not for oan-cluster (kube-system UID $uid)"

state() {  # one line per release of the namespace: <release> <status> <chart>-<version>
  helm list --deployed --failed --pending -n "$namespace" -o json \
    | python3 -c 'import json,sys; [print(r["name"], r["status"], r["chart"]) for r in json.load(sys.stdin)]'
}
not_older() {  # not_older <running version> <N.N.N-rc.N>: true only when the candidate is known to be the same or newer
  # N.N.N decides first. With the same N.N.N: a release N.N.N is newer than its candidates, and candidates go by number.
  # Builds of other kinds (-staging.N, -develop.N) number separately, so against the same N.N.N they cannot be ordered.
  local pattern='^([0-9]+)\.([0-9]+)\.([0-9]+)(-([a-z]+)\.([0-9]+))?$' i kind number
  local -a run
  [[ "$1" =~ $pattern ]] || return 1
  run=("${BASH_REMATCH[@]:1:3}") kind=${BASH_REMATCH[5]} number=${BASH_REMATCH[6]}
  [[ "$2" =~ $pattern ]] || return 1
  for i in 0 1 2; do
    if ((10#${BASH_REMATCH[i + 1]} != 10#${run[i]})); then
      ((10#${BASH_REMATCH[i + 1]} > 10#${run[i]}))
      return
    fi
  done
  [ "$kind" = rc ] && ((10#${BASH_REMATCH[6]} >= 10#$number))
}
before=$(state)
echo "UAT runs in $namespace:"; sed 's/^/  /' <<< "${before:-nothing}"

todo=()  # "<release> <chart> <pinned version>"
for entry in "${releases[@]}"; do
  read -r release chart _ <<< "$entry"
  version='' sha=''
  read -r version sha < "$root/environments/ati/$chart.chart" || true
  [[ -n "$version" && "$sha" =~ ^[0-9a-f]{64}$ ]] || die "environments/ati/$chart.chart must be '<version> <sha256>'"
  read -r _ status running <<< "$(grep "^$release " <<< "$before" || true)" || true
  [ -n "${status:-}" ] || die "release $release is not installed: the first install is by hand"
  case $status in
    pending-*) die "release $release is $status: another install is running, or one was killed. Look at it before installing again" ;;
    failed) [ "${RETRY_FAILED:-0}" = 1 ] || die "release $release is failed: fix the cause, then start the job by hand with DELIVER" ;;
  esac
  if [ "$status $running" = "deployed $chart-$version" ]; then
    echo "$release: already runs its pin $version"
    continue
  fi
  [[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+-rc\.[0-9]+$ ]] || die "$chart: UAT installs release candidates N.N.N-rc.N, the pin is $version"
  current=${running#"$chart-"}
  not_older "$current" "$version" \
    || die "$chart $version is older than $current on UAT, or cannot be compared with it: database migrations do not run backwards. If it is newer, install it by hand"
  echo "$release: $current -> $version"
  todo+=("$release $chart $version")
done

install() {  # install <entry>...: the installer once per release named first in an entry, never for another one
  local item
  for item in "$@"; do ONLY=${item%% *} sh "$installer" || return 1; done
}

if [ "${#todo[@]}" -eq 0 ] && [ "${DRY:-0}" != 1 ]; then
  echo "UAT already runs every pin of $app; nothing to deliver"
  exit 0
fi
echo "== dry run"
if [ "${#todo[@]}" -gt 0 ]; then planned=$(DRY=1 install "${todo[@]}")
elif [ "$named" -gt 0 ]; then planned=$(DRY=1 install "${releases[@]}")
else planned=$(DRY=1 sh "$installer"); fi || die "the dry run failed; nothing was installed"
echo "$planned"
# The installers pipe Helm's dry run into a listing, so a Helm error there does not reach their exit status.
for entry in "${releases[@]}"; do
  read -r release _ expected <<< "$entry"
  if [ "${#todo[@]}" -gt 0 ] && ! printf '%s\n' "${todo[@]}" | grep -q "^$release "; then continue; fi
  grep -qE "[0-9] $expected\$" <<< "$planned" || die "the dry run did not render $release ($expected); nothing was installed"
done
if [ "${DRY:-0}" = 1 ]; then
  echo "dry run only: nothing was changed"
  [ "${#todo[@]}" -eq 0 ] || echo "NOT ON UAT YET: $(printf '%s; ' "${todo[@]}")start the job by hand with DELIVER to install"
  exit 0
fi

backup=none
frappe_version=''
[ -z "$frappe" ] || frappe_version=$(printf '%s\n' "${todo[@]}" | sed -n "s/^$frappe [^ ]* //p")
if [ -n "$frappe_version" ]; then
  echo "== database backup"
  backup="private/release-backups/$(date -u +%Y%m%dT%H%M%SZ)-before-$frappe_version"
  kubectl exec -n "$namespace" "deploy/$frappe-frappe-gunicorn" -c gunicorn -- bash -c '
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
fi

echo "== install"
install "${todo[@]}" || die "the install failed. UAT may be partly updated and the database migrated; do not roll back blindly. Backup on the sites volume: $backup"

echo "== verify"
after=$(state)
sed 's/^/  /' <<< "$after"
for item in "${todo[@]}"; do
  read -r release chart version <<< "$item"
  grep -qxF "$release deployed $chart-$version" <<< "$after" || die "release $release does not run its pin $version after the install"
  # A gateway release has no Deployment.
  for deployment in $(kubectl get deployments -n "$namespace" -l "app.kubernetes.io/instance=$release" -o name); do
    kubectl rollout status -n "$namespace" "$deployment" --timeout=5m
    image=$(kubectl get -n "$namespace" "$deployment" -o jsonpath='{.spec.template.spec.containers[0].image}')
    tag=${image##*/}; tag=${tag#*:}; tag=${tag%%@*}
    [ "$tag" = "$version" ] || die "$deployment runs image tag $tag, not $version"
  done
done
# Without a token an API answers 401: APISIX routed the call to Frappe.
checked=' '
for entry in "${urls[@]}"; do
  read -r release url <<< "$entry"
  if ! printf '%s\n' "${releases[@]}" | grep -q "^$release "; then continue; fi
  case $checked in *" $url "*) continue ;; esac
  checked="$checked$url "
  answered=0
  for attempt in 1 2 3 4 5 6 7 8 9 10; do
    code=$(curl -s -o /dev/null -w '%{http_code}' -m 10 "$url" || true)
    echo "attempt $attempt: $url -> $code"
    case $code in 2??|3??|401|403) answered=1; break ;; esac
    sleep "${POLL_SECONDS:-6}"
  done
  [ "$answered" = 1 ] || die "installed, but $url does not answer"
done
echo "delivered to UAT: $(printf '%s; ' "${todo[@]}")backup: $backup"
