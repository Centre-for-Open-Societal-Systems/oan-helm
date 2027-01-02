#!/usr/bin/env bash
# Deliver Commons services to prod (ATI's oan-cluster, release commons-services in namespace commons) from this checkout
# of main. Run by ci/jenkins/prod-commons.Jenkinsfile; nothing is built here.
#
#   DRY_RUN=1 scripts/ci/deliver_prod_commons.sh                      # checks + server dry run + list of changes
#   PROD_BACKUP_REF=<backup id> scripts/ci/deliver_prod_commons.sh    # the upgrade (after an admin approved it)
#
# 1. The cluster: the kubeconfig must name exactly one cluster, ATI's (PROD_SERVER).
# 2. The chart: environments/ati/commons-services.chart names a release candidate 1.0.0-rc.N, the archive
#    repository/main/openg2p-commons-services-1.0.0-rc.N.tgz, checked against repository/main/SHA256SUMS. A release
#    candidate is the dev build staging delivered, re-versioned and nothing else (scripts/ci/commons_promotion.py cut-rc).
# 3. Values, in the order of environments/ati/install/commons.sh: values/domain.yaml, values/hosts/commons-services.yaml,
#    values/commons-services.yaml. ATI keeps no secret values: the charts generate their passwords and keep them.
# 4. What prod runs is recorded in ConfigMap commons-services-delivery (chart and the sha256 of the three value files).
#    The upgrade is skipped when prod already runs exactly this; the dry run always runs.
# 5. Guards before anything changes: every saved value key is set by the files (else --reset-values would drop it),
#    except keys in environments/ati/commons-services.retired-keys; the Secrets the values name exist; every web
#    address is <name>-oan.<domain> (install/hosts-check.sh). Only key and object names are ever printed.
# 6. DRY_RUN=1: server dry run, then the objects the upgrade adds, removes and changes (names only).
#    Otherwise: PROD_BACKUP_REF is required (the dumps of the commons-services databases on the commons-db VM, taken
#    for this deploy). The one-time Partner Management migration (scripts/migrate-partner-management-db.sql, one
#    transaction, a no-op when already applied) runs as a Job just before the upgrade when the chart bundles a
#    Partner Management other than 1.0.2 and ConfigMap pm-db-migration-done is missing. Then
#    helm upgrade --reset-values --atomic --wait: a failed upgrade is rolled back by Helm, but a database change is not;
#    the backup is the way back.
#
# Needs KUBECONFIG, docker (helm and kubectl run from pinned images, as the registries' deploy-prod.sh), python3, curl.
set -euo pipefail
: "${KUBECONFIG:?bind the prod kubeconfig (Jenkins credential prod-commons-kubeconfig)}"
PROD_SERVER=${PROD_SERVER:-https://rancher.ati.gov.et/k8s/clusters/c-m-jxz2kvq4}
HELM_IMAGE=${HELM_IMAGE:-alpine/helm:3.19.0}
KUBECTL_IMAGE=${KUBECTL_IMAGE:-registry.k8s.io/kubectl:v1.31.4}
# Already pulled on ATI (the farmer registry's init jobs); psql 16 matches the commons-db VM.
PG_CLIENT_IMAGE=${PG_CLIENT_IMAGE:-docker.io/library/postgres:16-alpine@sha256:32d89e53fae4fdd5b1dfc4d5b3bab30ddc63bc11828467ac89f80e4fcb9ae585}
release=commons-services ns=commons record=commons-services-delivery
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
env_dir="$root/environments/ati"
work=$(mktemp -d "$root/.prod-commons.XXXXXX")
trap 'rm -rf "$work"' EXIT

helm() {
  docker run --rm --network host -u "$(id -u):$(id -g)" -e HOME=/tmp -e KUBECONFIG=/kubeconfig \
    -v "$KUBECONFIG:/kubeconfig:ro" -v "$root:$root" -w "$root" "$HELM_IMAGE" "$@"
}
kubectl() {
  docker run --rm -i --network host -u "$(id -u):$(id -g)" -e HOME=/tmp -e KUBECONFIG=/kubeconfig \
    -v "$KUBECONFIG:/kubeconfig:ro" -v "$root:$root" -w "$root" "$KUBECTL_IMAGE" "$@"
}
# LOCAL_TOOLS=1: helm and kubectl of the host (HELM_BIN, KUBECTL_BIN), e.g. a dry run from a control-plane node.
if [ "${LOCAL_TOOLS:-0}" = 1 ]; then
  helm() { command ${HELM_BIN:-helm} "$@"; }
  kubectl() { command ${KUBECTL_BIN:-kubectl} "$@"; }
fi
stop() { echo "STOP: $*" >&2; exit 1; }

echo "== cluster"
servers=$(kubectl config view -o jsonpath='{range .clusters[*]}{.cluster.server}{"\n"}{end}' | sed '/^$/d')
[ "$servers" = "$PROD_SERVER" ] || stop "the kubeconfig must name exactly one cluster, $PROD_SERVER (it names: $(echo $servers))"
echo "   $PROD_SERVER"

echo "== chart"
version=$(tr -d '[:space:]' < "$env_dir/commons-services.chart")
[[ $version =~ ^[0-9]+\.[0-9]+\.[0-9]+-rc\.[0-9]+$ ]] \
  || stop "environments/ati/commons-services.chart is $version; prod runs only release candidates N.N.N-rc.N"
name="openg2p-commons-services-$version.tgz"
archive="repository/main/$name"
(cd "$root/repository/main" && grep -E "^[0-9a-f]{64}  $name\$" SHA256SUMS | sha256sum -c --quiet -) \
  || stop "$archive is missing or does not match repository/main/SHA256SUMS"
helm show chart "$archive" > "$work/chart.yaml"
echo "   $version, promoted from $(awk '/oan.org\/promoted-from:/{gsub(/'"'"'/, "", $2); print $2}' "$work/chart.yaml")"

