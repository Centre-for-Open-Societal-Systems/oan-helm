#!/bin/sh
# Check the database router (ati-platform db-router) end to end, read-only: a one-off pod in namespace commons signs in
# through db-router.db-proxy with Commons' own database users (passwords from their Secrets, as environment variables
# of the pod only) and prints who it is, on which database and server. Then the pod is deleted.
#
#   CP="ssh <control-plane node>" environments/ati/install/db-router-check.sh
# Expect each line to show the user, the database, and the commons-db VM's address. After the farmer install, add
# CHECK_FARMER=1 to also sign in as farmer_registry_user (Secret farmer/farmer-registry, pod in namespace farmer): that
# line shows the registry primary's address.
set -eu
: "${CP:?set CP to a command that runs a shell command on a control-plane node}"
KUBECTL=${KUBECTL:-sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml}
cd "$(dirname "$0")/.."
# The router's own image (it includes psql), so nothing new is pulled.
image=$(awk '/^dbRouter:/{r=1} r && /^  image: /{print $2; exit}' charts/ati-platform/values.yaml)
[ -n "$image" ] || { echo "dbRouter.image not found in charts/ati-platform/values.yaml" >&2; exit 1; }

pod() { # namespace, then lines "database user ENV secret key"
  ns=$1; shift
  env="" tests=""
  for t in "$@"; do
    set -- $t
    env="$env
        - {name: $3, valueFrom: {secretKeyRef: {name: $4, key: $5}}}"
    tests="$tests
          PGPASSWORD=\"\$$3\" psql \"host=db-router.db-proxy.svc.cluster.local dbname=$1 user=$2 connect_timeout=10\" -XAtc \"select current_user || '@' || current_database() || ' on ' || inet_server_addr()\" 2>&1 | tail -1"
  done
  manifest="apiVersion: v1
kind: Pod
metadata: {name: db-router-check, namespace: $ns, labels: {app.kubernetes.io/name: db-router-check}}
spec:
  restartPolicy: Never
  securityContext: {runAsNonRoot: true, runAsUser: 70, runAsGroup: 70, seccompProfile: {type: RuntimeDefault}}
  containers:
    - name: check
      image: $image
      command: [/bin/sh, -c]
      args:
        - |$tests
      env:$env
      securityContext: {allowPrivilegeEscalation: false, readOnlyRootFilesystem: true, capabilities: {drop: [ALL]}}
      resources: {requests: {cpu: 10m, memory: 16Mi}, limits: {memory: 64Mi}}"
  printf '%s\n' "$manifest" | $CP "$KUBECTL apply -f - >/dev/null
    $KUBECTL -n $ns wait pod/db-router-check --for=jsonpath='{.status.phase}'=Succeeded --timeout=120s >/dev/null || true
    $KUBECTL -n $ns logs db-router-check | sed 's/^/   /'
    $KUBECTL -n $ns delete pod db-router-check --wait=false >/dev/null"
}

echo "== through db-router, as Commons' users (expect the commons-db address)"
pod commons \
  "master_data master_data_user MD_PW master-data-db-user master-data-db-user-password" \
  "awe awe_user AWE_PW awe-db-user awe-db-user-password" \
  "audit_manager audit_manager_user AUDIT_PW audit-manager audit-manager-db-user"
if [ "${CHECK_FARMER:-0}" = 1 ]; then
  echo "== through db-router, as the farmer registry's user (expect the registry primary's address)"
  pod farmer "farmer_registry farmer_registry_user FARMER_PW farmer-registry farmer-registry-db-user"
fi
