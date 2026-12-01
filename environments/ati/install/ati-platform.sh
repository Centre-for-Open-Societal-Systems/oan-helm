#!/bin/sh
# Install or upgrade the ati-platform chart (environments/ati/charts/ati-platform) as release `ati-platform` in
# namespace infra, with environments/ati/values/domain.yaml + values/ati-platform.yaml. Plain Helm, pinned (the chart
# is in this repo).
#
#   environments/ati/install/ati-platform.sh                 # local helm, KUBECONFIG -> oan-cluster
# Helm on another machine (e.g. a control-plane node): REMOTE runs a command there (the packaged chart is copied with
# it), HELM is the helm command there. Values are passed on stdin.
#   REMOTE="ssh <cp-node>" HELM="ssh <cp-node> sudo helm --kubeconfig /etc/rancher/rke2/rke2.yaml" environments/ati/install/ati-platform.sh
# DIFF=1 only shows what would change (helm template | kubectl diff), nothing is applied; set KUBECTL like HELM.
#
# --take-ownership adopts objects first created with kubectl (manifests/*.yaml, 2026-11-30); harmless afterwards.
set -eu
cd "$(dirname "$0")/.."
HELM=${HELM:-helm}
KUBECTL=${KUBECTL:-kubectl}
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
COPYFILE_DISABLE=1 helm package charts/ati-platform -d "$tmp" >/dev/null
pkg=$(ls "$tmp"/ati-platform-*.tgz)
# values/domain.yaml (the environment's one domain setting) goes first, then this release's values (on stdin).
if [ -n "${REMOTE:-}" ]; then
  $REMOTE "cat > /tmp/ati-platform.tgz" < "$pkg"; chart=/tmp/ati-platform.tgz
  $REMOTE "cat > /tmp/ati-domain.yaml" < values/domain.yaml; domain=/tmp/ati-domain.yaml
else
  chart=$pkg; domain=values/domain.yaml
fi
if [ "${DIFF:-0}" = 1 ]; then
  helm template ati-platform "$pkg" -n infra -f values/domain.yaml -f values/ati-platform.yaml \
    | $KUBECTL diff --server-side --force-conflicts -f - || true
  exit 0
fi
$HELM upgrade --install ati-platform "$chart" -n infra -f "$domain" -f - --take-ownership --wait --timeout 10m < values/ati-platform.yaml
$HELM status ati-platform -n infra | head -6
