#!/bin/sh
# Set the icon of the listed staff portal tiles in the IAM database.
#
# The tiles are rows of the IAM "applications" table. Most are registered by the chart that owns the
# application, which sends its own icon, so the icon cannot be changed from here by registering again
# (that would also overwrite the tile's URL, order and API addresses). This changes the icon column of the
# listed rows and nothing else. It only writes rows whose icon differs, so a rerun changes nothing.
#
# A listed tile that is not registered yet (its application is installed later, or not at all) is waited
# for up to WAIT_SECONDS, then skipped; the tiles that exist are updated on the first pass.
set -eu

PSQL="psql -X -q -h $DB_HOST -p $DB_PORT -U $DB_USER -d $DB_NAME -v ON_ERROR_STOP=1"
ICON="$(tr -d '\n\r ' < /tiles/icon.b64)"
MNEMONICS="$(grep -v '^[[:space:]]*$' /tiles/mnemonics.txt | tr -d ' \r' | tr '\n' ',' | sed 's/,$//')"

if [ -z "$ICON" ] || [ -z "$MNEMONICS" ]; then
  echo "No icon or no tiles configured; nothing to do."
  exit 0
fi

deadline=$(( $(date +%s) + WAIT_SECONDS ))
while :; do
  missing=""
  if [ "$($PSQL -tAc "SELECT to_regclass('public.applications') IS NOT NULL")" = "t" ]; then
    $PSQL -tA -v icon="$ICON" -v tiles="$MNEMONICS" <<'SQL'
UPDATE applications SET icon_base64 = :'icon', updated_at = now()
WHERE application_mnemonic = ANY (string_to_array(:'tiles', ','))
  AND icon_base64 IS DISTINCT FROM :'icon'
RETURNING 'icon set: ' || application_mnemonic;
SQL
    missing="$($PSQL -tA -v tiles="$MNEMONICS" <<'SQL'
SELECT coalesce(string_agg(t, ','), '')
FROM unnest(string_to_array(:'tiles', ',')) AS t
WHERE NOT EXISTS (SELECT 1 FROM applications a WHERE a.application_mnemonic = t);
SQL
)"
    [ -z "$missing" ] && break
  else
    missing="(applications table does not exist yet)"
  fi
  if [ "$(date +%s)" -ge "$deadline" ]; then
    echo "Not registered, left unchanged: $missing"
    break
  fi
  sleep 10
done
echo "Staff portal tile icons done."