values=("$env_dir/values/domain.yaml" "$env_dir/values/hosts/commons-services.yaml" "$env_dir/values/commons-services.yaml")
value_flags=()
for file in "${values[@]}"; do value_flags+=(-f "$file"); done
flags=(-n "$ns" --reset-values "${value_flags[@]}")   # helm template takes no --reset-values: it gets value_flags
values_sha=$(cat "${values[@]}" | sha256sum | cut -d' ' -f1)
wanted="chart=$version values=$values_sha"
running=$(kubectl get configmap "$record" -n "$ns" -o jsonpath='{.data.delivered}' 2>/dev/null || true)

echo "== running release"
helm history "$release" -n "$ns" --max 3
helm get values "$release" -n "$ns" -o json > "$work/saved.json"
helm get manifest "$release" -n "$ns" > "$work/current.yaml"
echo "   record: ${running:-none}"

echo "== values guard"
mkdir -p "$work/merged/templates"
printf 'apiVersion: v2\nname: merged-values\nversion: 0.0.0\n' > "$work/merged/Chart.yaml"
printf '{{ toJson .Values }}\n' > "$work/merged/templates/values.json"
helm template merged "$work/merged" "${value_flags[@]}" --show-only templates/values.json \
  | grep -v -e '^---' -e '^# Source:' > "$work/given.json"
python3 "$root/scripts/ci/commons_values_guard.py" "$work/saved.json" "$work/given.json" \
  "$env_dir/commons-services.retired-keys"

echo "== prerequisites (environments/ati/install/commons-secrets.sh)"
missing=""
for secret in commons-postgresql commons-websub-encryption consent-manager-otp-dev; do
  kubectl get secret "$secret" -n "$ns" -o name > /dev/null 2>&1 || missing="$missing $secret"
done
[ -z "$missing" ] || stop "missing Secrets in $ns:$missing"
echo "   Secrets present"

echo "== hosts"
helm template "$release" "$archive" -n "$ns" "${value_flags[@]}" > "$work/render.yaml"
sh "$env_dir/install/hosts-check.sh" < "$work/render.yaml"

pm=$(awk '/^- /{n=""} /name: partner-management$/{n=1} n && /version:/{print $2; exit}' "$work/chart.yaml")
pm_needed=no
if [ "$pm" != "1.0.2" ] && ! kubectl get configmap pm-db-migration-done -n "$ns" > /dev/null 2>&1; then pm_needed=yes; fi

if [ "${DRY_RUN:-0}" = 1 ]; then
  echo "== server dry run (nothing applied)"
  helm upgrade "$release" "$archive" "${flags[@]}" --dry-run=server --hide-secret > "$work/dry-run.txt"
  sed -n '/^MANIFEST:/,$p' "$work/dry-run.txt" | tail -n +2 > "$work/new.yaml"
  echo "== changes (object names only; Secrets by name, their content is never compared)"
  python3 - "$work/current.yaml" "$work/new.yaml" "$work/render.yaml" <<'PY'
import hashlib, re, sys
def objects(path):
    found = {}
    for doc in re.split(r"(?m)^---\s*$", open(path, encoding="utf-8").read()):
        kind = re.search(r"(?m)^kind:\s*(\S+)", doc)
        name = re.search(r"(?m)^metadata:\s*\n(?:\s+.*\n)*?\s{2}name:\s*['\"]?([^'\"\s]+)", doc)
        if kind and name and not re.search(r"(?m)^\s+['\"]?helm\.sh/hook['\"]?:", doc):
            body = re.sub(r"(?m)^# Source:.*\n", "", doc).strip()
            found["%s/%s" % (kind.group(1), name.group(1))] = hashlib.sha256(body.encode()).hexdigest()
    return found
