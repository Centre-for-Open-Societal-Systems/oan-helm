#!/bin/sh
# Install or upgrade the dashboards on oan-cluster with plain Helm (DASHBOARDS.md). Four releases, in this order:
#   farmer-registry-dashboard     ns farmer   chart repository/farmer-registry-dashboard-0.1.2.tgz     values/farmer-dashboard.yaml
#   cropsown-registry-dashboard   ns crop     chart repository/cropsown-registry-dashboard-0.1.2.tgz   values/cropsown-dashboard.yaml
#   livestock-registry-dashboard  ns live     chart repository/livestock-registry-dashboard-0.1.2.tgz  values/livestock-dashboard.yaml
#   oan-dashboards                ns commons  chart addons/oan-dashboards (this checkout)               values/oan-dashboards.yaml
# The same charts and images staging runs (scripts/ci/deliver_staging_dashboards.sh); the values differ only in the
# addresses (<name>-oan.<domain>, HOSTS.md), the Gateway istio-system/oan and the pull secret ecr-creds.
#
# Each dashboard UI reads its registry's dashboard API (<registry>-dashboard-api in the same namespace), which the
# registry chart runs (dashboardApi in values/farmer.yaml, crop.yaml, livestock.yaml): upgrade farmer first
# (install/farmer.sh) so farmer-registry-dashboard-api exists. The script checks each one and stops before Helm if not.
#
# Usage (from the repository root):
#   environments/ati/install/dashboards.sh                   # local helm, KUBECONFIG -> oan-cluster
#   REMOTE="ssh <cp-node>" HELM="ssh <cp-node> sudo helm --kubeconfig /etc/rancher/rke2/rke2.yaml" \
#   KUBECTL="ssh <cp-node> sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml" \
#     environments/ati/install/dashboards.sh
# ONLY=<release> installs just that one. DRY=1: server-side dry run only (Secret contents hidden); lists what would be
# created. Nothing is applied. HELM_TIMEOUT defaults to 15m.
#
# No --atomic: a failed first install keeps what it created (the Keycloak client and its generated secret), so it can
# be inspected and the same command re-run.
set -eu
cd "$(dirname "$0")/.."                       # environments/ati
HELM=${HELM:-helm}
KUBECTL=${KUBECTL:-kubectl}
root=../..
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
die() { echo "$*" >&2; exit 1; }

if [ -n "${REMOTE:-}" ]; then
  domain=/tmp/ati-domain.yaml
  $REMOTE "cat > $domain" < values/domain.yaml
else
  domain=values/domain.yaml
fi

# release namespace chart values dashboard-api-service (- for none)
for r in "farmer-registry-dashboard farmer $root/repository/farmer-registry-dashboard-0.1.2.tgz values/farmer-dashboard.yaml farmer-registry-dashboard-api" \
         "cropsown-registry-dashboard crop $root/repository/cropsown-registry-dashboard-0.1.2.tgz values/cropsown-dashboard.yaml cropsown-registry-dashboard-api" \
         "livestock-registry-dashboard live $root/repository/livestock-registry-dashboard-0.1.2.tgz values/livestock-dashboard.yaml livestock-registry-dashboard-api" \
         "oan-dashboards commons $root/addons/oan-dashboards values/oan-dashboards.yaml -"; do
  set -- $r; release=$1 ns=$2 chart=$3 values=$4 api=$5
  [ -z "${ONLY:-}" ] || [ "$ONLY" = "$release" ] || continue
  echo "== $release (ns $ns): $chart, values $values"

  # Before Helm: what the release needs but does not create.
  $KUBECTL get namespace "$ns" >/dev/null 2>&1 || die "namespace $ns is missing"
  $KUBECTL -n "$ns" get secret ecr-creds >/dev/null 2>&1 \
    || die "Secret $ns/ecr-creds is missing (ati-platform ecr.namespaces, ECR-PULL.md)"
  if [ "$api" != - ]; then
    $KUBECTL -n "$ns" get secret commons-keycloak >/dev/null 2>&1 \
      || die "Secret $ns/commons-keycloak is missing (the IAM setup Job reads the Keycloak admin password from it)"
    $KUBECTL -n "$ns" get service "$api" >/dev/null 2>&1 \
      || die "Service $ns/$api is missing: enable dashboardApi in the registry's values and upgrade the registry first"
  fi

  # A chart directory goes to the remote node as an archive of itself (helm loads either).
  if [ -d "$chart" ]; then
    archive="$tmp/$release.tgz"
    tar -czf "$archive" -C "$(dirname "$chart")" "$(basename "$chart")"
  else
    archive=$chart
  fi
  if [ -n "${REMOTE:-}" ]; then
    target=/tmp/ati-$release.tgz
    $REMOTE "cat > $target" < "$archive"
  else
    target=$archive
  fi

  $HELM template "$release" "$target" -n "$ns" -f "$domain" -f - < "$values" | install/hosts-check.sh

  if [ "${DRY:-0}" = 1 ]; then
    $HELM upgrade --install "$release" "$target" -n "$ns" -f "$domain" -f - --dry-run=server --hide-secret < "$values" \
      | awk '/^kind: /{k=$2} /^  name: /{if(k){print k, $2; k=""}}' | sort | uniq -c | sort -k2
  else
    $HELM upgrade --install "$release" "$target" -n "$ns" -f "$domain" -f - --wait --timeout "${HELM_TIMEOUT:-15m}" < "$values"
    $HELM status "$release" -n "$ns" | head -6
  fi
  [ -z "${REMOTE:-}" ] || $REMOTE "rm -f $target" || true
done
[ -z "${REMOTE:-}" ] || $REMOTE "rm -f $domain" || true
