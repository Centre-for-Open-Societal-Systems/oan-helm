#!/bin/sh
# Install or upgrade A2C on oan-cluster with plain Helm, from this repository's pins. Three releases in namespace a2c
# (A2C.md):
#   a2c          chart oan-a2c-service  (Frappe)
#   a2c-gateway  chart oan-a2c-gateway  (APISIX routes)
#   a2c-ui       chart oan-a2c-ui       (UI, with its APISIX route)
# Each chart is pinned in environments/ati/<chart>.chart ("<version> <sha256>"): a release candidate N.N.N-rc.N, built
# from the application's main branch, downloaded from repository/main/ or, when it is not there, repository/staging/, and
# checked against that sha256.
# Values: helm/environments/uat/<chart>.yaml of the application repository at the commit the chart was built from. Before
# Helm changes anything, install/hosts-check.sh checks every render: web addresses <name>-oan.<domain> (HOSTS.md).
#
# Release a2c also still installs an older -staging.N pin, with values/domain.yaml + values/oan-a2c-service.yaml and
# A2C_STORAGE_CLASS=<ReadWriteMany class>. The two other releases need a release candidate.
#
# Usage (from the repository root):
#   environments/ati/install/a2c.sh                            # local helm, KUBECONFIG -> oan-cluster
# Helm on a control-plane node: REMOTE runs a command there (the chart archives are copied with it), HELM is helm there,
# KUBECTL is kubectl there (for the checks before the install).
#   REMOTE="ssh <cp-node>" HELM="ssh <cp-node> sudo helm --kubeconfig /etc/rancher/rke2/rke2.yaml" \
#   KUBECTL="ssh <cp-node> sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml" \
#     environments/ati/install/a2c.sh
# ONLY="<release> ..." installs just those, e.g. ONLY="a2c a2c-gateway" or ONLY=a2c-ui.
# DRY=1: server-side dry run only (Secret contents hidden); lists what would be created. Nothing is applied.
#
# No --atomic: a failed FIRST install keeps what it created (the site database, generated Secrets), so it can be
# inspected and the same command re-run. HELM_TIMEOUT defaults to 30m.
set -eu
cd "$(dirname "$0")/.."                       # environments/ati
HELM=${HELM:-helm}
KUBECTL=${KUBECTL:-kubectl}
ns=a2c
repository=https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/main/repository
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
sha256() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi | cut -d' ' -f1; }
die() { echo "$*" >&2; exit 1; }

# download <archive> <target>: OAN_HELM_CHANNEL, when set, is the one place to download from.
download() {
  if [ -n "${OAN_HELM_CHANNEL:-}" ]; then curl -fsSL --retry 3 -o "$2" "$OAN_HELM_CHANNEL/$1"; return; fi
  case $1 in *-rc.*) if curl -fsSL --retry 3 -o "$2" "$repository/main/$1" 2>/dev/null; then return; fi ;; esac
  curl -fsSL --retry 3 -o "$2" "$repository/staging/$1"
}

# In install order: the gateway's routes and the UI name the service's Services.
all="a2c a2c-gateway a2c-ui"
for o in ${ONLY:-}; do case " $all " in *" $o "*) ;; *) die "ONLY: no release $o (one or more of: $all)" ;; esac; done
releases=""
for r in $all; do case " ${ONLY:-$all} " in *" $r "*) releases="$releases $r" ;; esac; done
chart_of() { case $1 in a2c) echo oan-a2c-service ;; *) echo "oan-$1" ;; esac; }
selected() { case "$releases " in *" $1 "*) ;; *) return 1 ;; esac; }

# Every chart and values file first, so that a missing or wrong one stops the script before anything is installed.
storage=harvester-rwx old_pin="" set_storage=""
for release in $releases; do
  chart=$(chart_of "$release")
  [ -f "$chart.chart" ] || die "$chart.chart is missing: no version released to UAT yet (ONLY=<release> installs the others)"
  read -r version want < "$chart.chart" || true
  [ -n "${version:-}" ] && [ -n "${want:-}" ] || die "$chart.chart must be '<version> <sha256>'"
  case $release:$version in
    *-rc.*) ;;
    a2c:*-staging.*)
      old_pin=1 storage=${A2C_STORAGE_CLASS:-}
      [ -n "$storage" ] || die "$chart $version is not a release candidate: set A2C_STORAGE_CLASS to a ReadWriteMany StorageClass (values/oan-a2c-service.yaml)"
      set_storage="--set frappe.persistence.worker.storageClass=$storage" ;;
    *) die "$chart.chart: $version is not a release candidate N.N.N-rc.N (ONLY=<release> installs the others)" ;;
  esac
  archive="$tmp/$release.tgz"
  download "$chart-$version.tgz" "$archive" || die "cannot download $chart-$version.tgz"
  [ "$(sha256 "$archive")" = "$want" ] || die "$chart-$version.tgz does not match its pinned sha256"
  echo "$version" > "$tmp/$release.version"
  if [ "$release" = a2c ] && [ -n "$old_pin" ]; then
    # One file for Helm's standard input; the two have no top-level key in common.
    { cat values/domain.yaml; echo; cat values/oan-a2c-service.yaml; } > "$tmp/$release.yaml"
    echo "== $release: $chart $version (sha256 ok), values values/oan-a2c-service.yaml, storage class $storage"
    continue
  fi
  # The chart names its repository and commit; its sha256 is checked, so they are the released ones.
  tar -xzOf - "$chart/Chart.yaml" < "$archive" > "$tmp/Chart.yaml"
  source=$(sed -n 's/^  oan\.org\/source-repository: *//p' "$tmp/Chart.yaml" | tr -d "\"'\r")
  commit=$(sed -n 's/^  oan\.org\/source-commit: *//p' "$tmp/Chart.yaml" | tr -d "\"'\r")
  [ -n "$source" ] && [ -n "$commit" ] || die "$chart $version does not name its source repository and commit"
  curl -fsSL --retry 3 -o "$tmp/$release.yaml" \
    "${OAN_APP_SOURCE:-https://raw.githubusercontent.com}/$source/$commit/helm/environments/uat/$chart.yaml" \
    || die "no helm/environments/uat/$chart.yaml in $source at $commit"
  echo "== $release: $chart $version (sha256 ok), values helm/environments/uat/$chart.yaml of $source at $commit"
