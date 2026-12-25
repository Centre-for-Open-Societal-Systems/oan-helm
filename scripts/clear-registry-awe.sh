#!/usr/bin/env bash
# Clear stale AWE (Approval Workflow Engine) runtime rows belonging to a single
# wiped registry from the shared AWE PostgreSQL database.
#
# Why SQL is used: the AWE API provides cancellation (POST /v1/awe/requests/{id}/cancel)
# which marks requests cancelled instead of deleting them, and GET /v1/awe/requests
# has no filter for registry id / callback_secret_id.
#
# Documented references:
#   - API Reference:
#     https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/api-reference
#   - Technical Architecture (approval_request, approval_task):
#     https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/technical-architecture
#   - Integration with Registry (callback_url, callback_secret_id):
#     https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/integration-with-registry
#   - ORM schema (FK order, circular approval_task <-> approval_decision FK):
#     OpenG2P/awe src/awe/models/request.py, webhook.py, secret.py
#
# Scoping: exact match on public.approval_request.callback_secret_id = <registry-id>
# (the registry chart's global.aweCallbackSecretId, which defaults to the Helm release
# name: e.g. farmer-registry, cropsown-registry, livestock-registry). Never scopes by
# source_service (which holds the submitting user JWT sub) or artifact_type (shared).
#
# Preserved tables: approval_policy, approval_stage, approver_rule, callback_secret,
# audit_action, user_delegation, all other registries' rows, and any legacy rows where
# callback_secret_id IS NULL.
#
# Connection settings come from standard libpq environment variables (PGHOST, PGPORT,
# PGUSER, PGPASSWORD / PGPASSFILE). No credentials or hosts are hard-coded.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  clear-registry-awe.sh --registry-id <id> [--database <name>] [--dry-run | --execute [--confirm <id>]]

Options:
  --registry-id <id>  Exact AWE callback_secret_id of the wiped registry (e.g. the Helm release name).
  --database <name>   AWE PostgreSQL database name (default: $AWE_DATABASE or awe).
  --dry-run           Print row counts only without modifying data (default).
  --execute           Delete the scoped approval requests and dependent runtime rows atomically.
  --confirm <id>      Confirmation guard for --execute; must match --registry-id verbatim.
                      Required in non-interactive shells.
  -h, --help          Show this help text.

Environment:
  Standard libpq variables (PGHOST, PGPORT, PGUSER, PGPASSWORD, PGPASSFILE, PGSSLMODE).
  AWE_DATABASE        Optional default for --database when the flag is omitted.

Modes:
  Dry-run executes inside BEGIN READ ONLY ... ROLLBACK.
  Execute breaks the circular FK between approval_task.decision_id and
  approval_decision.task_id and deletes runtime rows inside one transaction.

Docs:
  https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/api-reference
  https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/technical-architecture
  https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/integration-with-registry
EOF
}

die() {
  echo "ERROR: $*" >&2
  exit "${EXIT_CODE:-2}"
}

REGISTRY_ID=""
DATABASE="${AWE_DATABASE:-awe}"
MODE=""
CONFIRM=""

while [ $# -gt 0 ]; do
  case "$1" in
    --registry-id)
      [ $# -ge 2 ] || die "--registry-id requires a value"
      REGISTRY_ID="$2"
      shift 2
      ;;
    --registry-id=*)
      REGISTRY_ID="${1#*=}"
      shift
      ;;
    --database)
      [ $# -ge 2 ] || die "--database requires a value"
      DATABASE="$2"
      shift 2
      ;;
    --database=*)
      DATABASE="${1#*=}"
      shift
      ;;
    --dry-run)
      [ -z "$MODE" ] || [ "$MODE" = dry-run ] || die "--dry-run and --execute are mutually exclusive"
      MODE="dry-run"
      shift
      ;;
    --execute)
      [ -z "$MODE" ] || [ "$MODE" = execute ] || die "--dry-run and --execute are mutually exclusive"
      MODE="execute"
      shift
      ;;
    --confirm)
      [ $# -ge 2 ] || die "--confirm requires a value"
      CONFIRM="$2"
      shift 2
      ;;
    --confirm=*)
      CONFIRM="${1#*=}"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      die "unknown option: $1 (use --help for usage)"
      ;;
  esac
done

[ -n "$MODE" ] || MODE="dry-run"
[ -n "$REGISTRY_ID" ] || die "--registry-id is required"
[[ "$REGISTRY_ID" =~ ^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$ ]] \
  || die "invalid --registry-id '$REGISTRY_ID': expected 1-128 characters matching [A-Za-z0-9][A-Za-z0-9._-]*"
[[ "$DATABASE" =~ ^[A-Za-z_][A-Za-z0-9_-]{0,62}$ ]] \
  || die "invalid --database '$DATABASE': expected a PostgreSQL identifier"

if [ "$MODE" = dry-run ] && [ -n "$CONFIRM" ]; then
  die "--confirm can only be used with --execute"
fi

if [ "$MODE" = execute ]; then
  if [ -n "$CONFIRM" ]; then
    [ "$CONFIRM" = "$REGISTRY_ID" ] \
      || die "confirmation mismatch: --confirm '$CONFIRM' does not match --registry-id '$REGISTRY_ID'; no rows deleted"
  elif [ -t 0 ]; then
    # Interactive guard is checked after printing the dry-run summary below.
    :
  else
    die "--execute requires --confirm '$REGISTRY_ID' in non-interactive mode; no rows deleted"
  fi
fi

command -v psql >/dev/null 2>&1 || { EXIT_CODE=1; die "psql is required in PATH"; }

