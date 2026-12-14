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
# every check above has passed and just before the upgrade. It runs as a Job in commons: the deployer may create Jobs
# but not exec into pods. The Job's init container takes a pg_dump of partner_management and refuses to go on if it
# looks empty; its main container then runs the migration. The dump is read from the init container's log and kept in
# PM_BACKUP_DIR (default pm-backups/ in the checkout, which the Jenkins job archives). Helm's --atomic rollback cannot
# undo the migration, so the restore command is printed if anything after it fails. Once done, ConfigMap
# pm-db-migration-done records it and later builds skip this.
pm_job=pm-db-migration
if kubectl get configmap pm-db-migration-done -n "$namespace" > /dev/null 2>&1; then
  echo "Partner Management DB migration already applied"
else
  pg_image=$(kubectl get pod commons-postgresql-0 -n "$namespace" -o jsonpath='{.spec.containers[0].image}')
  kubectl delete job "$pm_job" -n "$namespace" --ignore-not-found > /dev/null
  kubectl create configmap pm-db-migration-sql -n "$namespace" \
    --from-file=migrate.sql="$root/scripts/migrate-partner-management-db.sql" --dry-run=client -o yaml | kubectl apply -f - > /dev/null
  sed "s#__PG_IMAGE__#$pg_image#" <<'JOB' | kubectl apply -n "$namespace" -f - > /dev/null
apiVersion: batch/v1
kind: Job
metadata:
  name: pm-db-migration
spec:
  backoffLimit: 0
  ttlSecondsAfterFinished: 86400
  template:
    spec:
      restartPolicy: Never
      imagePullSecrets:
        - name: ecr-pull-secret
      securityContext:
        runAsNonRoot: true
        runAsUser: 1001
      volumes:
        - name: backup
          emptyDir: {}
        - name: sql
          configMap:
            name: pm-db-migration-sql
      initContainers:
        - name: backup
          image: __PG_IMAGE__
          command: [bash, -ec]
          args:
            - |
              pg_dump -d partner_management --clean --if-exists > /backup/pm.sql
              test "$(wc -l < /backup/pm.sql)" -gt 50
              echo "-- BEGIN PM BACKUP"
              cat /backup/pm.sql
              echo "-- END PM BACKUP"
          env: &pgenv
            - {name: PGHOST, value: commons-postgresql}
            - {name: PGUSER, value: postgres}
            - name: PGPASSWORD
              valueFrom: {secretKeyRef: {name: commons-postgresql, key: postgres-password}}
          volumeMounts: [{name: backup, mountPath: /backup}]
          securityContext: {allowPrivilegeEscalation: false}
      containers:
        - name: migrate
          image: __PG_IMAGE__
          command: [psql, -v, ON_ERROR_STOP=1, -d, partner_management, -f, /sql/migrate.sql]
          env: *pgenv
          volumeMounts: [{name: sql, mountPath: /sql}]
          securityContext: {allowPrivilegeEscalation: false}
JOB
  echo "running Partner Management DB migration as Job $pm_job"
  outcome=''
  for _ in $(seq 1 90); do
    state=$(kubectl get job "$pm_job" -n "$namespace" -o jsonpath='{.status.succeeded}/{.status.failed}')
    case "$state" in 1/*) outcome=ok; break ;; */1) outcome=failed; break ;; esac
    sleep 5
  done
  kubectl logs "job/$pm_job" -n "$namespace" -c migrate || true
  if [ "$outcome" != ok ]; then
    echo "Partner Management DB migration did not succeed (${outcome:-timed out}); it is one transaction, so nothing was changed" >&2
    kubectl logs "job/$pm_job" -n "$namespace" -c backup 2>&1 | grep -v -e '^-- ' | tail -5 >&2 || true
    exit 1
  fi
  backup_dir=${PM_BACKUP_DIR:-$root/pm-backups}
  mkdir -p "$backup_dir"
  backup="$backup_dir/partner_management-$(date -u +%Y%m%dT%H%M%SZ).sql.gz"
  kubectl logs "job/$pm_job" -n "$namespace" -c backup | sed -n '/^-- BEGIN PM BACKUP$/,/^-- END PM BACKUP$/p' | gzip > "$backup"
  kubectl create configmap pm-db-migration-done -n "$namespace" --from-literal=applied="$(date -u +%FT%TZ)" > /dev/null
  trap 'rc=$?; [ "$rc" -eq 0 ] || echo "delivery failed after the Partner Management DB migration committed; an admin can restore with: gzip -dc $backup | kubectl exec -i -n $namespace commons-postgresql-0 -- env PGPASSWORD=<postgres-password> psql -U postgres -d partner_management" >&2; rm -rf "$work"' EXIT
fi
helm upgrade "$release" "$root/$archive" "${flags[@]}" --atomic --wait --timeout "${HELM_TIMEOUT:-30m}"

commit=$(git -C "$root" rev-parse HEAD 2>/dev/null || echo unknown)
kubectl create configmap "$record" -n "$namespace" --from-literal=delivered="$wanted" \
  --from-literal=commit="$commit" --dry-run=client -o yaml | kubectl apply -f -
echo "delivered $release $version to staging ($commit)"
