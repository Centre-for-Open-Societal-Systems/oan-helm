#!/bin/sh
# Set the icon of the listed staff portal tiles in the IAM database.
#
# The tiles are rows of the IAM "staff_portal_applications" table (IAM 1.4), named "applications" from
# IAM 1.5. The Job works on whichever exists, on both when an upgrade left the old one behind. Most are registered by the chart that owns the application, which sends its own icon, so the icon
# cannot be changed from here by registering again (that would also overwrite the tile's URL, order and API
# addresses). This changes the icon column of the listed rows and nothing else. It only writes rows whose icon
# differs, so a rerun changes nothing.
#
# A listed tile that is not registered yet (its application is installed later, or not at all) is waited
# for up to WAIT_SECONDS, then skipped; the tiles that exist are updated on the first pass. A missing tile or
# table is only logged as a warning, so the Helm upgrade continues.
#
# Every application sends its own icon again when its chart is deployed, after this Job as well. So the Job also
# leaves a trigger on each table: a row written with the default OpenG2P icon (its md5 is DEFAULT_ICON_MD5) is stored
# with the configured icon instead. Any other icon is stored as sent. Empty DEFAULT_ICON_MD5: the trigger is removed.
# A trigger that cannot be set is reported and does not fail the Job, which would roll back the whole upgrade.
#
# The tiles in HIDDEN_TILES are stored with active = false. A trigger keeps them so when IAM seeds them again.
set -eu

PSQL="psql -X -q -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -v ON_ERROR_STOP=1"
ICON="$(tr -d '\n\r ' < /tiles/icon.b64)"
MNEMONICS="$(grep -v '^[[:space:]]*$' /tiles/mnemonics.txt | tr -d ' \r' | tr '\n' ',' | sed 's/,$//')"

[ -n "$ICON" ] || MNEMONICS=""
if [ -z "$MNEMONICS" ] && [ -z "$HIDDEN_TILES" ]; then
  echo "No icon or no tiles configured; nothing to do."
  exit 0
fi

case "$DEFAULT_ICON_MD5" in
  *[!0-9a-f]*) echo "DEFAULT_ICON_MD5 is not a lowercase md5" >&2; exit 1 ;;
esac

# The tile tables that exist, separated by spaces.
tile_tables() {
  $PSQL -tAc "SELECT coalesce(string_agg(t, ' '), '') FROM unnest(ARRAY['applications', 'staff_portal_applications']) t
    WHERE to_regclass('public.' || t) IS NOT NULL"
}

set_trigger() {
  $PSQL -tA -v tables="$TABLES" -v icon="$ICON" -v old="$DEFAULT_ICON_MD5" <<'SQL'
SET client_min_messages = warning;
SET lock_timeout = '30s';
BEGIN;
SELECT format('DROP TRIGGER IF EXISTS oan_tile_icon ON %I', t) FROM unnest(string_to_array(:'tables', ' ')) t \gexec
DROP FUNCTION IF EXISTS oan_tile_icon();
SELECT format('CREATE FUNCTION oan_tile_icon() RETURNS trigger LANGUAGE plpgsql AS %L',
              format('BEGIN NEW.icon_base64 := %L; RETURN NEW; END', :'icon'))
WHERE :'old' <> '' \gexec
SELECT format('CREATE TRIGGER oan_tile_icon BEFORE INSERT OR UPDATE ON %I FOR EACH ROW '
              'WHEN (md5(NEW.icon_base64) = %L) EXECUTE FUNCTION oan_tile_icon()', t, :'old')
FROM unnest(string_to_array(:'tables', ' ')) t WHERE :'old' <> '' \gexec
COMMIT;
SQL
}

set_hidden() {
  $PSQL -tA -v tables="$TABLES" -v hidden="$HIDDEN_TILES" <<'SQL'
SET client_min_messages = warning;
SET lock_timeout = '30s';
BEGIN;
SELECT format('DROP TRIGGER IF EXISTS oan_tile_hidden ON %I', t) FROM unnest(string_to_array(:'tables', ' ')) t \gexec
CREATE OR REPLACE FUNCTION oan_tile_hidden() RETURNS trigger LANGUAGE plpgsql AS 'BEGIN NEW.active := false; RETURN NEW; END';
SELECT format('CREATE TRIGGER oan_tile_hidden BEFORE INSERT OR UPDATE ON %I FOR EACH ROW '
              'WHEN (NEW.application_mnemonic = ANY (string_to_array(%L, '',''))) EXECUTE FUNCTION oan_tile_hidden()', t, :'hidden')
FROM unnest(string_to_array(:'tables', ' ')) t WHERE :'hidden' <> '' \gexec
SELECT format('UPDATE %I SET active = false, updated_at = now() WHERE application_mnemonic = ANY (string_to_array(%L, '','')) '
              'AND active IS DISTINCT FROM false RETURNING ''tile hidden: '' || application_mnemonic', t, :'hidden')
FROM unnest(string_to_array(:'tables', ' ')) t WHERE :'hidden' <> '' \gexec
COMMIT;
SQL
}

# The listed tiles that none of the tables has, separated by commas.
missing_tiles() {
  registered=""
  for table in $TABLES; do
    registered="$registered,$($PSQL -tAc "SELECT coalesce(string_agg(application_mnemonic, ','), '') FROM $table")"
  done
  $PSQL -tA -v tiles="$MNEMONICS" -v registered="$registered" <<'SQL'
SELECT coalesce(string_agg(t, ','), '')
FROM unnest(string_to_array(:'tiles', ',')) AS t
WHERE t <> ALL (string_to_array(:'registered', ','));
SQL
}

trigger_done=""
deadline=$(( $(date +%s) + WAIT_SECONDS ))
while :; do
  missing=""
  TABLES="$(tile_tables)"
  if [ -n "$TABLES" ]; then
    # Before the update, so an application registering at the same moment is covered too.
    if [ -z "$trigger_done" ]; then
      if set_trigger; then
        [ -z "$DEFAULT_ICON_MD5" ] || echo "The default icon is now replaced whenever an application sends it."
      else
        echo "WARNING: could not set the trigger; an application's next deployment can bring its own icon back." >&2
      fi
      set_hidden || echo "WARNING: could not hide tiles: $HIDDEN_TILES" >&2
      trigger_done=1
    fi
    for table in $TABLES; do
      $PSQL -tA -v tbl="$table" -v icon="$ICON" -v tiles="$MNEMONICS" <<'SQL'
UPDATE :"tbl" SET icon_base64 = :'icon', updated_at = now()
WHERE application_mnemonic = ANY (string_to_array(:'tiles', ','))
  AND icon_base64 IS DISTINCT FROM :'icon'
RETURNING 'icon set: ' || application_mnemonic;
SQL
    done
    missing="$(missing_tiles)"
    [ -z "$missing" ] && break
  fi
  if [ "$(date +%s)" -ge "$deadline" ]; then
    if [ -z "$TABLES" ]; then
      echo "WARNING: neither applications nor staff_portal_applications exists in database $DB_NAME; no icon set." >&2
    else
      echo "WARNING: not registered, left unchanged: $missing" >&2
    fi
    break
  fi
  sleep 10
done
echo "Staff portal tile icons done."
