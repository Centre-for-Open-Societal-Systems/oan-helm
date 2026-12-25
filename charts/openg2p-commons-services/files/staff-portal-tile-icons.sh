#!/bin/sh
# Set the icon of the listed staff portal tiles in the IAM database.
#
# The tiles are rows of the IAM "staff_portal_applications" table (IAM 1.4), named "applications" from
# IAM 1.5. Most are registered by the chart that owns the application, which sends its own icon, so the icon
# cannot be changed from here by registering again (that would also overwrite the tile's URL, order and API
# addresses). This changes the icon column of the listed rows and nothing else. It only writes rows whose icon
# differs, so a rerun changes nothing.
#
# A listed tile that is not registered yet (its application is installed later, or not at all) is waited
# for up to WAIT_SECONDS, then skipped; the tiles that exist are updated on the first pass. The Job fails if
# after that neither table exists, or none of the listed tiles is registered: nothing was done.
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

set_trigger() {
  $PSQL -tA -v tbl="$TABLE" -v icon="$ICON" -v old="$DEFAULT_ICON_MD5" <<'SQL'
SET client_min_messages = warning;
SET lock_timeout = '30s';
BEGIN;
DROP TRIGGER IF EXISTS oan_tile_icon ON :"tbl";
DROP FUNCTION IF EXISTS oan_tile_icon();
SELECT format('CREATE FUNCTION oan_tile_icon() RETURNS trigger LANGUAGE plpgsql AS %L',
              format('BEGIN NEW.icon_base64 := %L; RETURN NEW; END', :'icon'))
WHERE :'old' <> '' \gexec
SELECT format('CREATE TRIGGER oan_tile_icon BEFORE INSERT OR UPDATE ON %I FOR EACH ROW '
              'WHEN (md5(NEW.icon_base64) = %L) EXECUTE FUNCTION oan_tile_icon()', :'tbl', :'old')
WHERE :'old' <> '' \gexec
COMMIT;
SQL
}

trigger_done=""
deadline=$(( $(date +%s) + WAIT_SECONDS ))
while :; do
  TABLE="$($PSQL -tAc "SELECT CASE WHEN to_regclass('public.applications') IS NOT NULL THEN 'applications'
    WHEN to_regclass('public.staff_portal_applications') IS NOT NULL THEN 'staff_portal_applications' END")"
  if [ -n "$TABLE" ]; then
    # Before the update, so an application registering at the same moment is covered too.
    if [ -z "$trigger_done" ]; then
      if set_trigger; then
        [ -z "$DEFAULT_ICON_MD5" ] || echo "The default icon is now replaced whenever an application sends it."
      else
        echo "WARNING: could not set the trigger; an application's next deployment can bring its own icon back." >&2
      fi
      trigger_done=1
    fi
    $PSQL -tA -v tbl="$TABLE" -v icon="$ICON" -v tiles="$MNEMONICS" <<'SQL'
UPDATE :"tbl" SET icon_base64 = :'icon', updated_at = now()
WHERE application_mnemonic = ANY (string_to_array(:'tiles', ','))
  AND icon_base64 IS DISTINCT FROM :'icon'
RETURNING 'icon set: ' || application_mnemonic;
SQL
    missing="$($PSQL -tA -v tbl="$TABLE" -v tiles="$MNEMONICS" <<'SQL'
SELECT coalesce(string_agg(t, ','), '')
FROM unnest(string_to_array(:'tiles', ',')) AS t
WHERE NOT EXISTS (SELECT 1 FROM :"tbl" a WHERE a.application_mnemonic = t);
SQL
)"
    [ -z "$missing" ] && break
  fi
  if [ "$(date +%s)" -ge "$deadline" ]; then
    if [ -z "$TABLE" ]; then
      echo "ERROR: neither applications nor staff_portal_applications exists in database $DB_NAME." >&2
      exit 1
    fi
    matched="$($PSQL -tA -v tbl="$TABLE" -v tiles="$MNEMONICS" <<'SQL'
SELECT count(*) FROM :"tbl" WHERE application_mnemonic = ANY (string_to_array(:'tiles', ','));
SQL
)"
    if [ "$matched" -eq 0 ]; then
      echo "ERROR: no row in $TABLE matches the listed tiles: $MNEMONICS" >&2
      exit 1
    fi
    echo "Not registered, left unchanged: $missing"
    break
  fi
  sleep 10
done
echo "Staff portal tile icons done."
