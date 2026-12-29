# Staff portal application tiles

The staff portal reads `GET /user-access/get_staff_portal_applications` from
its configured IAM. A Git merge does not publish a tile: an owning deployment
must register the application catalog. The mnemonic must match the Keycloak
client ID used for the application's roles. Registered applications without
client roles in the current user's token appear disabled; assign approved
roles in IAM/Keycloak and sign in again to refresh the staff session.

## Consent Manager

Enable `consentStaffPortalTile.enabled` in the existing Commons Services release
when the Consent UI is enabled. The development overlay enables it. Its
post-install/upgrade Job uses the existing `consent-manager` service credentials
from the namespace-local Secret, posts only that application's IAM catalog and
maps the existing `CONSENT_MANAGER_ADMIN` and `CONSENT_MANAGER_APPROVER` roles.
It does not create users, assign roles or change Keycloak clients. The tile
opens the Consent staff console, not the partner portal or partner API.

The URL is derived from `openg2p-consent-manager.global.consentManagerHostname`.
IAM URL, token endpoint, client ID, Secret reference, image and tile order are
Helm values under `consentStaffPortalTile`. Keep the mnemonic/client ID aligned
with the existing Consent authorization configuration. Never commit tokens or
client secret values. The selected IAM must trust the token's issuer.
The tile registers with the OAN icon (`files/oan-tile-icon.png`); set `consentStaffPortalTile.iconBase64` to
send another. While it is enabled,
the tile icon Job leaves this tile alone.

The registration is an idempotent upsert. Failures stop the Helm hook rather
than reporting an installed-but-unregistered tile. Rehearse install, rerun and
failure recovery against the intended environment before a Commons upgrade;
retain the existing release, private values and unrelated image/resource pins.
Default installations keep this optional Job disabled. Dev.8 adds this feature
without modifying any previously published chart archive.

## Registry dashboards

Each owning registry chart deploys its UI and runs the dashboard image's
`iam/keycloak-setup.mjs` followed by `iam/register.mjs`. These register a tile
under `farmer-registry-dashboard`, `cropsown-registry-dashboard` or
`livestock-registry-dashboard`; staff require that client's `Dashboard Viewer`
role. The UI BFF uses a separate service identity for chart API calls.

The UI/API source PRs were merged on 21 October. At the live read-only check,
the three registry delivery PRs remained open and none of the three dashboard
UIs was deployed. IAM therefore had no registry-dashboard entries. Complete
the owning registry build/deployment and its IAM and authenticated-chart smoke
hooks; do not register dead links as proof of a working dashboard. Existing
Farmer ownership/image-only and hook-rehearsal gates remain mandatory.

Use the central `staff-portal.development.oanstaging.com` and shared development
IAM cookie domain `.development.oanstaging.com`; the registry overlays own
these addresses. Dashboard routes use the existing `istio-system/development`
Gateway without taking ownership of it.

## Tile icons

Each tile's icon is stored in IAM (the `staff_portal_applications` table, `applications` from IAM 1.5) and is whatever the registering chart sent, so
most tiles carry the OpenG2P default. The charts that register them read it from a file
bundled in the chart and have no value to override it. `staffPortalTileIcons` runs a post-install/upgrade Job that sets the OAN
icon (`files/oan-tile-icon.png`, or `iconBase64`) on the tiles listed under `staffPortalTileIcons.tiles`, by
mnemonic. It updates only the icon column, in the IAM database the issuer-sync Job already uses. It does not
call the register API, because registering overwrites the whole row (URL, order, API addresses). Only rows whose
icon differs are written, so a rerun changes nothing; a listed tile that is not registered is waited for
(`waitSeconds`) and then skipped. A tile still missing, or no table at all, is logged as a warning and the upgrade
continues. Where both tables exist, both are updated. Default off; the dev overlay enables it.

An application sends its own icon again whenever its chart is deployed. The Job therefore leaves a trigger,
`oan_tile_icon`, on that table: a row written with the default OpenG2P icon (`defaultIconMd5`) is stored
with the OAN icon instead; any other icon is stored as sent. It covers every tile, listed or not. To remove it, set
`defaultIconMd5` to an empty string for one upgrade; disabling `staffPortalTileIcons` alone leaves it in place. If the
trigger cannot be set, the Job logs a warning and the upgrade continues.

The tile name is separate: Master Data's comes from `master-data.iamRegister.applicationDescription`.

## Hidden tiles

`staffPortalTileIcons.hiddenTiles` lists application mnemonics that the portal must not show. The list is empty in the
chart. New Dev lists `openg2p-minio` and `openg2p-superset`. The tile icon Job sets `active = false` on those rows in
whichever IAM tile table exists. It also leaves the `oan_tile_hidden` trigger, so IAM seeding cannot switch them on
again. It needs `staffPortalTileIcons.enabled`. A failure is a warning and does not fail the upgrade.

Removing a mnemonic drops its protection at the next run of the Job. The row stays inactive until IAM seeds it again.
After an IAM upgrade that creates a new tile table, run the Job again with `hookStamps.force`.

## Verification

After rollout, sign in to the central staff portal with an approved account.
Confirm the tile label and URL, enabled state for assigned users, disabled
state for unassigned users and the destination's own authorization. A tile or
an open health endpoint alone does not prove dashboard chart access. No default
staff grants are added by this integration.

The dev.8 package excludes Python bytecode caches from both source seals and
chart archives. Test imports therefore do not change package provenance on
another Python version or checkout. Earlier archives remain unchanged.

## ARTI branding (New Dev)

New Dev sets `staffPortalTileIcons.iconBase64` to the ARTI sunrise symbol. `staffPortalBranding` creates a ConfigMap
from `staffPortalBranding.files` with the header logo and tab icons. The dev values mount it into the Staff Portal's `/app/public`
and set `BRAND_NAME`, `BRAND_LOGO_URL` and `BRAND_FAVICON_URL`. The ConfigMap needs a Commons chart version that
has `templates/staff-portal-branding.yaml`; the portal still starts with an older one, without the images.
