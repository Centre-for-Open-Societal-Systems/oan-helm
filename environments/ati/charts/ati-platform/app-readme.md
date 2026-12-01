# ATI platform

Platform glue for ATI's `oan-cluster`: Services for the PostgreSQL and Garage VMs, the HAProxy proxy in front of them,
the Commons names the OpenG2P charts expect, the private-ECR pull-secret refresher, the web entry (Istio Gateway +
Traefik Ingress for `*.<baseDomain>`) and the Roles commons-services needs in the registry namespaces.

**Release `ati-platform`, namespace `infra`.** Values: `environments/ati/values/domain.yaml` followed by
`environments/ati/values/ati-platform.yaml` in the `suresh2692/oan-helm` repository, branch `ati-onprem`. The chart's
own defaults install nothing useful.

- **Upgrade** keeps the release's current values: picking a newer chart version works as is.
- Do **not** uninstall and reinstall: every object is kept on uninstall, and a new install can't take them over from
  here. Use `environments/ati/install/ati-platform.sh` (it adopts them).
- A value changed here is not in git: copy it back to the values file, or the next scripted install reverts it.
