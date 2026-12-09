#!/bin/sh
# The Farmer reference lookup key of crop or livestock (values/crop.yaml, values/livestock.yaml: farmerReference): an
# Ed25519 key the registry signs its DCI lookups of the farmer registry with. Generated once into the Secret the
# registry mounts (key private-key.pem, plus kid); never replaced by a re-run. Only the public key and the kid are
# printed. The registry's lookups are refused until both registrations below exist:
#   1. Commons Partner Management: partner id PARTNER_<sender id, upper case, - as _> (the farmer partner-api looks
#      the sender's keys up under that id, not under the sender id), with the kid and public key, algorithm EdDSA.
#   2. Consent Manager (staff /consent/v1/partners, role CONSENT_MANAGER_ADMIN): a binding of that partner id for
#      controller farmer-registry, audience = REGISTRY_FARMER_REFERENCE_CONSENT_AUDIENCE, with an active policy for
#      purpose registry_intake, scopes farmer_personal_details + farmer_reference, subject id types fayda_fin +
#      fayda_fan_id, signing alg EdDSA, method partner_signed.
#
#   crop  Secret crop/crop-farmer-lookup-signing-ed25519       kid crop-lookup-ed25519-9e31e54b3e3adc20
#         sender Crop_sown_partner_internal   partner PARTNER_CROP_SOWN_PARTNER_INTERNAL   audience crop-registry
#   live  Secret live/livestock-farmer-lookup-signing-ed25519  kid livestock-lookup-ed25519-3a78da6a1e1d12c6
#         sender Live_stock_partner_internal  partner PARTNER_LIVE_STOCK_PARTNER_INTERNAL  audience livestock-registry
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
        sender=Crop_sown_partner_internal audience=crop-registry values=values/crop.yaml ;;
  live) ns=live secret=livestock-farmer-lookup-signing-ed25519 kid=livestock-lookup-ed25519-3a78da6a1e1d12c6
        sender=Live_stock_partner_internal audience=livestock-registry values=values/livestock.yaml ;;
  *) echo "usage: $0 crop|live" >&2; exit 2 ;;
esac
partner=PARTNER_$(echo "$sender" | tr 'a-z-' 'A-Z_')
by="environments/ati/install/farmer-reference-key.sh"

echo "== $ns/$secret"
$CP "if $KUBECTL -n $ns get secret $secret >/dev/null 2>&1; then
       echo '   exists: kept (a new key would need a new Partner Management registration)'
     else
       openssl genpkey -algorithm ed25519 \
         | $KUBECTL -n $ns create secret generic $secret --from-file=private-key.pem=/dev/stdin --from-literal=kid=$kid >/dev/null
       $KUBECTL -n $ns annotate --overwrite secret $secret \
         field.cattle.io/description='Farmer reference lookup key (Ed25519, kid $kid, Partner Management $partner), made by $by (not Helm). See environments/ati/$values.' >/dev/null
       echo '   generated'
     fi"

echo "== register in Partner Management: partner $partner (sender $sender), kid $kid, algorithm EdDSA, public key:"
$CP "$KUBECTL -n $ns get secret $secret -o go-template='{{index .data \"private-key.pem\" | base64decode}}' | openssl pkey -pubout"
echo "== then bind $partner in Consent Manager: controller farmer-registry, audience $audience (policy: see header)"
