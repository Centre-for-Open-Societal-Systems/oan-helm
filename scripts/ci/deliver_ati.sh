#!/usr/bin/env bash
# Deliver ati-platform or Commons to ATI (oan-cluster) from this commit's exact pins, with a smoke check and rollback.
# Run by ci/jenkins/ati.Jenkinsfile (job oan-helm-ati); the delivery itself is the install script ATI is installed
# with by hand, so CI and the runbook (environments/ati/COMMONS.md) install the same thing:
#
#   scripts/ci/deliver_ati.sh <target> <action>
#     target   ati-platform      release ati-platform      in infra    environments/ati/install/ati-platform.sh
#                                (charts/ati-platform, published as environments/ati/repository/ati-platform-<v>.tgz;
#                                 the script checks the package matches the source)
#              commons-base      release commons           in commons  environments/ati/install/commons.sh base
#                                (environments/ati/commons-base.chart "<version> <sha256>")
#              commons-services  release commons-services  in commons  environments/ati/install/commons.sh services
#                                (environments/ati/commons-services.chart, repository/SHA256SUMS)
#     action   plan      the script's own dry run (DIFF=1 / DRY=1): pin and sha256 checks, hosts check, a server-side
#                        render; changes nothing
#              deploy    the install; then the smoke check. If either fails, helm rollback to the revision that ran
#                        before, then the smoke check again, and the job fails. Commons needs BACKUP_REF: the reference
#                        of the database backup taken for this deploy (Helm's rollback restores objects, not data).
#              rollback  helm rollback to ROLLBACK_REVISION (default: the revision before the current one), then smoke
#              smoke     the smoke check only
#
# Every action first checks KUBECONFIG points at ATI's API server (ATI_API_SERVER), and the release already exists and
# is deployed (the first install and a failed release are handled by hand: environments/ati/*.md).
# Smoke: the release is 'deployed'; every Deployment, StatefulSet and DaemonSet it renders finishes rolling out; every
# host of its VirtualServices and Gateways answers HTTPS without a server error (SMOKE_HTTP=0 skips that when the agent
# cannot reach ATI's addresses). Writes dist/ati-<target>.json: what ran, revisions before and after.
set -euo pipefail
target=${1:?usage: deliver_ati.sh ati-platform|commons-base|commons-services plan|deploy|rollback|smoke}
action=${2:?usage: deliver_ati.sh <target> plan|deploy|rollback|smoke}
cd "$(dirname "$0")/../.."
: "${KUBECONFIG:?bind the ATI kubeconfig (ci/jenkins/ati.Jenkinsfile)}"
ATI_API_SERVER=${ATI_API_SERVER:-https://rancher.ati.gov.et/k8s/clusters/c-m-jxz2kvq4}
install_dir=${ATI_INSTALL:-environments/ati/install}
HELM_TIMEOUT=${HELM_TIMEOUT:-30m}
stop() { echo "STOP: $*" >&2; exit 1; }

case "$target" in
  ati-platform)     release=ati-platform     ns=infra   install=("$install_dir/ati-platform.sh")    plan=DIFF ;;
  commons-base)     release=commons          ns=commons install=("$install_dir/commons.sh" base)     plan=DRY ;;
  commons-services) release=commons-services ns=commons install=("$install_dir/commons.sh" services) plan=DRY ;;
  *) stop "unknown target '$target'" ;;
esac
case "$action" in plan|deploy|rollback|smoke) ;; *) stop "unknown action '$action'" ;; esac

server=$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')
[ "$server" = "$ATI_API_SERVER" ] || stop "KUBECONFIG points at $server, not ATI ($ATI_API_SERVER)"

# "<revision> <status>" of the release, or nothing when it does not exist.
release_state() {
  helm history "$release" -n "$ns" --max 1 -o json 2>/dev/null \
    | python3 -c 'import json,sys; h=json.load(sys.stdin); print(h[-1]["revision"], h[-1]["status"]) if h else None' || true
}
read -r before status <<< "$(release_state)" || true
[ -n "${before:-}" ] || stop "release $release does not exist in $ns: the first install is by hand (environments/ati/*.md)"
if [ "$action" != rollback ] && [ "$status" != deployed ]; then
  stop "release $release is '$status' at revision $before, not 'deployed': settle it by hand (helm history $release -n $ns)"
