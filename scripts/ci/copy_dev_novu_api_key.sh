#!/usr/bin/env bash
# Copy the Novu API key to the New Dev registry namespaces. Run by ci/jenkins/dev-commons.Jenkinsfile after the Novu release
# (scripts/ci/deliver_dev_novu.sh).
#
# The registries read Secret commons-novu, key api-key, in their own namespace. The Novu release keeps the key in namespace
# commons only (its bootstrap Job, addons/novu-bootstrap, stores it there). So this script copies that one key to Secret
# commons-novu in each namespace listed in environments/dev/commons-novu-api-key.namespaces.
# Nothing else of the Secret is copied (not the admin password or the signing keys).
#
# The key moves from one kubectl to the next through a pipe and is never printed, put in a variable, a file or an
# argument. There is no xtrace and no output of the data: kubectl apply is silenced and the checks print only yes or no.
# The copy is applied every run, so it follows the source; the registry pods read it when they start.
#
# Needs KUBECONFIG, kubectl and python3. The deployer needs the Roles of environments/dev/rbac/commons-novu-api-key-rbac.yaml.
# NOVU_KEY_TIMEOUT (seconds, default 600) is how long to wait for the bootstrap Job to write the key.
set -euo pipefail
set +x
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
source_namespace=commons secret=commons-novu key=api-key

has_key() {  # has_key <namespace>: yes when the Secret holds a non-empty key; never prints the data
  kubectl get secret "$secret" -n "$1" -o go-template='{{if index .data "'"$key"'"}}yes{{end}}' 2>/dev/null
}

waited=0
until [ "$(has_key "$source_namespace")" = yes ]; do
  if [ "$waited" -ge "${NOVU_KEY_TIMEOUT:-600}" ]; then
    echo "$secret in $source_namespace has no $key yet: the novu-bootstrap api-key Job has not stored it" >&2
    exit 1
  fi
  sleep 10
  waited=$((waited + 10))
done

while read -r namespace; do
  case "$namespace" in ''|'#'*) continue ;; esac
  # Only the key and its value are carried over; metadata is written fresh, so no source labels or owners follow.
  kubectl get secret "$secret" -n "$source_namespace" -o json \
    | python3 -c '
import json, sys
src = json.load(sys.stdin)
key, namespace = sys.argv[1], sys.argv[2]
print(json.dumps({"apiVersion": "v1", "kind": "Secret", "type": "Opaque",
                  "metadata": {"name": src["metadata"]["name"], "namespace": namespace,
                               "annotations": {"oan.helm/copied-from": src["metadata"]["namespace"] + "/" + src["metadata"]["name"]}},
                  "data": {key: src["data"][key]}}))' "$key" "$namespace" \
    | kubectl apply --server-side --force-conflicts --field-manager=dev-novu-api-key -f - > /dev/null
  [ "$(has_key "$namespace")" = yes ] || { echo "$secret in $namespace has no $key after the copy" >&2; exit 1; }
  echo "$secret $key copied to namespace $namespace"
done < "$root/environments/dev/commons-novu-api-key.namespaces"
