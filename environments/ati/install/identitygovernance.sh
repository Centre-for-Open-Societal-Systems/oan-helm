#!/bin/sh
# Install or upgrade identity governance (central RBAC) on oan-cluster with plain Helm, from this repository's pins. Three
# releases in namespace identitygovernance (IDENTITYGOVERNANCE.md):
#   identitygovernance          chart oan-identitygovernance-service
#   identitygovernance-gateway  chart oan-identitygovernance-gateway  (APISIX route)
#   identitygovernance-ui       chart oan-identitygovernance-ui       (UI, with its APISIX route)
# Each chart is pinned in environments/ati/<chart>.chart ("<version> <sha256>"): a release candidate N.N.N-rc.N, built
# from the application's main branch, downloaded from repository/main/ (the first ones: repository/staging/) and checked against that sha256.
# Values: helm/environments/uat/<chart>.yaml of the application repository at the commit the chart was built from. Before
# Helm changes anything, install/hosts-check.sh checks every render: web addresses <name>-oan.<domain> (HOSTS.md).
#
# Usage (from the repository root):
#   environments/ati/install/identitygovernance.sh                      # local helm, KUBECONFIG -> oan-cluster
# Helm on a control-plane node: REMOTE runs a command there (the chart archives are copied with it), HELM is helm there,
# KUBECTL is kubectl there (for the checks before the install).
#   REMOTE="ssh <cp-node>" HELM="ssh <cp-node> sudo helm --kubeconfig /etc/rancher/rke2/rke2.yaml" \
#   KUBECTL="ssh <cp-node> sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml" \
#     environments/ati/install/identitygovernance.sh
# ONLY="<release> ..." installs just those, e.g.
# ONLY="identitygovernance identitygovernance-gateway" or ONLY=identitygovernance-ui.
# DRY=1: server-side dry run only (Secret contents hidden); lists what would be created. Nothing is applied.
#
# No --atomic: a failed FIRST install keeps what it created, so it can be inspected and the same command re-run.
# HELM_TIMEOUT defaults to 10m.
set -eu
cd "$(dirname "$0")/.."                       # environments/ati
HELM=${HELM:-helm}
KUBECTL=${KUBECTL:-kubectl}
ns=identitygovernance
repository=https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
sha256() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi | cut -d' ' -f1; }
die() { echo "$*" >&2; exit 1; }

# In install order: the gateway's route and the UI name the service's Service.
all="identitygovernance identitygovernance-gateway identitygovernance-ui"
for o in ${ONLY:-}; do case " $all " in *" $o "*) ;; *) die "ONLY: no release $o (one or more of: $all)" ;; esac; done
releases=""
for r in $all; do case " ${ONLY:-$all} " in *" $r "*) releases="$releases $r" ;; esac; done
chart_of() { case $1 in identitygovernance) echo oan-identitygovernance-service ;; *) echo "oan-$1" ;; esac; }
selected() { case "$releases " in *" $1 "*) ;; *) return 1 ;; esac; }

