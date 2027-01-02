#!/bin/sh
# Secrets in namespace participant-registry that the participant-registry chart reads but does not create (what the
# rendered release names and no template makes; commons-novu is optional and not copied). Run before the first install
# and again whenever one of the Commons Secrets below changes; safe to re-run. No secret value is ever printed, put in
# a command line, an environment variable or a file outside the cluster.
#
#   registry-db-admin   copy of db-proxy/registry-db-admin (the registry primary's postgres password, made by
#                       install/db-admin-secret.sh), for the two database-creation jobs (participant_reg,
#                       participant_reg_idgenerator).
#   copies of commons/<name>:
#     commons-keycloak               keycloak-init and the partner-realm hook: the registry's clients in realms staff
#                                    and partner (admin password)
#     master-data-db-user            db-seed: writes the registry's seed data into master_data; celery reads
#                                    master_data with it (values/participant-registry.yaml, global.masterDataDBSecret)
#     awe-db-user                    db-seed: registers the registry's callback in awe
#     commons-services-staff-portal  the APIs' service-account client secret (master data, partner management)
# Not copied: audit-manager and consent-manager (the DA and farmer sanity jobs read them; this chart has no sanity
# job), and nothing like da-keycloak-users (a person sets their own password through Keycloak's mail).
#
# Usage (from the repository root):
#   CP="ssh <control-plane node>" environments/ati/install/participant-registry-secrets.sh
#   CP="sh -c" KUBECTL=kubectl environments/ati/install/participant-registry-secrets.sh   # local kubectl -> oan-cluster
# CP runs a command on that node (the user must be able to sudo there). KUBECTL is the kubectl command on the CP side
# (default: RKE2's kubectl with the node's admin kubeconfig). Every copy is re-applied on every run, so it follows its
# source.
set -eu
: "${CP:?set CP to a command that runs a shell command on a control-plane node}"
KUBECTL=${KUBECTL:-sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml}
NS=participant-registry
# <source namespace>/<name>, copied to participant-registry/<name>
COPIES="db-proxy/registry-db-admin commons/commons-keycloak commons/master-data-db-user commons/awe-db-user
        commons/commons-services-staff-portal"
by="environments/ati/install/participant-registry-secrets.sh"

for c in $COPIES; do
  src=${c%/*} s=${c#*/}
  echo "== $s (copy of $c)"
  # The copy is written on the control plane straight from the source Secret (type and data only).
  $CP "$KUBECTL -n $src get secret $s -o go-template='apiVersion: v1
kind: Secret
metadata:
  name: {{.metadata.name}}
  namespace: $NS
type: {{or .type \"Opaque\"}}
data:
{{range \$k, \$v := .data}}  {{\$k}}: \"{{\$v}}\"
{{end}}' | $KUBECTL apply --server-side --field-manager=ati-participant-registry-secrets -f - >/dev/null"
  # Describe it in Rancher.
  $CP "$KUBECTL -n $NS annotate --overwrite secret $s \
         field.cattle.io/description='Copy of $c, made by $by (not Helm): re-run it when the source changes. See environments/ati/values/participant-registry.yaml.' >/dev/null"
done

# Key names and value lengths only.
names="$(for c in $COPIES; do printf '%s ' "${c#*/}"; done)"
$CP "for s in $names; do
       echo \"-- \$s\"; $KUBECTL -n $NS get secret \$s -o go-template='{{range \$k, \$v := .data}}   {{\$k}}: {{len \$v}} base64 chars{{\"\\n\"}}{{end}}'
     done"
