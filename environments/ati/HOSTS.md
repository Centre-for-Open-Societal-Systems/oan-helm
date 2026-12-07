# Web addresses: `<name>-oan.ati.gov.et`

**Decided 2026-12-04:** every OAN web address is `<name>-oan.ati.gov.et` (`keycloak-oan.ati.gov.et`,
`farmer-registry-oan.ati.gov.et`, ...), not `<name>.oan.ati.gov.et`. Each name is one label under `ati.gov.et`, so
ATI's `*.ati.gov.et` certificate covers it. That certificate is already in Secret `istio-system/oan-tls` (installed
2026-12-02, [ISTIO.md](ISTIO.md)); `*.oan.ati.gov.et` would have needed a new certificate, because a wildcard covers
exactly one label.

**State:** **switched**: ati-platform 0.8.0 (revision 11), Commons and the farmer registry on 2026-12-04; crop,
livestock and DA on 2026-12-05. The cluster serves only the `<name>-oan` names; ATI's certificate verifies on them
(checked through Traefik 10.1.165.53 with the address forced). **Waiting on ATI's DNS** (the 32 names below): until
then the pods cannot resolve `keycloak-oan.ati.gov.et`, so the IAM registration hooks fail and every release except
ati-platform and `commons` stays Helm status `failed`.

## What follows from it

| | |
|---|---|
| DNS | one A record per name in ATI's internal DNS (zone `ati.gov.et`), each → 10.1.165.53 (Traefik). No wildcard: `*.ati.gov.et` is ATI's whole domain |
| Certificate | ATI's `*.ati.gov.et` (in place). `install/tls-secret.sh` checks it covers `keycloak-oan.ati.gov.et` |
| Login cookie domain | `.ati.gov.et`: the only parent the OAN names share. Browsers send the OAN session cookies to every `*.ati.gov.et` site they open, so ATI's other sites on that domain can receive them |
| Traefik Ingress + Istio Gateway | `*.ati.gov.et` (ati-platform). Only the names DNS sends to 10.1.165.53 arrive, i.e. the OAN names |
| Keycloak's chart route | openg2p-commons-base fixes its own Keycloak Gateway + VirtualService as `keycloak.<domain>` in its templates (no value). `keycloak-oan` is routed by ati-platform (`ingress.routes`, VirtualService `istio-system/oan-keycloak-oan`); the chart's own `keycloak.ati.gov.et` route stays, unused (no DNS) |

## Where it is set

| File | What |
|---|---|
| [`values/domain.yaml`](values/domain.yaml) | `global.baseDomain: ati.gov.et`, `global.hostSuffix: "-oan"`: the only place. Passed first to every release |
| [`values/hosts/`](values/hosts/) `commons-base.yaml`, `commons-services.yaml`, `farmer.yaml`, `crop.yaml`, `livestock.yaml`, `da.yaml` | per release: every chart value that holds a web address, as `<name>-oan.{{ .Values.global.baseDomain }}`. Written by the tool below from the pinned chart's own defaults; only values that change what the release renders. Passed after `domain.yaml`, before the release's values |
| [`tools/hosts-values.rb`](tools/hosts-values.rb) | writes a `values/hosts/` file (local `helm template` only, no cluster): `ruby tools/hosts-values.rb <chart archive> <release> <namespace> <values file> > values/hosts/<file>` |
| [`install/hosts-check.sh`](install/hosts-check.sh) | run by `install/commons.sh` and `install/farmer.sh` before Helm changes anything: renders the release and **stops** if any web address under the domain is not `<name>-oan` (prints only the names) |
| `values/commons-services.yaml`, `values/farmer.yaml` | the few web addresses those files set themselves (Garage route and S3 endpoint, IAM staff UI client URLs, farmer image policy), written `garage-oan.{{ .Values.global.baseDomain }}` etc. |
| `values/crop.yaml`, `values/livestock.yaml`, `values/da.yaml` | these spell out every web address themselves, as `<name>-oan.{{ .Values.global.baseDomain }}`; so their `values/hosts/` files are empty (`{}`) for the pinned chart versions, kept so a new chart version is checked and filled the same way |
| `values/ati-platform.yaml` | `ingress.routes`: the `keycloak-oan` route |

