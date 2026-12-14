-- Partner Management DB migration: 1.0.2 schema and partner ids -> the current Partner Management (chart 1.0.0-dev.69).
-- The DDL below was verified against the live schemas (pg_dump -s of partner_management on openg2p_qa, 1.0.2, and
-- openg2p_dev, current): it is exactly the difference between them, and neither schema has foreign keys.
--
-- Run by scripts/ci/deliver_staging_commons.sh against database `partner_management`, once, before the chart upgrade,
-- after a pg_dump backup. All of it is one transaction: it applies completely or not at all. Re-running it is a no-op.
--
-- Partner ids: 1.0.2 let partner ids be free text; the current Partner Management requires PARTNER_<UPPER_SNAKE>. Each
-- legacy partner is RENAMED in place (partners, keys, requests, policies), not copied, so nothing is left behind.
--   * Two legacy ids that normalise to the same PARTNER_ id abort the migration (never merged silently).
--   * A legacy id whose PARTNER_ twin already exists is merged into the twin only if they share a key id (kid), which
--     proves they are the same partner; otherwise the migration aborts for a manual decision.
--   * pm_audit_events is append-only history and keeps the ids as they were when each event happened.
-- Registries and other services that stored a legacy partner id must be moved to the PARTNER_ id separately.

SET lock_timeout = '30s';
SET statement_timeout = '10min';

BEGIN;

SELECT pg_advisory_xact_lock(hashtext('partner_management_migration'));

CREATE TABLE IF NOT EXISTS public.pm_schema_migrations (
    version character varying(64) PRIMARY KEY,
    applied_at timestamp without time zone NOT NULL DEFAULT (now() AT TIME ZONE 'utc')
);

CREATE TABLE IF NOT EXISTS public.pm_partner_policies (
    partner_id character varying(255) NOT NULL,
    data_controller character varying(255),
    use_case character varying(255),
    version integer NOT NULL,
    status character varying(20) NOT NULL,
    allowed_data_scopes jsonb NOT NULL,
    allowed_purposes jsonb NOT NULL,
    allowed_subject_id_types jsonb NOT NULL,
    allowed_signing_algs jsonb NOT NULL,
    max_validity_duration character varying(32),
    fetch_type character varying(20) NOT NULL,
    max_fetch_frequency character varying(32),
    data_life character varying(32),
    allow_partner_consents boolean NOT NULL,
    request_id character varying(64) NOT NULL,
    effective_from timestamp without time zone,
    created_by character varying(255),
    approved_by character varying(255),
    id character varying NOT NULL,
    created_at timestamp without time zone NOT NULL,
    updated_at timestamp without time zone
);

-- The migration runs as postgres, but the app runs as partner_management_user and alters its own tables at startup
-- (ALTER TABLE ... ADD COLUMN IF NOT EXISTS): a table left owned by postgres crash-loops every Partner Management pod
-- with "must be owner of table".
ALTER TABLE public.pm_partner_policies OWNER TO partner_management_user;
ALTER TABLE public.pm_schema_migrations OWNER TO partner_management_user;

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conname = 'pm_partner_policies_pkey'
          AND conrelid = 'public.pm_partner_policies'::regclass
    ) THEN
        ALTER TABLE ONLY public.pm_partner_policies
            ADD CONSTRAINT pm_partner_policies_pkey PRIMARY KEY (id);
    END IF;
END $$;

CREATE INDEX IF NOT EXISTS ix_pm_partner_policies_data_controller ON public.pm_partner_policies USING btree (data_controller);
CREATE INDEX IF NOT EXISTS ix_pm_partner_policies_partner_id ON public.pm_partner_policies USING btree (partner_id);
CREATE INDEX IF NOT EXISTS ix_pm_partner_policies_request_id ON public.pm_partner_policies USING btree (request_id);
CREATE INDEX IF NOT EXISTS ix_pm_partner_policies_status ON public.pm_partner_policies USING btree (status);
CREATE INDEX IF NOT EXISTS ix_pm_partner_policies_use_case ON public.pm_partner_policies USING btree (use_case);

ALTER TABLE public.pm_partner_requests
    ADD COLUMN IF NOT EXISTS warnings jsonb DEFAULT '[]'::jsonb,
    ADD COLUMN IF NOT EXISTS revoke_policies jsonb DEFAULT '[]'::jsonb,
    ADD COLUMN IF NOT EXISTS keys_from_jwks_url boolean NOT NULL DEFAULT false,
    ADD COLUMN IF NOT EXISTS proposed_policies jsonb NOT NULL DEFAULT '[]'::jsonb;

ALTER TABLE public.pm_partners
    ADD COLUMN IF NOT EXISTS keys_from_jwks_url boolean NOT NULL DEFAULT false;