# Every chart and values file first, so that a missing or wrong one stops the script before anything is installed.
for release in $releases; do
  chart=$(chart_of "$release")
  [ -f "$chart.chart" ] || die "$chart.chart is missing: no version released to UAT yet (ONLY=<release> installs the others)"
  read -r version want < "$chart.chart" || true
  [ -n "${version:-}" ] && [ -n "${want:-}" ] || die "$chart.chart must be '<version> <sha256>'"
  case $version in *-rc.*) ;; *) die "$chart.chart: $version is not a release candidate N.N.N-rc.N" ;; esac
  archive="$tmp/$release.tgz"
  curl -fsSL --retry 3 -o "$archive" "${OAN_HELM_CHANNEL:-$repository/main}/$chart-$version.tgz" 2>/dev/null \
    || curl -fsSL --retry 3 -o "$archive" "${OAN_HELM_CHANNEL:-$repository/staging}/$chart-$version.tgz" \
    || die "cannot download $chart-$version.tgz"
  [ "$(sha256 "$archive")" = "$want" ] || die "$chart-$version.tgz does not match its pinned sha256"
  # The chart names its repository and commit; its sha256 is checked, so they are the released ones.
  tar -xzOf - "$chart/Chart.yaml" < "$archive" > "$tmp/Chart.yaml"
  source=$(sed -n 's/^  oan\.org\/source-repository: *//p' "$tmp/Chart.yaml" | tr -d "\"'\r")
  commit=$(sed -n 's/^  oan\.org\/source-commit: *//p' "$tmp/Chart.yaml" | tr -d "\"'\r")
  [ -n "$source" ] && [ -n "$commit" ] || die "$chart $version does not name its source repository and commit"
  curl -fsSL --retry 3 -o "$tmp/$release.yaml" \
    "${OAN_APP_SOURCE:-https://raw.githubusercontent.com}/$source/$commit/helm/environments/uat/$chart.yaml" \
    || die "no helm/environments/uat/$chart.yaml in $source at $commit"
  echo "$version" > "$tmp/$release.version"
  echo "== $release: $chart $version (sha256 ok), values helm/environments/uat/$chart.yaml of $source at $commit"
done
if selected identitygovernance && selected identitygovernance-gateway; then
  cmp -s "$tmp/identitygovernance.version" "$tmp/identitygovernance-gateway.version" \
    || die "the service and the gateway are pinned to different versions"
fi

# Before Helm: everything the releases need but do not create must already be there (IDENTITYGOVERNANCE.md).
echo "== checks"
$KUBECTL get namespace $ns >/dev/null 2>&1 || die "namespace $ns is missing (created in Rancher)"
$KUBECTL -n $ns get secret ecr-creds >/dev/null 2>&1 \
  || die "Secret ecr-creds is missing in $ns (upgrade ati-platform: $ns is in its ecr.namespaces)"
$KUBECTL -n api6-gateway get service apisix-gateway >/dev/null 2>&1 || die "APISIX (api6-gateway/apisix-gateway) is missing"
if selected identitygovernance; then
  $KUBECTL -n $ns get secret central-rbac-keycloak-client >/dev/null 2>&1 \
    || die "Secret central-rbac-keycloak-client is missing in $ns (key client_secret, IDENTITYGOVERNANCE.md)"
fi
if selected identitygovernance-ui && ! selected identitygovernance; then
  # The UI starts without its backend but cannot sign anyone in.
  $KUBECTL -n $ns get service identitygovernance-oan-identitygovernance-service >/dev/null 2>&1 \
    || echo "   WARNING: the identitygovernance Service is missing in $ns: install release identitygovernance first" >&2
fi
echo "   done"

target_of() { if [ -n "${REMOTE:-}" ]; then echo "/tmp/ati-$1.tgz"; else echo "$tmp/$1.tgz"; fi; }
for release in $releases; do
  [ -z "${REMOTE:-}" ] || $REMOTE "cat > $(target_of "$release")" < "$tmp/$release.tgz"
  $HELM template "$release" "$(target_of "$release")" -n $ns -f - < "$tmp/$release.yaml" | install/hosts-check.sh
done

for release in $releases; do
  target=$(target_of "$release")
  echo "== $release"
  if [ "${DRY:-0}" = 1 ]; then
    # Only kinds and names are printed (and --hide-secret keeps Secret data out of the output in any case).
    $HELM upgrade --install "$release" "$target" -n $ns -f - --dry-run=server --hide-secret < "$tmp/$release.yaml" \
      | awk '/^kind: /{k=$2} /^  name: /{if(k){print k, $2; k=""}}' | sort | uniq -c | sort -k2
  else
    $HELM upgrade --install "$release" "$target" -n $ns -f - --wait --wait-for-jobs --timeout "${HELM_TIMEOUT:-10m}" < "$tmp/$release.yaml"
    $HELM status "$release" -n $ns < /dev/null | head -6
  fi
  [ -z "${REMOTE:-}" ] || $REMOTE "rm -f $target" < /dev/null
done