done
if selected a2c && selected a2c-gateway; then
  cmp -s "$tmp/a2c.version" "$tmp/a2c-gateway.version" || die "the service and the gateway are pinned to different versions"
fi

# Before Helm: everything the releases need but do not create must already be there (A2C.md).
echo "== checks"
$KUBECTL get namespace $ns >/dev/null 2>&1 || die "namespace $ns is missing (created in Rancher)"
$KUBECTL -n $ns get secret ecr-creds >/dev/null 2>&1 \
  || die "Secret ecr-creds is missing in $ns (upgrade ati-platform: $ns is in its ecr.namespaces)"
if selected a2c; then
  $KUBECTL -n $ns get secret oan-frappe-common-db >/dev/null 2>&1 \
    || die "Secret oan-frappe-common-db is missing in $ns (install/frappe-db-secret.sh)"
  $KUBECTL -n db-proxy get service service-db >/dev/null 2>&1 || die "Service db-proxy/service-db is missing (DB-SETUP.md)"
  $KUBECTL get storageclass "$storage" >/dev/null 2>&1 || die "StorageClass $storage not found"
fi
if selected a2c-gateway; then
  $KUBECTL -n api6-gateway get service apisix-redis-master >/dev/null 2>&1 || die "Service api6-gateway/apisix-redis-master is missing"
  for s in a2c-bank-loan-status-webhook a2c-openg2p-consent-webhook; do
    $KUBECTL -n $ns get secret $s >/dev/null 2>&1 \
      || echo "   WARNING: Secret $s is missing in $ns: that partner webhook will refuse every call" >&2
  done
fi
if selected a2c-gateway || selected a2c-ui; then
  $KUBECTL -n api6-gateway get service apisix-gateway >/dev/null 2>&1 || die "APISIX (api6-gateway/apisix-gateway) is missing"
fi
echo "   done"

target_of() { if [ -n "${REMOTE:-}" ]; then echo "/tmp/ati-$1.tgz"; else echo "$tmp/$1.tgz"; fi; }
for release in $releases; do
  [ -z "${REMOTE:-}" ] || $REMOTE "cat > $(target_of "$release")" < "$tmp/$release.tgz"
  # An older pin was never checked: its chart has web addresses its values here do not rename.
  if [ "$release" = a2c ] && [ -n "$old_pin" ]; then continue; fi
  # a2c-service.oan is the Frappe site's name, not a web address (HOSTS.md).
  allowed=""; [ "$release" = a2c-ui ] || allowed=a2c-service.oan
  $HELM template "$release" "$(target_of "$release")" -n $ns -f - < "$tmp/$release.yaml" > "$tmp/$release.render"
  install/hosts-check.sh $allowed < "$tmp/$release.render"
done

for release in $releases; do
  target=$(target_of "$release") extra=""
  [ "$release" != a2c ] || extra=$set_storage
  echo "== $release"
  if [ "${DRY:-0}" = 1 ]; then
    # Only kinds and names are printed (and --hide-secret keeps Secret data out of the output in any case).
    $HELM upgrade --install "$release" "$target" -n $ns -f - $extra --dry-run=server --hide-secret < "$tmp/$release.yaml" > "$tmp/$release.dry"
    awk '/^kind: /{k=$2} /^  name: /{if(k){print k, $2; k=""}}' "$tmp/$release.dry" | sort | uniq -c | sort -k2
  else
    $HELM upgrade --install "$release" "$target" -n $ns -f - $extra --wait --wait-for-jobs --timeout "${HELM_TIMEOUT:-30m}" < "$tmp/$release.yaml"
    $HELM status "$release" -n $ns < /dev/null | head -6
  fi
  [ -z "${REMOTE:-}" ] || $REMOTE "rm -f $target" < /dev/null
done

# The partner routes send Frappe a credential the APISIX pods read at start from their own copy of a Secret the service
# chart generates. After the first install there is no copy yet, so this is checked last. Nothing is printed of it.
if selected a2c-gateway; then
  credential() { $KUBECTL -n "$1" get secret a2c-frappe-service-credential -o "jsonpath={.data.authorization}" 2>/dev/null || true; }
  value=$(credential $ns)
  if [ -z "$value" ]; then
    echo "WARNING: Secret a2c-frappe-service-credential is missing in $ns (the first install creates it): partner routes cannot reach Frappe" >&2
  elif [ "$value" != "$(credential api6-gateway)" ]; then
    echo "WARNING: Secret a2c-frappe-service-credential in api6-gateway is missing or differs from the one in $ns: partner calls will be refused." >&2
    echo "         Upgrade the APISIX release (it copies the Secret) or copy it, then restart the APISIX pods." >&2
  fi
  $KUBECTL -n api6-gateway get apisixconsumer oan-ivr-vendor >/dev/null 2>&1 \
    || echo "WARNING: ApisixConsumer oan-ivr-vendor is missing in api6-gateway: the IVR vendor's calls will be refused (the APISIX release creates it)" >&2
fi
