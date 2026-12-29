"""Unit tests for scripts/clear-registry-awe.sh.

Captures the exact psql arguments and SQL emitted by the script through a fake psql
binary, and executes that SQL against an in-memory/file SQLite database mirroring the
OpenG2P/awe schema (with foreign keys enabled, including the circular FK between
approval_task.decision_id and approval_decision.task_id).
"""
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'clear-registry-awe.sh'

FAKE_PSQL = r'''#!/usr/bin/env bash
set -euo pipefail
printf '%s\n' "$@" > "$PSQL_ARGS"
cat > "$PSQL_SQL"
echo "fake-psql-ok"
'''

# Mirrors OpenG2P/awe src/awe/models/{policy,secret,audit,delegation,request,webhook}.py.
AWE_SCHEMA = '''
PRAGMA foreign_keys = ON;

CREATE TABLE approval_policy (
    id TEXT PRIMARY KEY,
    policy_key TEXT NOT NULL,
    version INTEGER NOT NULL,
    name TEXT NOT NULL,
    status TEXT NOT NULL,
    artifact_type TEXT NOT NULL
);

CREATE TABLE approval_stage (
    id TEXT PRIMARY KEY,
    policy_id TEXT NOT NULL REFERENCES approval_policy(id) ON DELETE CASCADE,
    stage_order INTEGER NOT NULL
);

CREATE TABLE approver_rule (
    id TEXT PRIMARY KEY,
    stage_id TEXT NOT NULL REFERENCES approval_stage(id) ON DELETE CASCADE,
    rule_type TEXT NOT NULL
);

CREATE TABLE callback_secret (
    id TEXT PRIMARY KEY,
    caller_service TEXT NOT NULL,
    secret_hash TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE audit_action (
    id TEXT PRIMARY KEY,
    action TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    resource_id TEXT NOT NULL
);

CREATE TABLE user_delegation (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL,
    delegate_to TEXT NOT NULL
);

CREATE TABLE idempotency_key (
    key TEXT PRIMARY KEY,
    response_payload TEXT NOT NULL
);

CREATE TABLE approval_request (
    id TEXT PRIMARY KEY,
    policy_id TEXT NOT NULL REFERENCES approval_policy(id),
    policy_key TEXT NOT NULL,
    policy_version INTEGER NOT NULL,
    artifact_type TEXT NOT NULL,
    artifact_id TEXT NOT NULL,
    source_service TEXT NOT NULL,
    status TEXT NOT NULL,
    callback_url TEXT,
    callback_secret_id TEXT REFERENCES callback_secret(id)
);

CREATE TABLE approval_task (
    id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL REFERENCES approval_request(id) ON DELETE CASCADE,
    stage_id TEXT NOT NULL REFERENCES approval_stage(id),
    stage_order INTEGER NOT NULL,
    assignee TEXT NOT NULL,
    status TEXT NOT NULL,
    decision_id TEXT REFERENCES approval_decision(id)
);

CREATE TABLE approval_decision (
    id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL REFERENCES approval_request(id) ON DELETE CASCADE,
    task_id TEXT NOT NULL REFERENCES approval_task(id),
    stage_order INTEGER NOT NULL,
    actor TEXT NOT NULL,
    action TEXT NOT NULL
);

CREATE TABLE approval_event (
    id TEXT PRIMARY KEY,
    request_id TEXT NOT NULL REFERENCES approval_request(id) ON DELETE CASCADE,
    event_type TEXT NOT NULL,
    payload TEXT NOT NULL
);

CREATE TABLE webhook_delivery (
    id TEXT PRIMARY KEY,
    event_id TEXT NOT NULL REFERENCES approval_event(id) ON DELETE CASCADE,
    url TEXT NOT NULL,
    status TEXT NOT NULL
);
'''


def find_bash():
    if os.name == 'nt':
        git_bash = Path(r'C:\Program Files\Git\bin\bash.exe')
        if git_bash.exists():
            return str(git_bash)
    return shutil.which('bash')


def adapt_postgres_sql_to_sqlite(sql, registry_id):
    """Translate psql-only syntax while keeping every table name, WHERE clause and order intact."""
    sql = re.sub(r'^\s*--.*$', '', sql, flags=re.MULTILINE)
    sql = sql.replace('BEGIN READ ONLY;', 'BEGIN;')
    sql = sql.replace('ON COMMIT DROP', '')
    sql = sql.replace('public.', '')
    sql = sql.replace("varchar(36)", 'TEXT')
    sql = sql.replace(":'registry_id'", "'" + registry_id.replace("'", "''") + "'")
    return sql


