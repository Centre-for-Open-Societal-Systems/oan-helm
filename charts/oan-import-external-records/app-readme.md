# OAN Import External Records

OpenAgriNet (OAN) Imported Records application from
[oan-import-external-records](https://github.com/Centre-for-Open-Societal-Systems/oan-import-external-records):
Odoo 17 with modules to review imported farmer records (8028 and NMIS), turn them into farmer drafts, approve them
and send them to the Gen 2 Farmer Registry. One Odoo Deployment with its filestore and its own PostgreSQL; sending
to the registry is off until it is turned on in Settings.

Passwords come from the Secret `oan-import-external-records` (created by the delivery).
The release keeps its own ECR pull secret.
See the [chart README](https://github.com/Centre-for-Open-Societal-Systems/oan-helm/tree/main/charts/oan-import-external-records).
