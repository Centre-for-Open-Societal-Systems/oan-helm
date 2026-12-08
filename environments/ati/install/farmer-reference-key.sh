#!/bin/sh
# The Farmer reference lookup key of crop or livestock (values/crop.yaml, values/livestock.yaml: farmerReference): an
# Ed25519 key the registry signs its DCI lookups of the farmer registry with. Generated once into the Secret the
# registry mounts (key private-key.pem, plus kid); never replaced by a re-run. Only the public key and the kid are
# printed: register them in Commons Partner Management under the sender id, the registry's lookups are refused until
# then.
#
#   crop  Secret crop/crop-farmer-lookup-signing-ed25519       kid crop-lookup-ed25519-9e31e54b3e3adc20
#         sender Crop_sown_partner_internal
#   live  Secret live/livestock-farmer-lookup-signing-ed25519  kid livestock-lookup-ed25519-3a78da6a1e1d12c6
#         sender Live_stock_partner_internal
#
# The kid must equal REGISTRY_FARMER_REFERENCE_SIGNING_KID in the values file.
#
# Usage (from the repository root):
#   CP="ssh <control-plane node>" environments/ati/install/farmer-reference-key.sh crop
#   CP="sh -c" KUBECTL=kubectl environments/ati/install/farmer-reference-key.sh live    # local kubectl -> oan-cluster
# CP runs a command where kubectl and openssl are (the private key goes from openssl to kubectl through a pipe there,
# never to a file or the terminal). KUBECTL as in install/crop-secrets.sh.
set -eu
: "${CP:?set CP to a command that runs a shell command on a control-plane node}"
KUBECTL=${KUBECTL:-sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml}
case "${1:-}" in
  crop) ns=crop secret=crop-farmer-lookup-signing-ed25519 kid=crop-lookup-ed25519-9e31e54b3e3adc20
        sender=Crop_sown_partner_internal values=values/crop.yaml ;;
  live) ns=live secret=livestock-farmer-lookup-signing-ed25519 kid=livestock-lookup-ed25519-3a78da6a1e1d12c6
        sender=Live_stock_partner_internal values=values/livestock.yaml ;;
  *) echo "usage: $0 crop|live" >&2; exit 2 ;;
esac
by="environments/ati/install/farmer-reference-key.sh"

echo "== $ns/$secret"
$CP "if $KUBECTL -n $ns get secret $secret >/dev/null 2>&1; then
       echo '   exists: kept (a new key would need a new Partner Management registration)'
     else
       openssl genpkey -algorithm ed25519 \
         | $KUBECTL -n $ns create secret generic $secret --from-file=private-key.pem=/dev/stdin --from-literal=kid=$kid >/dev/null
       $KUBECTL -n $ns annotate --overwrite secret $secret \
         field.cattle.io/description='Farmer reference lookup key (Ed25519, kid $kid, Partner Management sender $sender), made by $by (not Helm). See environments/ati/$values.' >/dev/null
       echo '   generated'
     fi"

echo "== register in Partner Management: sender $sender, kid $kid, algorithm EdDSA, public key:"
$CP "$KUBECTL -n $ns get secret $secret -o go-template='{{index .data \"private-key.pem\" | base64decode}}' | openssl pkey -pubout"