def execute_captured_sql(conn, sql, registry_id):
    """Execute SQL statements one by one and collect SELECT output lines."""
    translated = adapt_postgres_sql_to_sqlite(sql, registry_id)
    lines = []
    for stmt in translated.split(';'):
        stmt = stmt.strip()
        if not stmt:
            continue
        cur = conn.execute(stmt)
        if stmt.upper().startswith('SELECT'):
            for row in cur.fetchall():
                lines.append(row[0])
    return lines


def seed_sample_data(conn):
    """Seed three registries, a prefix-colliding registry, and a NULL callback_secret_id row.

    All requests share the same submitting user (source_service) and artifact_type so tests
    prove scoping uses callback_secret_id only.
    """
    conn.executescript('''
        INSERT INTO callback_secret (id, caller_service, secret_hash, status) VALUES
            ('cropsown-registry', 'cropsown-registry-staff-portal', 'hash-crop', 'active'),
            ('cropsown-registry-2', 'cropsown-registry-2-staff-portal', 'hash-crop2', 'active'),
            ('livestock-registry', 'livestock-registry-staff-portal', 'hash-live', 'active'),
            ('farmer-registry', 'farmer-registry-staff-portal', 'hash-farmer', 'active');

        INSERT INTO approval_policy (id, policy_key, version, name, status, artifact_type) VALUES
            ('pol-crop', 'registry.change_request.cropsown.default', 1, 'Crop CR', 'active', 'registry.change_request'),
            ('pol-crop-farmer', 'registry.change_request.cropsown-farmer.default', 1, 'Crop farmer CR', 'active', 'registry.change_request'),
            ('pol-live', 'registry.change_request.livestock.default', 1, 'Livestock CR', 'active', 'registry.change_request'),
            ('pol-farmer', 'registry.change_request.farmer.default', 1, 'Farmer CR', 'active', 'registry.change_request');

        INSERT INTO approval_stage (id, policy_id, stage_order) VALUES
            ('stg-crop', 'pol-crop', 1),
            ('stg-crop-farmer', 'pol-crop-farmer', 1),
            ('stg-live', 'pol-live', 1),
            ('stg-farmer', 'pol-farmer', 1);

        INSERT INTO approver_rule (id, stage_id, rule_type) VALUES
            ('rule-crop', 'stg-crop', 'role'),
            ('rule-live', 'stg-live', 'role');

        INSERT INTO audit_action (id, action, resource_type, resource_id) VALUES
            ('aud-1', 'policy.create', 'policy', 'pol-crop');

        INSERT INTO user_delegation (id, user_id, delegate_to) VALUES
            ('del-1', 'user-a', 'user-b');
    ''')

    rows = [
        ('req-crop-1', 'pol-crop', 'registry.change_request.cropsown.default', 'cropsown-registry', 'http://cropsown-registry-staff-portal-api.crop.svc.cluster.local/awe/webhooks/decision', 'stg-crop', True),
        ('req-crop-2', 'pol-crop-farmer', 'registry.change_request.cropsown-farmer.default', 'cropsown-registry', 'http://cropsown-registry-staff-portal-api.crop.svc.cluster.local/awe/webhooks/decision', 'stg-crop-farmer', False),
        ('req-crop2-1', 'pol-crop', 'registry.change_request.cropsown.default', 'cropsown-registry-2', 'http://cropsown-registry-2-staff-portal-api.crop2.svc.cluster.local/awe/webhooks/decision', 'stg-crop', True),
        ('req-live-1', 'pol-live', 'registry.change_request.livestock.default', 'livestock-registry', 'http://livestock-registry-staff-portal-api.live.svc.cluster.local/awe/webhooks/decision', 'stg-live', True),
        ('req-farmer-1', 'pol-farmer', 'registry.change_request.farmer.default', 'farmer-registry', 'http://farmer-registry-staff-portal-api.farmer.svc.cluster.local/awe/webhooks/decision', 'stg-farmer', True),
        ('req-null-1', 'pol-farmer', 'registry.change_request.farmer.default', None, 'http://legacy.local/awe/webhooks/decision', 'stg-farmer', True),
    ]
    for req_id, pol_id, pol_key, secret_id, cb_url, stage_id, with_decision in rows:
        task_id = f'task-{req_id}'
        event_id = f'evt-{req_id}'
        deliv_id = f'dlv-{req_id}'
        # Same submitting user sub across all registries to guard against source_service scoping.
        conn.execute(
            'INSERT INTO approval_request VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, ?)',
            (req_id, pol_id, pol_key, 'registry.change_request', f'art-{req_id}', 'shared-user-sub', 'pending', cb_url, secret_id),
        )
        conn.execute(
            'INSERT INTO approval_task VALUES (?, ?, ?, 1, ?, ?, NULL)',
            (task_id, req_id, stage_id, 'approver-1', 'completed' if with_decision else 'open'),
        )
        if with_decision:
            dec_id = f'dec-{req_id}'
            conn.execute(
                'INSERT INTO approval_decision VALUES (?, ?, ?, 1, ?, ?)',
                (dec_id, req_id, task_id, 'approver-1', 'approve'),
            )
            conn.execute(
                'UPDATE approval_task SET decision_id = ? WHERE id = ?',
                (dec_id, task_id),
            )
        conn.execute(
            'INSERT INTO approval_event VALUES (?, ?, ?, ?)',
            (event_id, req_id, 'request_created', '{}'),
        )
        conn.execute(
            'INSERT INTO webhook_delivery VALUES (?, ?, ?, ?)',
            (deliv_id, event_id, cb_url, 'delivered'),
        )
        conn.execute(
            'INSERT INTO idempotency_key VALUES (?, ?)',
            (f'cr-art-{req_id}', json.dumps({'request_id': req_id, 'status': 'pending'})),
        )
    conn.commit()