fi
echo "== $target: release $release in $ns, revision $before ($status), oan-helm $(git rev-parse --short=12 HEAD)"

smoke() {
  echo "== smoke: $release"
  local now manifest kind wns name host code failed=0
  read -r now status <<< "$(release_state)"
  [ "$status" = deployed ] || { echo "   release is '$status' at revision $now" >&2; return 1; }
  manifest=$(helm get manifest "$release" -n "$ns")
  while read -r kind wns name; do
    [ -n "$kind" ] || continue
    kubectl -n "$wns" rollout status "$kind/$name" --timeout "${SMOKE_TIMEOUT:-10m}" > /dev/null \
      && echo "   rolled out: $kind $wns/$name" || { echo "   NOT rolled out: $kind $wns/$name" >&2; failed=1; }
  done < <(printf '%s\n' "$manifest" | python3 scripts/ci/ati_smoke.py workloads "$ns")
  if [ "${SMOKE_HTTP:-1}" = 1 ]; then
    for host in $(printf '%s\n' "$manifest" | python3 scripts/ci/ati_smoke.py hosts); do
      code=$(curl -sk -o /dev/null -w '%{http_code}' --max-time 20 "https://$host/" || true)
      case "$code" in
        000|5??) echo "   https://$host/ -> ${code} (no answer or server error)" >&2; failed=1 ;;
        *) echo "   https://$host/ -> $code" ;;
      esac
    done
  fi
  return $failed
}

record() {
  mkdir -p dist
  read -r after status <<< "$(release_state)"
  printf '{\n  "target": "%s",\n  "release": "%s",\n  "namespace": "%s",\n  "action": "%s",\n  "oanHelmCommit": "%s",\n  "revisionBefore": %s,\n  "revisionAfter": %s,\n  "status": "%s",\n  "result": "%s",\n  "backupRef": "%s"\n}\n' \
    "$target" "$release" "$ns" "$action" "$(git rev-parse HEAD)" "$before" "${after:-0}" "${status:-unknown}" "$1" \
    "${BACKUP_REF:-}" > "dist/ati-$target.json"
}

case "$action" in
  plan)
    env "$plan=1" "${install[@]}"
    ;;
  smoke)
    smoke || stop "smoke check of $release failed"
    ;;
  deploy)
    if [ "$target" != ati-platform ] && [ -z "${BACKUP_REF:-}" ]; then
      stop "set BACKUP_REF to the Commons database backup taken for this deploy (Helm's rollback cannot restore data)"
    fi
    if HELM_TIMEOUT=$HELM_TIMEOUT "${install[@]}" && smoke; then
      record delivered
      echo "PASS: $release delivered from oan-helm $(git rev-parse --short=12 HEAD) and smoke-checked"
    else
      echo "== rolling $release back to revision $before" >&2
      helm rollback "$release" "$before" -n "$ns" --wait --timeout "$HELM_TIMEOUT" || true
      smoke || echo "   the smoke check fails after the rollback too: see helm history $release -n $ns" >&2
      record rolled-back
      stop "deploy of $release failed; rolled back to revision $before"
    fi
    ;;
  rollback)
    to=${ROLLBACK_REVISION:-$((before - 1))}
    [[ $to =~ ^[1-9][0-9]*$ ]] && [ "$to" -lt "$before" ] || stop "ROLLBACK_REVISION must be an earlier revision than $before (got '$to')"
    helm rollback "$release" "$to" -n "$ns" --wait --timeout "$HELM_TIMEOUT"
    if smoke; then record rolled-back; echo "PASS: $release rolled back to revision $to and smoke-checked"
    else record rollback-unhealthy; stop "rolled back to revision $to, but the smoke check fails"; fi
    ;;
esac
