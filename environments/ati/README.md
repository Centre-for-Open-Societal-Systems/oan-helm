# ATI on-prem environment (`oan-cluster`)

OAN's registries and Commons on ATI's own infrastructure: a Rancher-managed RKE2 cluster on Harvester, with PostgreSQL
and object storage on separate VMs. Built to match `environments/staging` (same charts, same pinned versions) with the
ATI-specific differences kept here.

**Rules for this environment**

- Everything in Kubernetes is a **plain Helm release with a pinned chart version** (`helm upgrade --install`), visible in
  Rancher → Installed Apps. No controller (RKE2 `HelmChart`, Fleet, Argo) owns a release, so nothing changes unless
  someone runs the install again with a new version or values.
- **No secret in git.** Secrets are created on the cluster or the VMs from files kept outside git, and are never printed.
- VM packages are pinned (`apt-mark hold`), so unattended upgrades can't restart a database or object store.
- VM hostnames are set with `hosts/set-hostname.sh`, which stops cloud-init from resetting them at boot.

## Status (2026-11-30)

| Component | State | Where |
|---|---|---|
| PostgreSQL 16 primary + streaming replica (VMs .204 / .203), PgBouncer, role check | **done** | [DB-SETUP.md](DB-SETUP.md), [hosts/pg/](hosts/pg/) |
| Database path in the cluster: `infra` Services → VMs, HAProxy `db-proxy` (5432 RW / 5433 RO / 6432 pool) | **done** | [manifests/infra-db.yaml](manifests/infra-db.yaml), [manifests/db-proxy.yaml](manifests/db-proxy.yaml) |
| Private ECR pulls: CronJob refreshes `ecr-creds` in farmer, crop, live, da-registry | **done** | [ECR-PULL.md](ECR-PULL.md), [manifests/ecr-creds-refresh.yaml](manifests/ecr-creds-refresh.yaml) |
| Istio 1.31.4, ingress gateway only (NodePort 30080 / 30443 / 30521) | **done** | [ISTIO.md](ISTIO.md), [install/istio.sh](install/istio.sh), [values/istio/](values/istio/) |
| Garage object store on 4 VMs (.199–.202), replacing MinIO | steps 1–5 done: 4-node cluster, 3 copies, **1.9 TB usable**, 9 buckets + 2 keys; step 6 (Kubernetes side) next | [GARAGE.md](GARAGE.md) |
| Commons (`openg2p-commons-base` 2.3.4 + `commons-services`), then the farmer registry | next | [STAGING-TO-ATI-CONFIG.md](STAGING-TO-ATI-CONFIG.md): every staging release, database, object-store, hostname and secret, and what ATI must change |

The three files in `manifests/` were applied with `kubectl apply` (nothing reconciles them). They can be packaged into a
small chart and adopted with `helm install --take-ownership` without restarting anything.

## Address map (10.1.165.0/24)

| Address | Host | Role |
|---|---|---|
| .107, .112, .113 | oan-cluster-master-* | RKE2 control plane + etcd (8 vCPU / 12 GB). `kubectl`/`helm` run on .113 |
| .105, .108, .109, .110, .111 | oan-cluster-worker-* | RKE2 workers (32 vCPU / 64 GB, ~28.5 GB disk each) |
| .204 | registry-db-pri | PostgreSQL 16 primary, PgBouncer :6432, role check :8008 |
| .203 | registry-db-rep | PostgreSQL 16 hot standby, role check :8008 |
| .199, .200, .201, .202 | garage-1 … garage-4 | Garage object store cluster (4 vCPU / 16 GB, 60 GiB meta + 1.41 TiB data each), see [GARAGE.md](GARAGE.md) |
| .208 | oan-sandbox-01 | admin / jump host on the same network |

## Cluster facts

| | |
|---|---|
| Kubernetes | RKE2 v1.35.10 (Rancher-provisioned on Harvester), Calico, containerd 2.2 |
| Storage | StorageClass `harvester` only (default) |
| Ingress | Istio gateway (this environment). RKE2's Traefik is installed but unused; its CRDs include the Kubernetes Gateway API, so use `gateways.networking.istio.io` with kubectl |
| Not installed | cert-manager, Prometheus operator |
| App namespaces | commons, farmer, crop, live, da-registry (created by ATI); infra, db-proxy, istio-system (this environment) |