Proof (2026-12-04, local renders of the pinned charts, before vs after): in `commons`, `commons-services` and
`farmer-registry` every web address changes from `<name>.oan.ati.gov.et` to `<name>-oan.ati.gov.et` (including the
two login-provider Secrets), the cookie domain from `.oan.ati.gov.et` to `.ati.gov.et`, and nothing else changes
except Keycloak's chart route (above) and the stamps of two hooks, which make those hooks run again. ati-platform:
only `*.oan.ati.gov.et` → `*.ati.gov.et` and the new `keycloak-oan` route.

**New chart version or a new registry:** run the tool for it (and add the `-f values/hosts/<file>` to its install
script, as in `install/farmer.sh`). If it is forgotten, the install script stops and lists the names.

## The names (all in the cluster)

| Release | Names (each `<name>-oan.ati.gov.et`) |
|---|---|
| `commons` | `keycloak`, `kafka` |
| `commons-services` | `staff-iam`, `agent-iam`, `iam-staff-ui`, `staff-portal`, `awe`, `master-data`, `master-data-ui`, `consent-manager`, `consent-manager-partner`, `partner-management`, `partner-management-partner-api`, `auditmanager`, `odk-central`, `garage` |
| `farmer-registry` | `farmer-registry`, `staff-farmer`, `partner-farmer`, `idgenerator-farmer` |
| `cropsown-registry` | `crop-registry`, `staff-crop`, `partner-crop`, `idgenerator-crop` |
| `livestock-registry` | `livestock-registry`, `staff-livestock`, `partner-livestock`, `idgenerator-livestock` |
| `da-registry` | `da-registry`, `staff-da`, `partner-da`, `idgenerator-da` |
| `grievance`, `grievance-gateway`, `grievance-ui` | `grievance-service`, `grievance-service-desk`, `grievance` (through APISIX, [GRIEVANCE.md](GRIEVANCE.md); not in the 32 below, requested separately) |

32 names. The DNS request for ATI is these, as A records → 10.1.165.53.

A2C (`install/a2c.sh`) does not use `global.baseDomain` and has no public route: `a2c-service.oan.ati.gov.et` in
`values/oan-a2c-service.yaml` is the Frappe site's name (the site created in its database; nginx picks the site by
it), left as it is. Renaming it means renaming the Frappe site, so decide it with A2C's owners.

## Switching the cluster (done 2026-12-04/05; kept for reference and for step 5)

From the repository root, with the usual `REMOTE`/`HELM` (and `KUBECTL` for farmer) for a control-plane node. Nothing
on the VMs changes (Garage and PostgreSQL know no web address).

1. `environments/ati/install/ati-platform.sh`: 0.8.0. Ingress and Gateway become `*.ati.gov.et`, route
   `keycloak-oan` added. From here the old `.oan.` names get no route (they had no DNS anyway).
2. `environments/ati/install/commons.sh base`: Keycloak's public name (`KC_HOSTNAME`, so the token issuer) becomes
   `keycloak-oan.ati.gov.et` (Keycloak restarts); its client-setup Job runs again (its name carries a hash of the
   new redirect URIs) and writes them.
3. Delete Job `commons/commons-services-master-data-iam-register-1` (a regular Job that holds a web address in its
   pod spec; Helm cannot change a Job's pod spec), then `environments/ati/install/commons.sh services`: every
   Commons service gets the new names; the client-setup Jobs run again; the issuer-sync and public-client-URL hooks
   run again. Helm status stays `failed` (IAM registrations) until DNS.
4. `environments/ati/install/farmer.sh`: farmer's routes, links and Keycloak client. Status stays `failed` (IAM
   registration hook) until DNS. The same for `crop.sh`, `livestock.sh`, `da.sh` where those registries are installed.
5. After ATI's DNS records: run 3 (deleting that Job first again if it failed) and 4 again: the IAM registrations,
   db-seed, sanity and reporting-views hooks run; both releases end `deployed`.

Checks after step 4 (before DNS, from a control-plane node, forcing the address):
`curl -s --resolve keycloak-oan.ati.gov.et:443:10.1.165.53 https://keycloak-oan.ati.gov.et/realms/staff` answers
with the realm and issuer `https://keycloak-oan.ati.gov.et/realms/staff`, and the certificate verifies with no `-k`;
the same for `staff-portal-oan` and `farmer-registry-oan`.

Optional: run `install/tls-secret.sh` again with the same certificate files, only to refresh the Secret's description
(it still says `*.oan.ati.gov.et`).

Users log in again after the switch (tokens carry the old issuer).