old, new = objects(sys.argv[1]), objects(sys.argv[2])
# --hide-secret leaves Secrets out of the dry run, so they come from helm template, by name only. Hooks are skipped
# everywhere: helm get manifest has none, and Helm does not own them.
new = {n: h for n, h in new.items() if not n.startswith("Secret/")}
new.update({n: old.get(n, "") for n in objects(sys.argv[3]) if n.startswith("Secret/")})
for label, names in (("added", sorted(set(new) - set(old))), ("removed", sorted(set(old) - set(new))),
                     ("changed", sorted(n for n in set(old) & set(new) if old[n] != new[n]))):
    print("   %s (%d)" % (label, len(names)))
    for n in names:
        print("     " + n)
PY
  echo "== Partner Management migration: chart bundles partner-management $pm; migration needed: $pm_needed"
  [ "$running" = "$wanted" ] && echo "== prod already runs $release $version with these values; prod-deploy would change nothing"
  exit 0
fi

if [ "$running" = "$wanted" ]; then
  echo "prod already runs $release $version with these values; nothing to deliver"
  exit 0
fi
[ -n "${PROD_BACKUP_REF:-}" ] || stop "set PROD_BACKUP_REF to the backup of the commons-services databases taken for this deploy"
helm upgrade "$release" "$archive" "${flags[@]}" --dry-run=server --hide-secret > /dev/null

if [ "$pm_needed" = yes ]; then
  echo "== Partner Management DB migration (one transaction; backup: $PROD_BACKUP_REF)"
  job=pm-db-migration
  kubectl delete job "$job" -n "$ns" --ignore-not-found > /dev/null
  kubectl create configmap pm-db-migration-sql -n "$ns" --from-file=migrate.sql="$root/scripts/migrate-partner-management-db.sql" \
    --dry-run=client -o yaml | kubectl apply -f - > /dev/null
  sed "s#__PG_IMAGE__#$PG_CLIENT_IMAGE#" <<'JOB' | kubectl apply -n "$ns" -f - > /dev/null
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
      securityContext:
        runAsNonRoot: true
        runAsUser: 70
      volumes:
        - name: sql
          configMap:
            name: pm-db-migration-sql
      containers:
        - name: migrate
          image: __PG_IMAGE__
          command: [psql, -v, ON_ERROR_STOP=1, -d, partner_management, -f, /sql/migrate.sql]
          env:
            - {name: PGHOST, value: commons-postgresql}
            - {name: PGUSER, value: postgres}
            - name: PGPASSWORD
              valueFrom: {secretKeyRef: {name: commons-postgresql, key: postgres-password}}
          volumeMounts: [{name: sql, mountPath: /sql}]
          securityContext: {allowPrivilegeEscalation: false}
JOB
  outcome=''
  for _ in $(seq 1 90); do
    state=$(kubectl get job "$job" -n "$ns" -o jsonpath='{.status.succeeded}/{.status.failed}')
    case "$state" in 1/*) outcome=ok; break ;; */1) outcome=failed; break ;; esac
    sleep 5
  done
  kubectl logs "job/$job" -n "$ns" -c migrate | tail -20 || true
  [ "$outcome" = ok ] || stop "the Partner Management migration did not succeed (${outcome:-timed out}); it is one transaction, so nothing was changed"
  kubectl create configmap pm-db-migration-done -n "$ns" --from-literal=applied="$(date -u +%FT%TZ)" \
    --from-literal=backup="$PROD_BACKUP_REF" > /dev/null
  trap 'rc=$?; [ "$rc" -eq 0 ] || echo "the upgrade failed after the Partner Management migration committed; restore partner_management from $PROD_BACKUP_REF before running the previous chart" >&2; rm -rf "$work"' EXIT
fi

echo "== upgrade to openg2p-commons-services $version (backup: $PROD_BACKUP_REF)"
helm upgrade "$release" "$archive" "${flags[@]}" --atomic --wait --timeout "${HELM_TIMEOUT:-30m}"
helm history "$release" -n "$ns" --max 2

commit=$(git -C "$root" rev-parse HEAD 2>/dev/null || echo unknown)
kubectl create configmap "$record" -n "$ns" --from-literal=delivered="$wanted" --from-literal=commit="$commit" \
  --from-literal=backup="$PROD_BACKUP_REF" --dry-run=client -o yaml | kubectl apply -f - > /dev/null
echo "delivered $release $version to prod ($commit)"
