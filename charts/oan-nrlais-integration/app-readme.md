# OAN NRLAIS Integration

OpenAgriNet (OAN) NRLAIS land service from
[oan-land-api-integration](https://github.com/Centre-for-Open-Societal-Systems/oan-land-api-integration): looks up
the Farmer Registry's land records in NRLAIS and sends the results to the registry's Partner API. Operator UI/API,
Celery workers and beat, its own Redis and PostgreSQL, and an optional Istio route.

Credentials come from the Secret `oan-land-api-integration` (created by the delivery, completed by an
administrator). The release keeps its own ECR pull secret.
See the [chart README](https://github.com/Centre-for-Open-Societal-Systems/oan-helm/tree/main/charts/oan-nrlais-integration).