def snapshot_counts(conn):
    tables = [
        'approval_request',
        'approval_task',
        'approval_decision',
        'approval_event',
        'webhook_delivery',
        'idempotency_key',
        'approval_policy',
        'approval_stage',
        'approver_rule',
        'callback_secret',
        'audit_action',
        'user_delegation',
    ]
    return {t: conn.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0] for t in tables}


class ClearRegistryAweTests(unittest.TestCase):
    def setUp(self):
        self.bash = find_bash()
        if not self.bash:
            self.skipTest('bash is not available')
        self.conn = sqlite3.connect(':memory:')
        self.conn.execute('PRAGMA foreign_keys = ON;')
        self.conn.executescript(AWE_SCHEMA)
        seed_sample_data(self.conn)

    def tearDown(self):
        self.conn.close()

    def run_script(self, *args, env_extra=None):
        with tempfile.TemporaryDirectory() as tmp:
            fake_psql = Path(tmp, 'psql')
            fake_psql.write_text(FAKE_PSQL, encoding='utf-8', newline='\n')
            fake_psql.chmod(0o755)
            args_file = Path(tmp, 'psql_args')
            sql_file = Path(tmp, 'psql_sql')
            env = dict(
                os.environ,
                PATH=tmp + os.pathsep + os.environ['PATH'],
                PSQL_ARGS=args_file.as_posix(),
                PSQL_SQL=sql_file.as_posix(),
            )
            if env_extra:
                env.update(env_extra)
            proc = subprocess.run(
                [self.bash, SCRIPT.as_posix(), *args],
                cwd=ROOT,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
            )
            psql_args = args_file.read_text(encoding='utf-8').splitlines() if args_file.exists() else None
            psql_sql = sql_file.read_text(encoding='utf-8') if sql_file.exists() else None
            return proc, psql_args, psql_sql

    def test_default_is_dry_run_and_deletes_nothing(self):
        before = snapshot_counts(self.conn)
        proc, psql_args, psql_sql = self.run_script('--registry-id', 'cropsown-registry')
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIsNotNone(psql_sql)
        self.assertIn('BEGIN READ ONLY;', psql_sql)
        self.assertIn('ROLLBACK;', psql_sql)
        self.assertNotIn('DELETE FROM', psql_sql)
        self.assertNotIn('UPDATE ', psql_sql)
        self.assertIn('registry_id=cropsown-registry', psql_args)
        self.assertIn("callback_secret_id = :'registry_id'", psql_sql)

        lines = execute_captured_sql(self.conn, psql_sql, 'cropsown-registry')
        self.assertIn('Mode: dry-run (no changes made)', lines)
        self.assertIn('Registry ID: cropsown-registry', lines)
        self.assertIn('Approval requests to delete: 2', lines)
        self.assertIn('Approval tasks to delete: 2', lines)
        self.assertIn('Approval decisions to delete: 1', lines)
        self.assertIn('Approval events to delete: 2', lines)
        self.assertIn('Webhook deliveries to delete: 2', lines)
        self.assertIn('Idempotency keys to delete: 2', lines)
        self.assertIn('Other registries requests (untouched): 3', lines)
        self.assertIn('Unscoped requests with NULL callback_secret_id (untouched): 1', lines)
        self.assertEqual(snapshot_counts(self.conn), before)

    def test_execute_deletes_only_target_registry_with_circular_fk(self):
        proc, psql_args, psql_sql = self.run_script(
            '--registry-id', 'cropsown-registry',
            '--execute',
            '--confirm', 'cropsown-registry',
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('-v', psql_args)
        self.assertIn('ON_ERROR_STOP=1', psql_args)
        self.assertIn('registry_id=cropsown-registry', psql_args)
        self.assertIn("callback_secret_id = :'registry_id'", psql_sql)
        self.assertNotIn("'cropsown-registry'", psql_sql)

        lines = execute_captured_sql(self.conn, psql_sql, 'cropsown-registry')
        self.assertIn('Deleted approval requests for cropsown-registry. Remaining: 0', lines)

        remaining_ids = [
            r[0] for r in self.conn.execute('SELECT id FROM approval_request ORDER BY id').fetchall()
        ]
        # Prefix-colliding registry, other registries, and NULL callback_secret_id stay intact.
        self.assertEqual(remaining_ids, ['req-crop2-1', 'req-farmer-1', 'req-live-1', 'req-null-1'])

        after = snapshot_counts(self.conn)
        self.assertEqual(after['approval_request'], 4)
        self.assertEqual(after['approval_task'], 4)
        self.assertEqual(after['approval_decision'], 4)
        self.assertEqual(after['approval_event'], 4)
        self.assertEqual(after['webhook_delivery'], 4)
        self.assertEqual(after['idempotency_key'], 4)

        # Shared config, secret, audit and delegation tables stay completely intact.
        self.assertEqual(after['approval_policy'], 4)
        self.assertEqual(after['approval_stage'], 4)
        self.assertEqual(after['approver_rule'], 2)
        self.assertEqual(after['callback_secret'], 4)
        self.assertEqual(after['audit_action'], 1)
        self.assertEqual(after['user_delegation'], 1)

        self.assertEqual(self.conn.execute('PRAGMA foreign_key_check').fetchall(), [])

    def test_execute_zero_matches_is_idempotent(self):
        before = snapshot_counts(self.conn)
        proc, _, psql_sql = self.run_script(
            '--registry-id', 'da-registry',
            '--execute',
            '--confirm', 'da-registry',
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        lines = execute_captured_sql(self.conn, psql_sql, 'da-registry')
        self.assertIn('Approval requests matched: 0', lines)
        self.assertIn('Deleted approval requests for da-registry. Remaining: 0', lines)
        self.assertEqual(snapshot_counts(self.conn), before)

    def test_execute_requires_matching_confirm_non_interactive(self):
        for bad_args in (
            ('--registry-id', 'cropsown-registry', '--execute'),
            ('--registry-id', 'cropsown-registry', '--execute', '--confirm', 'livestock-registry'),
            ('--registry-id', 'cropsown-registry', '--execute', '--confirm', 'cropsown-registry-2'),
        ):
            proc, psql_args, _ = self.run_script(*bad_args)
            self.assertEqual(proc.returncode, 2, bad_args)
            self.assertIsNone(psql_args, f'psql must not run for {bad_args}')

    def test_rejects_invalid_registry_id_and_database(self):
        for bad_id in ('', "crop' OR '1'='1", 'crop%', 'crop registry', '-crop'):
            proc, psql_args, _ = self.run_script('--registry-id', bad_id)
            self.assertEqual(proc.returncode, 2, bad_id)
            self.assertIsNone(psql_args, f'psql must not run for {bad_id!r}')
        proc, psql_args, _ = self.run_script('--registry-id', 'cropsown-registry', '--database', 'awe; DROP TABLE x')
        self.assertEqual(proc.returncode, 2)
        self.assertIsNone(psql_args)

    def test_rejects_conflicting_or_missing_flags(self):
        for bad_args in (
            (),
            ('--registry-id', 'cropsown-registry', '--dry-run', '--execute'),
            ('--registry-id', 'cropsown-registry', '--dry-run', '--confirm', 'cropsown-registry'),
            ('--registry-id', 'cropsown-registry', '--bogus'),
        ):
            proc, psql_args, _ = self.run_script(*bad_args)
            self.assertEqual(proc.returncode, 2, bad_args)
            self.assertIsNone(psql_args)

    def test_database_flag_and_env_override(self):
        proc, psql_args, _ = self.run_script('--registry-id', 'cropsown-registry', '--database', 'awe_staging')
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('awe_staging', psql_args)

        proc, psql_args, _ = self.run_script(
            '--registry-id', 'cropsown-registry',
            env_extra={'AWE_DATABASE': 'awe_custom'},
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('awe_custom', psql_args)

    def test_help_cites_official_awe_docs(self):
        proc, psql_args, _ = self.run_script('--help')
        self.assertEqual(proc.returncode, 0)
        self.assertIsNone(psql_args)
        self.assertIn('https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/api-reference', proc.stdout)
        self.assertIn('https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/technical-architecture', proc.stdout)
        self.assertIn('https://docs.openg2p.org/platform/platform-services/approval-workflow-engine/integration-with-registry', proc.stdout)


if __name__ == '__main__':
    unittest.main()
