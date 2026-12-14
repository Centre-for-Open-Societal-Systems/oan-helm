# Registry refactor candidates and central chart ownership

The current candidate prepares central chart `1.0.0-dev.16`. Crop and Livestock use
the unchanged published OpenG2P registry dependency `1.2.2-rc.557`, matching their
extension image bases. Other existing chart dependencies remain unchanged.
Earlier published packages are retained byte-for-byte. This branch does not
upgrade New Dev or staging and does not replace a Helm owner.

No chart fails closed at a promotion gate any more; `scripts/validate.py`
keeps the mechanism (`BLOCKED_REGISTRIES`) for the next refactor candidate.

Farmer left the gate behind: New Dev is a development environment that is
rebuilt from an empty database when the schema or seed changes
(`fresh-install` in the farmer-registry Jenkins job), so its chart renders and
installs like any other and carries `oan.org/promotion-ready: 'true'`. Crop
Sown followed once its refactor (native Farmer dependency through the signed
DCI lookup and AWE routing) was proven end to end on the developer stack: its
chart renders and installs, and its Farmer lookup settings are plain
environment values described in its README ("Farmer lookup"). The Kafka/WebSub
update receiver was retired when the registries reduced to a lookup-only
Farmer check. Livestock, whose refactor took the same native path, follows.

Registry repositories own domain models, schemas, registered services/widgets,
metadata, translations, templates, native import mappings, thin images and
their existing guarded CI. Editable Helm source belongs here. Consumers use a
specific central archive, SHA-256 and platform pin, with no local-chart fallback.
Normal image updates retain the approved chart package and record image digests.

## Independent dashboard releases

`addons/registry-dashboards/` contains the preserved Farmer, Crop and Livestock
dashboard-release charts, now version `0.1.2`. Existing chart/release names,
selectors, Services, IAM/Secret references and auth contracts are retained.
They remain independent releases; moving source does not adopt their resources
into the core registry release. Each existing registry pipeline can consume its
exact archive from the same central repository.

Dashboard application/API source remains in the six existing OAN repositories.
Humans retain `Dashboard Viewer`; service accounts use `charts:read`. The addon
checks use synthetic values, compare source and packaged resource identities,
selectors/images/Secret references and exercise two namespaces without Kubernetes.
Live login, chart data, release ownership and preservation still require their
own evidence. Registry CI retains delivery ownership and existing ECR names.

## Shared Master Data prerequisite

The complete original Crop lookup catalog (`g2p_attributes.sql` and
`g2p_attribute_values.sql`) is preserved in the
[Crop repository at commit `4ed8a1f`](https://github.com/Centre-for-Open-Societal-Systems/cropsown-regsitry/tree/4ed8a1f3cffe7d51acc8252d1eb0f9e009742607/cropsown-extension/src/openg2p_registry_cropsown_extension/meta_data/lookup-data). It is an administration input, not a registry SQL seed or
an automatically executed chart hook. Existing Master Data values are unchanged.
Migrate missing values through supported Master Data administration, preserving
codes and relationships. Do not recreate legacy lookup tables inside a registry
or read Master Data's database directly from a registry extension.

## Connectors

Removing vendored connector source/build steps from a registry must not stop,
replace, re-own or rewind its existing external connector. Preserve deployed
images, subscriptions/checkpoints, source signatures and native ingestion/event
contracts. The advertised upstream connector source URLs returned 404 during
analysis, and live Rancher ownership access was unavailable. Independent
connector source/artifact/operational ownership remains a promotion prerequisite;
do not replace it with an assumed image or claim a live handoff from source cleanup.