run_dry_run() {
  psql -X -v ON_ERROR_STOP=1 -v "registry_id=$REGISTRY_ID" -d "$DATABASE" -Atq <<'SQL'
BEGIN READ ONLY;
SELECT 'Mode: dry-run (no changes made)';
SELECT 'Registry ID: ' || :'registry_id';
SELECT 'Approval requests to delete: ' || COUNT(*)
  FROM public.approval_request
 WHERE callback_secret_id = :'registry_id';
SELECT 'Approval tasks to delete: ' || COUNT(*)
  FROM public.approval_task
 WHERE request_id IN (
   SELECT id FROM public.approval_request WHERE callback_secret_id = :'registry_id'
 );
SELECT 'Approval decisions to delete: ' || COUNT(*)
  FROM public.approval_decision
 WHERE request_id IN (
   SELECT id FROM public.approval_request WHERE callback_secret_id = :'registry_id'
 );
SELECT 'Approval events to delete: ' || COUNT(*)
  FROM public.approval_event
 WHERE request_id IN (
   SELECT id FROM public.approval_request WHERE callback_secret_id = :'registry_id'
 );
SELECT 'Webhook deliveries to delete: ' || COUNT(*)
  FROM public.webhook_delivery
 WHERE event_id IN (
   SELECT id FROM public.approval_event
    WHERE request_id IN (
      SELECT id FROM public.approval_request WHERE callback_secret_id = :'registry_id'
    )
 );
SELECT 'Idempotency keys to delete: ' || COUNT(*)
  FROM public.idempotency_key
 WHERE response_payload->>'request_id' IN (
   SELECT id FROM public.approval_request WHERE callback_secret_id = :'registry_id'
 );
SELECT 'Other registries requests (untouched): ' || COUNT(*)
  FROM public.approval_request
 WHERE callback_secret_id IS NOT NULL
   AND callback_secret_id <> :'registry_id';
SELECT 'Unscoped requests with NULL callback_secret_id (untouched): ' || COUNT(*)
  FROM public.approval_request
 WHERE callback_secret_id IS NULL;
ROLLBACK;
SQL
}

run_execute() {
  psql -X -v ON_ERROR_STOP=1 -v "registry_id=$REGISTRY_ID" -d "$DATABASE" -Atq <<'SQL'
BEGIN;
CREATE TEMP TABLE _awe_cleanup_targets (
  id varchar(36) PRIMARY KEY
) ON COMMIT DROP;

INSERT INTO _awe_cleanup_targets (id)
SELECT id
  FROM public.approval_request
 WHERE callback_secret_id = :'registry_id';

SELECT 'Mode: execute';
SELECT 'Registry ID: ' || :'registry_id';
SELECT 'Approval requests matched: ' || COUNT(*)
  FROM _awe_cleanup_targets;
SELECT 'Approval tasks matched: ' || COUNT(*)
  FROM public.approval_task
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets);
SELECT 'Approval decisions matched: ' || COUNT(*)
  FROM public.approval_decision
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets);
SELECT 'Approval events matched: ' || COUNT(*)
  FROM public.approval_event
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets);
SELECT 'Webhook deliveries matched: ' || COUNT(*)
  FROM public.webhook_delivery
 WHERE event_id IN (
   SELECT id FROM public.approval_event
    WHERE request_id IN (SELECT id FROM _awe_cleanup_targets)
 );
SELECT 'Idempotency keys matched: ' || COUNT(*)
  FROM public.idempotency_key
 WHERE response_payload->>'request_id' IN (SELECT id FROM _awe_cleanup_targets);
SELECT 'Other registries requests (untouched): ' || COUNT(*)
  FROM public.approval_request
 WHERE callback_secret_id IS NOT NULL
   AND callback_secret_id <> :'registry_id';
SELECT 'Unscoped requests with NULL callback_secret_id (untouched): ' || COUNT(*)
  FROM public.approval_request
 WHERE callback_secret_id IS NULL;

-- Break circular FK: approval_task.decision_id <-> approval_decision.task_id
UPDATE public.approval_task
   SET decision_id = NULL
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets)
   AND decision_id IS NOT NULL;

DELETE FROM public.approval_decision
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets);

DELETE FROM public.webhook_delivery
 WHERE event_id IN (
   SELECT id FROM public.approval_event
    WHERE request_id IN (SELECT id FROM _awe_cleanup_targets)
 );

DELETE FROM public.approval_event
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets);

DELETE FROM public.approval_task
 WHERE request_id IN (SELECT id FROM _awe_cleanup_targets);

DELETE FROM public.idempotency_key
 WHERE response_payload->>'request_id' IN (SELECT id FROM _awe_cleanup_targets);

DELETE FROM public.approval_request
 WHERE id IN (SELECT id FROM _awe_cleanup_targets);

SELECT 'Deleted approval requests for ' || :'registry_id' || '. Remaining: ' || COUNT(*)
  FROM public.approval_request
 WHERE callback_secret_id = :'registry_id';
COMMIT;
SQL
}

if [ "$MODE" = dry-run ]; then
  run_dry_run
  exit 0
fi

if [ -z "$CONFIRM" ]; then
  run_dry_run
  printf 'Type "%s" to permanently delete these AWE rows (anything else aborts): ' "$REGISTRY_ID" >&2
  read -r reply || reply=""
  if [ "$reply" != "$REGISTRY_ID" ]; then
    EXIT_CODE=1
    die "confirmation aborted; no rows deleted"
  fi
fi

run_execute
