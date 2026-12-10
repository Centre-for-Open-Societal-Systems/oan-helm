-- Idempotent migration for Partner Management DB (1.0.2 -> new Partner Management).
-- Observed from schema diff between openg2p_qa (1.0.2) and openg2p_dev (new).
-- Run against database `partner_management` as `postgres` (or `partner_management_user`):
--   psql -U postgres -d partner_management -f scripts/migrate-partner-management-db.sql

BEGIN;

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

ALTER TABLE public.pm_partner_policies OWNER TO partner_management_user;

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

-- Copy every legacy partner whose partner_id does not yet start with PARTNER_
-- into its PARTNER_<UPPER> equivalent (along with its active/existing keys).
INSERT INTO public.pm_partners (
    partner_id, name, org_name, description, jwks_url, status,
    created_by, approved_by, id, created_at, updated_at, keys_from_jwks_url
)
SELECT
    'PARTNER_' || upper(regexp_replace(trim(p.partner_id), '[^A-Za-z0-9_]+', '_', 'g')) AS new_partner_id,
    p.name,
    p.org_name,
    p.description,
    p.jwks_url,
    p.status,
    p.created_by,
    p.approved_by,
    gen_random_uuid()::text,
    p.created_at,
    p.updated_at,
    p.keys_from_jwks_url
FROM public.pm_partners p
WHERE trim(p.partner_id) <> ''
  AND p.partner_id NOT LIKE 'PARTNER\_%' ESCAPE '\'
  AND NOT EXISTS (
      SELECT 1 FROM public.pm_partners existing
      WHERE existing.partner_id = 'PARTNER_' || upper(regexp_replace(trim(p.partner_id), '[^A-Za-z0-9_]+', '_', 'g'))
  );

INSERT INTO public.pm_partner_keys (
    partner_id, kid, algorithm, public_key, key_fingerprint, status,
    not_before, not_after, id, created_at, updated_at
)
SELECT
    'PARTNER_' || upper(regexp_replace(trim(k.partner_id), '[^A-Za-z0-9_]+', '_', 'g')) AS new_partner_id,
    k.kid,
    k.algorithm,
    k.public_key,
    k.key_fingerprint,
    k.status,
    k.not_before,
    k.not_after,
    gen_random_uuid()::text,
    k.created_at,
    k.updated_at
FROM public.pm_partner_keys k
WHERE trim(k.partner_id) <> ''
  AND k.partner_id NOT LIKE 'PARTNER\_%' ESCAPE '\'
  AND EXISTS (
      SELECT 1 FROM public.pm_partners np
      WHERE np.partner_id = 'PARTNER_' || upper(regexp_replace(trim(k.partner_id), '[^A-Za-z0-9_]+', '_', 'g'))
  )
  AND NOT EXISTS (
      SELECT 1 FROM public.pm_partner_keys ek
      WHERE ek.partner_id = 'PARTNER_' || upper(regexp_replace(trim(k.partner_id), '[^A-Za-z0-9_]+', '_', 'g'))
        AND ek.kid = k.kid
  );

COMMIT;
