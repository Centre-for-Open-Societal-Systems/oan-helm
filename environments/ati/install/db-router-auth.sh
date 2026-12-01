#!/bin/sh
# Sign-in lookups for the database router (ati-platform db-router, FARMER.md "Database"). Run once before the router
# is installed; safe to re-run. No secret value is ever printed, put in a command line, an environment variable or a
# file outside the cluster: the password goes Secret -> pipe -> psql's standard input on the VM.
#
# What it does:
#   1. Secret db-proxy/db-router-auth, key userlist.txt = '"pgbouncer_auth" "<password>"' (32 random characters,
#      created once and kept).
#   2. On the registry primary VM and on the commons-db VM, in the `postgres` database, as the local `postgres` user:
#      role pgbouncer_auth (LOGIN, that password, nothing else) and function pgbouncer.get_auth(name), which returns
#      the stored SCRAM secret of one NON-superuser role. The router calls it to check a client's password against the
#      server that holds the client's database. The registry replica gets both by replication.
#      Statement logging is switched off for the password change, so it cannot reach the PostgreSQL log.
#
# Usage (from the repository root):
#   CP="ssh <control-plane node>" REG="ssh <registry primary VM>" COM="ssh <commons-db VM>" \
#     environments/ati/install/db-router-auth.sh
# CP, REG and COM run a command on those machines (the user must be able to sudo there). KUBECTL is the kubectl command
# on the CP side (default: RKE2's kubectl with the node's admin kubeconfig).
set -eu
: "${CP:?set CP to a command that runs a shell command on a control-plane node}"
: "${REG:?set REG to a command that runs a shell command on the registry primary VM}"
: "${COM:?set COM to a command that runs a shell command on the commons-db VM}"
KUBECTL=${KUBECTL:-sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml}
NS=db-proxy SECRET=db-router-auth ROLE=pgbouncer_auth
by="environments/ati/install/db-router-auth.sh"

echo "== Secret $NS/$SECRET (create once)"
$CP "$KUBECTL -n $NS get secret $SECRET >/dev/null 2>&1 \
  || { pw=\$(LC_ALL=C tr -dc 'A-Za-z0-9' </dev/urandom | head -c 32); printf '\"$ROLE\" \"%s\"\n' \"\$pw\" \
       | $KUBECTL -n $NS create secret generic $SECRET --from-file=userlist.txt=/dev/stdin >/dev/null; }
  $KUBECTL -n $NS annotate --overwrite secret $SECRET \
    field.cattle.io/description='Password of role $ROLE (the router signs in with it to look users up). Made by $by (not Helm). See environments/ati/FARMER.md.' >/dev/null"

# The SQL runs on the VM with the password read from standard input into a shell variable (never an argument).
apply_role() {
  $CP "$KUBECTL -n $NS get secret $SECRET -o jsonpath='{.data.userlist\\.txt}' | base64 -d | sed 's/^\"$ROLE\" \"\\(.*\\)\"\$/\\1/'" \
    | $1 "pw=\$(cat); [ \${#pw} -eq 32 ] || { echo 'password not read' >&2; exit 1; }
          sudo -u postgres psql -X -q -v ON_ERROR_STOP=1 -d postgres <<SQL
BEGIN;
SET LOCAL log_statement = 'none';
SET LOCAL log_min_duration_statement = -1;
DO \\\$\\\$ BEGIN
  IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = '$ROLE') THEN CREATE ROLE $ROLE LOGIN; END IF;
END \\\$\\\$;
ALTER ROLE $ROLE WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION PASSWORD '\$pw';
COMMENT ON ROLE $ROLE IS 'Database router (ati-platform db-router) sign-in lookups only. Made by $by.';
CREATE SCHEMA IF NOT EXISTS pgbouncer AUTHORIZATION postgres;
GRANT USAGE ON SCHEMA pgbouncer TO $ROLE;
CREATE OR REPLACE FUNCTION pgbouncer.get_auth(p_usename name) RETURNS TABLE(usename name, passwd text)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog AS
  \\\$f\\\$ SELECT s.usename, s.passwd FROM pg_catalog.pg_shadow s WHERE s.usename = p_usename AND NOT s.usesuper \\\$f\\\$;
REVOKE ALL ON FUNCTION pgbouncer.get_auth(name) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION pgbouncer.get_auth(name) TO $ROLE;
COMMIT;
SQL
          sudo -u postgres psql -X -At -d postgres -c \"SELECT 'role ' || rolname || ', login ' || rolcanlogin || ', superuser ' || rolsuper FROM pg_roles WHERE rolname = '$ROLE'\"
          sudo -u postgres psql -X -At -d postgres -c \"SELECT 'function ' || p.oid::regprocedure || ', security definer ' || p.prosecdef FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'pgbouncer'\""
}

echo "== registry primary"; apply_role "$REG"
echo "== commons-db";       apply_role "$COM"
$CP "echo \"-- $SECRET\"; $KUBECTL -n $NS get secret $SECRET -o go-template='{{range \$k, \$v := .data}}   {{\$k}}: {{len \$v}} base64 chars{{\"\\n\"}}{{end}}'"
