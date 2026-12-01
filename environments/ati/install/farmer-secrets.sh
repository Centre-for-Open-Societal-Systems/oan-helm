#!/bin/sh
# Secrets in namespace farmer that the farmer-registry chart reads but does not create (FARMER.md, "Secrets"). Run
# before the first install and again whenever one of the Commons Secrets below changes; safe to re-run. No secret value
# is ever printed, put in a command line, an environment variable or a file outside the cluster.
#
#   registry-db-admin   postgres-password = the registry primary VM's postgres password (/root/.openg2p/postgres-password
#                       on the VM), for the two database-creation jobs (farmer_registry, farmer_registry_idgenerator).
#                       VM -> pipe -> kubectl on the control plane. Re-applied on every run, so it follows the VM.
#   copies of commons/<name> (re-applied on every run, so they follow Commons):
#     commons-keycloak               keycloak-init: creates the farmer client in Keycloak (admin password)
#     master-data-db-user            db-seed: writes the farmer geo widgets into master_data
#     awe-db-user                    db-seed: registers the farmer callback in awe; sanity
#     commons-services-staff-portal  the farmer APIs' service-account client secret (master data, partner management)
#     audit-manager, consent-manager sanity checks
#
# Usage (from the repository root):
#   CP="ssh <control-plane node>" REG="ssh <registry primary VM>" environments/ati/install/farmer-secrets.sh
# CP and REG run a command on those machines (the user must be able to sudo there). KUBECTL is the kubectl command on
# the CP side (default: RKE2's kubectl with the node's admin kubeconfig).
set -eu
: "${CP:?set CP to a command that runs a shell command on a control-plane node}"
: "${REG:?set REG to a command that runs a shell command on the registry primary VM}"
KUBECTL=${KUBECTL:-sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml}
NS=farmer SRC=commons
COPIES="commons-keycloak master-data-db-user awe-db-user commons-services-staff-portal audit-manager consent-manager"
by="environments/ati/install/farmer-secrets.sh"

echo "== registry-db-admin (from the registry primary)"
$REG "sudo cat /root/.openg2p/postgres-password | tr -d '\n'" \
  | $CP "$KUBECTL -n $NS create secret generic registry-db-admin --from-file=postgres-password=/dev/stdin \
           --dry-run=client -o yaml | $KUBECTL apply --server-side --field-manager=ati-farmer-secrets -f - >/dev/null"

for s in $COPIES; do
  echo "== $s (copy of $SRC/$s)"
  # The copy is written on the control plane straight from the source Secret (type and data only).
  $CP "$KUBECTL -n $SRC get secret $s -o go-template='apiVersion: v1
kind: Secret
metadata:
  name: {{.metadata.name}}
  namespace: $NS
type: {{or .type \"Opaque\"}}
data:
{{range \$k, \$v := .data}}  {{\$k}}: \"{{\$v}}\"
{{end}}' | $KUBECTL apply --server-side --field-manager=ati-farmer-secrets -f - >/dev/null"
done

# Describe them in Rancher, then show key names and value lengths only.
$CP "$KUBECTL -n $NS annotate --overwrite secret registry-db-admin \
       field.cattle.io/description='Registry primary postgres password, for the database-creation jobs. Made by $by (not Helm). See environments/ati/FARMER.md.' >/dev/null
     for s in $COPIES; do
       $KUBECTL -n $NS annotate --overwrite secret \$s \
         field.cattle.io/description=\"Copy of $SRC/\$s, made by $by (not Helm): re-run it when the source changes. See environments/ati/FARMER.md.\" >/dev/null
     done
     for s in registry-db-admin $COPIES; do
       echo \"-- \$s\"; $KUBECTL -n $NS get secret \$s -o go-template='{{range \$k, \$v := .data}}   {{\$k}}: {{len \$v}} base64 chars{{\"\\n\"}}{{end}}'
     done"
