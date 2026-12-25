#!/bin/sh
# Set the icon of the listed staff portal tiles in the IAM database.
#
# The tiles are rows of an IAM table: "staff_portal_applications" up to IAM 1.4, "applications" from 1.5 (renamed). The
# Job works on whichever exists, on both when an upgrade left the old one behind. Most tiles are registered by the
# chart that owns the application, which sends its own icon, so the icon cannot be changed from here by registering
# again (that would also overwrite the tile's URL, order and API addresses). This changes the icon column of the
# listed rows, and of any other row with the default OpenG2P icon, and nothing else. It only writes rows whose icon
# differs, so a rerun changes nothing.
#
# A listed tile that is not registered yet (its application is installed later, or not at all) is waited
# for up to WAIT_SECONDS, then skipped; the tiles that exist are updated on the first pass.
#
# Every application sends its own icon again when its chart is deployed, after this Job as well. So the Job also
# leaves a trigger on the table: a row written with the default OpenG2P icon (its md5 is DEFAULT_ICON_MD5) is stored
# with the configured icon instead. Any other icon is stored as sent. Empty DEFAULT_ICON_MD5: the trigger is removed.
# A trigger that cannot be set is reported and does not fail the Job, which would roll back the whole upgrade.
set -eu

PSQL="psql -X -q -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -v ON_ERROR_STOP=1"
ICON="$(tr -d '\n\r ' < /tiles/icon.b64)"
MNEMONICS="$(grep -v '^[[:space:]]*$' /tiles/mnemonics.txt | tr -d ' \r' | tr '\n' ',' | sed 's/,$//')"

if [ -z "$ICON" ] || [ -z "$MNEMONICS" ]; then
  echo "No icon or no tiles configured; nothing to do."
  exit 0
fi

case "$DEFAULT_ICON_MD5" in
  *[!0-9a-f]*) echo "DEFAULT_ICON_MD5 is not a lowercase md5" >&2; exit 1 ;;
esac

# The tile tables that exist, comma separated.
tile_tables() {
  $PSQL -tAc "SELECT coalesce(string_agg(t, ','), '') FROM unnest(ARRAY['applications', 'staff_portal_applications']) t WHERE to_regclass('public.' || t) IS NOT NULL"
}

set_trigger() {
  $PSQL -tA -v icon="$ICON" -v old="$DEFAULT_ICON_MD5" -v tables="$tables" <<'SQL'
SET client_min_messages = warning;
SET lock_timeout = '30s';
BEGIN;
SELECT format('DROP TRIGGER IF EXISTS oan_tile_icon ON public.%I', t) FROM unnest(string_to_array(:'tables', ',')) t \gexec
DROP FUNCTION IF EXISTS public.oan_tile_icon();
SELECT format('CREATE FUNCTION public.oan_tile_icon() RETURNS trigger LANGUAGE plpgsql AS %L',
              format('BEGIN NEW.icon_base64 := %L; RETURN NEW; END', :'icon'))
WHERE :'old' <> '' \gexec
SELECT format('CREATE TRIGGER oan_tile_icon BEFORE INSERT OR UPDATE ON public.%I FOR EACH ROW '
              'WHEN (md5(NEW.icon_base64) = %L) EXECUTE FUNCTION public.oan_tile_icon()', t, :'old')
FROM unnest(string_to_array(:'tables', ',')) t WHERE :'old' <> '' \gexec
COMMIT;
SQL
}

# The listed tiles that no given table has, comma separated.
missing_tiles() {
  registered=""
  for table in $(echo "$tables" | tr ',' ' '); do
    registered="$registered,$($PSQL -tAc "SELECT coalesce(string_agg(application_mnemonic, ','), '') FROM public.$table")"
  done
  $PSQL -tA -v tiles="$MNEMONICS" -v registered="$registered" <<'SQL'
SELECT coalesce(string_agg(t, ','), '') FROM unnest(string_to_array(:'tiles', ',')) t
WHERE t <> ALL (string_to_array(:'registered', ','));
SQL
}

trigger_done=""
deadline=$(( $(date +%s) + WAIT_SECONDS ))
while :; do
  missing=""
  tables="$(tile_tables)"
  if [ -n "$tables" ]; then
    # Before the update, so an application registering at the same moment is covered too.
    if [ -z "$trigger_done" ]; then
      if set_trigger; then
        [ -z "$DEFAULT_ICON_MD5" ] || echo "The default icon is now replaced whenever an application sends it."
      else
        echo "WARNING: could not set the trigger; an application's next deployment can bring its own icon back." >&2
      fi
      trigger_done=1
    fi
    for table in $(echo "$tables" | tr ',' ' '); do
      $PSQL -tA -v icon="$ICON" -v old="$DEFAULT_ICON_MD5" -v tiles="$MNEMONICS" -v table="$table" <<'SQL'
UPDATE public.:"table" SET icon_base64 = :'icon', updated_at = now()
WHERE (application_mnemonic = ANY (string_to_array(:'tiles', ',')) OR md5(icon_base64) = :'old')
  AND icon_base64 IS DISTINCT FROM :'icon'
RETURNING 'icon set: ' || application_mnemonic;
SQL
    done
    missing="$(missing_tiles)"
    [ -z "$missing" ] && break
  else
    missing="(no tile table in the IAM database)"
  fi
  if [ "$(date +%s)" -ge "$deadline" ]; then
    echo "Not registered, left unchanged: $missing"
    break
  fi
  sleep 10
done
echo "Staff portal tile icons done."
