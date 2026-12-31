#!/bin/sh
# Install or upgrade the Farmer connector on oan-cluster with plain Helm, from this repository (FARMER.md, "Connector"):
#   release farmer-connector-credentials (addons/farmer-connector-credentials, values/farmer-connector-credentials.yaml)
#   release farmer-registry-connector    (addons/farmer-connector, values/farmer-connector.yaml), namespace farmer.
# Credentials go first because the database setup job and the workloads read their Secrets. The connector definitions
# (which ODK server and form) are applied afterwards by the Farmer pipeline (farmer-registry ci/deploy/connector-definitions.sh).
# Run by the Farmer main pipeline (farmer-registry ci/deploy/connector-prod.sh) after every registry deploy, or by hand.
#
# Usage (from the repository root):
#   environments/ati/install/farmer-connector.sh          # local helm, KUBECONFIG -> oan-cluster
# HELM and KUBECTL are the helm and kubectl commands (as in install/farmer.sh). DRY=1: server-side dry run only.
#
# A first install runs without --atomic, so a failure keeps what it created (database, generated Secrets) for inspection;
# an upgrade of an existing release is --atomic. Rollback: helm rollback farmer-registry-connector -n farmer.
set -eu
cd "$(dirname "$0")/.."                       # environments/ati
HELM=${HELM:-helm}
KUBECTL=${KUBECTL:-kubectl}
ns=farmer addons=../../addons
die() { echo "$*" >&2; exit 1; }

echo "== checks"
missing=""
for s in registry-db-admin commons-services-staff-portal ecr-creds farmer-odk-central-credentials; do
  $KUBECTL -n $ns get secret "$s" >/dev/null 2>&1 || missing="$missing $s"
done
[ -z "$missing" ] || die "missing Secrets in $ns:$missing (FARMER.md, \"Connector\")"
$KUBECTL -n $ns get deploy farmer-registry-partner-api >/dev/null 2>&1 \
  || die "the farmer registry (farmer-registry-partner-api) must be installed first (install/farmer.sh)"
echo "   Secrets present; farmer partner API installed"

$HELM template farmer-registry-connector $addons/farmer-connector -n $ns -f values/farmer-connector.yaml | install/hosts-check.sh

if [ "${DRY:-0}" = 1 ]; then
  for r in "farmer-connector-credentials farmer-connector-credentials" "farmer-registry-connector farmer-connector"; do
    set -- $r
    $HELM upgrade --install "$1" "$addons/$2" -n $ns -f "values/$2.yaml" --dry-run=server --hide-secret \
      | awk '/^kind: /{k=$2} /^  name: /{if(k){print k, $2; k=""}}' | sort | uniq -c | sort -k2
  done
  exit 0
fi

atomic=""
$HELM status farmer-registry-connector -n $ns >/dev/null 2>&1 && atomic=--atomic
$HELM upgrade --install farmer-connector-credentials $addons/farmer-connector-credentials -n $ns \
  -f values/farmer-connector-credentials.yaml --reset-values --wait --timeout 3m
$HELM upgrade --install farmer-registry-connector $addons/farmer-connector -n $ns \
  -f values/farmer-connector.yaml --reset-values $atomic --wait --timeout "${HELM_TIMEOUT:-15m}"
$HELM history farmer-registry-connector -n $ns --max 2