DO $$
DECLARE
    legacy record;
    clash text;
    moved integer := 0;
    merged integer := 0;
    dropped integer;
BEGIN
    -- A blank partner id cannot become PARTNER_<...>. One without keys is a leftover of a half-made request (nothing
    -- can authenticate as it) and is dropped with its requests; one with keys needs a human.
    IF EXISTS (SELECT 1 FROM public.pm_partner_keys WHERE trim(partner_id) = '') THEN
        RAISE EXCEPTION 'a partner with a blank partner_id has keys; fix it by hand first';
    END IF;
    DELETE FROM public.pm_partner_requests WHERE trim(partner_id) = '';
    DELETE FROM public.pm_partner_policies WHERE trim(partner_id) = '';
    DELETE FROM public.pm_partners WHERE trim(partner_id) = '';
    GET DIAGNOSTICS dropped = ROW_COUNT;
    IF dropped > 0 THEN
        RAISE NOTICE 'dropped % keyless partner(s) with a blank partner_id', dropped;
    END IF;

    SELECT string_agg(DISTINCT target, ', ') INTO clash FROM (
        SELECT 'PARTNER_' || upper(regexp_replace(trim(partner_id), '[^A-Za-z0-9_]+', '_', 'g')) AS target,
               count(*) OVER (PARTITION BY 'PARTNER_' || upper(regexp_replace(trim(partner_id), '[^A-Za-z0-9_]+', '_', 'g'))) AS n
        FROM public.pm_partners
        WHERE partner_id NOT LIKE 'PARTNER\_%' ESCAPE '\'
    ) c WHERE n > 1;
    IF clash IS NOT NULL THEN
        RAISE EXCEPTION 'several legacy partners normalise to the same id (%); resolve them by hand, they are not merged automatically', clash;
    END IF;

    FOR legacy IN
        SELECT partner_id AS old_id,
               'PARTNER_' || upper(regexp_replace(trim(partner_id), '[^A-Za-z0-9_]+', '_', 'g')) AS new_id
        FROM public.pm_partners
        WHERE partner_id NOT LIKE 'PARTNER\_%' ESCAPE '\'
        ORDER BY created_at
    LOOP
        IF NOT EXISTS (SELECT 1 FROM public.pm_partners WHERE partner_id = legacy.new_id) THEN
            UPDATE public.pm_partners SET partner_id = legacy.new_id WHERE partner_id = legacy.old_id;
            moved := moved + 1;
        ELSE
            IF NOT EXISTS (
                SELECT 1 FROM public.pm_partner_keys o
                JOIN public.pm_partner_keys n ON n.kid = o.kid AND n.partner_id = legacy.new_id
                WHERE o.partner_id = legacy.old_id
            ) THEN
                RAISE EXCEPTION 'partner "%" and % both exist and share no key id, so they cannot be shown to be the same partner; decide by hand', legacy.old_id, legacy.new_id;
            END IF;
            -- keys the twin does not have yet move over; the rest are duplicates of the twin's keys
            UPDATE public.pm_partner_keys o SET partner_id = legacy.new_id
            WHERE o.partner_id = legacy.old_id
              AND NOT EXISTS (SELECT 1 FROM public.pm_partner_keys n WHERE n.partner_id = legacy.new_id AND n.kid = o.kid);
            DELETE FROM public.pm_partner_keys WHERE partner_id = legacy.old_id;
            DELETE FROM public.pm_partners WHERE partner_id = legacy.old_id;
            merged := merged + 1;
        END IF;
        UPDATE public.pm_partner_keys SET partner_id = legacy.new_id WHERE partner_id = legacy.old_id;
        UPDATE public.pm_partner_requests SET partner_id = legacy.new_id WHERE partner_id = legacy.old_id;
        UPDATE public.pm_partner_policies SET partner_id = legacy.new_id WHERE partner_id = legacy.old_id;
    END LOOP;

    RAISE NOTICE 'partner ids: % renamed, % merged into an existing PARTNER_ twin', moved, merged;

    IF EXISTS (SELECT 1 FROM public.pm_partners WHERE partner_id NOT LIKE 'PARTNER\_%' ESCAPE '\') THEN
        RAISE EXCEPTION 'verification failed: partners without the PARTNER_ prefix remain';
    END IF;
    IF EXISTS (SELECT 1 FROM public.pm_partner_keys k WHERE NOT EXISTS (SELECT 1 FROM public.pm_partners p WHERE p.partner_id = k.partner_id)) THEN
        RAISE EXCEPTION 'verification failed: partner keys without a partner remain';
    END IF;
END $$;

INSERT INTO public.pm_schema_migrations (version) VALUES ('2026-12-pm-1.0.2-to-dev.69') ON CONFLICT DO NOTHING;

COMMIT;
