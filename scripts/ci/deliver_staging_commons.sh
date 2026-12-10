#!/usr/bin/env bash
# Deliver Commons services to staging from this checkout of main. Run by ci/jenkins/staging-commons.Jenkinsfile on
# every build of main; nothing is built here.
#
#   deliver_staging_commons.sh <secret values file>
#
# 1. The chart is the archive in repository/ named by environments/staging/commons-services.chart, checked against
#    repository/SHA256SUMS.
# 2. Values are environments/staging/values/commons-services.yaml plus the secret values file (a Jenkins secret file
#    with the keys that are not kept in git: the keymanager keystore password and the Enketo secrets).
# 3. What staging runs is recorded in ConfigMap commons-services-delivery (the pin, the sha256 of the values file and
#    of the secret file, and the commit). If the cluster already runs exactly this, nothing is done; otherwise it is
#    delivered, so a failed or skipped delivery is caught up by the next build of main, whatever that merge changed.
# 4. Guard: every key of the release's saved values must be set by the two files, so --reset-values drops nothing,
#    except keys retired on purpose in environments/staging/commons-services.retired-keys (each with its reason).
#    The merged values are rendered by helm itself; only key names are printed.
# 5. A server-side dry run, then helm upgrade --reset-values --atomic --wait: a failed upgrade is rolled back by Helm.
#    A rollback restores the chart and values only; it cannot undo a database change made by a hook. The record is
#    written only after a successful upgrade.
#    Just before the upgrade, once, scripts/migrate-partner-management-db.sql migrates the Partner Management database
#    (one transaction) after a pg_dump backup; Helm cannot roll that back, the backup is the way back.
#
# Needs KUBECONFIG. HELM_TIMEOUT defaults to 30m.
set -euo pipefail
secrets=${1:?usage: deliver_staging_commons.sh <secret values file>}
release=commons-services namespace=commons record=commons-services-delivery
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
values="$root/environments/staging/values/commons-services.yaml"
version=$(tr -d '[:space:]' < "$root/environments/staging/commons-services.chart")
name="openg2p-commons-services-$version.tgz"
archive="repository/$name"
test -s "$secrets" || { echo "the secret values file is empty or missing" >&2; exit 1; }
(cd "$root/repository" && grep -E "^[0-9a-f]{64}  $name\$" SHA256SUMS | sha256sum -c --quiet -) \
  || { echo "$archive is missing or does not match repository/SHA256SUMS" >&2; exit 1; }

values_sha=$(sha256sum "$values" | cut -d' ' -f1)
secrets_sha=$(sha256sum "$secrets" | cut -d' ' -f1)
wanted="chart=$version values=$values_sha secrets=$secrets_sha"
running=$(kubectl get configmap "$record" -n "$namespace" -o jsonpath='{.data.delivered}' 2>/dev/null || true)
if [ "$running" = "$wanted" ]; then
  echo "staging already runs $release $version with these values; nothing to deliver"
  exit 0
fi
echo "delivering $release $version (staging runs: ${running:-no record})"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/merged/templates"
printf 'apiVersion: v2\nname: merged-values\nversion: 0.0.0\n' > "$work/merged/Chart.yaml"
printf '{{ toJson .Values }}\n' > "$work/merged/templates/values.json"
helm template merged "$work/merged" -f "$values" -f "$secrets" --show-only templates/values.json \
  | grep -v -e '^---' -e '^# Source:' > "$work/given.json"
helm get values "$release" -n "$namespace" -o json > "$work/saved.json"
python3 "$root/scripts/ci/commons_values_guard.py" "$work/saved.json" "$work/given.json"   "$root/environments/staging/commons-services.retired-keys"

# Secrets the values reference by name; a missing one only shows up as a pod stuck in CreateContainerConfigError.
for required in oan-caller-dpi-consent commons-minio; do
  kubectl get secret "$required" -n "$namespace" > /dev/null \
    || { echo "Secret $required is missing in $namespace; create it before delivering (see environments/staging/values/commons-services.yaml)" >&2; exit 1; }
done

flags=(-n "$namespace" --reset-values -f "$values" -f "$secrets")
helm upgrade "$release" "$root/$archive" "${flags[@]}" --dry-run=server > /dev/null

# Partner Management DB migration (scripts/migrate-partner-management-db.sql): one transaction, applied once, after
# every check above has passed and just before the upgrade. Helm's --atomic rollback cannot undo it, so a pg_dump is
# taken first (kept in PM_BACKUP_DIR, default pm-backups/ in the checkout, which the Jenkins job archives) and the restore
# command is printed if anything after this point fails.
pm_migration="$root/scripts/migrate-partner-management-db.sql"
pg_exec() { kubectl exec -i -n "$namespace" commons-postgresql-0 -- env PGPASSWORD="$pg_pass" "$@"; }
pg_pass=$(kubectl get secret -n "$namespace" commons-postgresql -o jsonpath='{.data.postgres-password}' | base64 -d)
if [ "$(pg_exec psql -U postgres -d partner_management -Atc "select to_regclass('public.pm_schema_migrations') is not null and exists (select 1 from public.pm_schema_migrations where version = '2026-12-pm-1.0.2-to-dev.69')")" = t ]; then
  echo "Partner Management DB migration already applied"
else
  backup_dir=${PM_BACKUP_DIR:-$root/pm-backups}
  mkdir -p "$backup_dir"
  backup="$backup_dir/partner_management-$(date -u +%Y%m%dT%H%M%SZ).sql.gz"
  pg_exec pg_dump -U postgres -d partner_management --clean --if-exists | gzip > "$backup"
  test "$(gzip -dc "$backup" | wc -l)" -gt 50 || { echo "backup $backup looks empty; not migrating" >&2; exit 1; }
  echo "running Partner Management DB migration (backup: $backup)"
  pg_exec psql -U postgres -d partner_management -v ON_ERROR_STOP=1 < "$pm_migration"
  trap 'rc=$?; [ "$rc" -eq 0 ] || echo "delivery failed after the Partner Management DB migration committed; restore with: gzip -dc $backup | kubectl exec -i -n $namespace commons-postgresql-0 -- env PGPASSWORD=<postgres-password> psql -U postgres -d partner_management" >&2; rm -rf "$work"' EXIT
fi
helm upgrade "$release" "$root/$archive" "${flags[@]}" --atomic --wait --timeout "${HELM_TIMEOUT:-30m}"

commit=$(git -C "$root" rev-parse HEAD 2>/dev/null || echo unknown)
kubectl create configmap "$record" -n "$namespace" --from-literal=delivered="$wanted" \
  --from-literal=commit="$commit" --dry-run=client -o yaml | kubectl apply -f -
echo "delivered $release $version to staging ($commit)"
