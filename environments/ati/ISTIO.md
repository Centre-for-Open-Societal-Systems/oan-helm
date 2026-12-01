# oan-cluster: Istio (minimal: ingress gateway only)

**Done 2026-11-30.** Istio **1.31.4** as three **plain Helm releases** (`helm upgrade --install`, pinned version), run by
[`install/istio.sh`](install/istio.sh) with the values in [`values/istio/`](values/istio/). Nothing reconciles or
upgrades them: they change only when that script (or Rancher → Installed Apps → Upgrade) is run. It is only the
cluster's **front door** for the OpenG2P/OAN charts, which publish their web addresses as Istio Gateway +
VirtualService objects. No sidecars, no mesh, no tracing.

> History: first installed the same day through RKE2's Helm controller (`HelmChart` objects in kube-system). That
> controller would re-apply its own copy of the values, so it was removed (deleting each HelmChart uninstalled its
> release) and the three releases were installed again with plain Helm. Istio carried no traffic yet; the 15 CRDs were
> kept by the chart (`helm.sh/resource-policy: keep`) and taken back by the new `istio-base` release.

| Piece | Value |
|---|---|
| Version | 1.31.4 (Nov 6 2026): latest 1.31 patch, no known CVEs, supports Kubernetes 1.35; **supported until ~Mar 2027**: move to 1.32.x before then |
| Charts | `base`, `istiod`, `gateway` from `https://blob.istio.io/istio-release/charts` (Istio's repo moved; the old `istio-release.storage.googleapis.com` stops at 1.30.8) |
| How installed | `helm upgrade --install` of `istio-base` (chart `base`), `istiod`, `istio-ingressgateway` (chart `gateway`) into `istio-system`, each `--wait`, from `helm` v3.22.1 on the control-plane node 10.1.165.113 (`/usr/local/bin/helm`, checksum-verified). Values are read from `environments/ati/values/istio/*.yaml` (on stdin), so they never drift from the files here. Rancher lists the releases under Installed Apps (choose **All Namespaces** or `istio-system`: the default "Only User Namespaces" filter hides `*-system` namespaces) |
| istiod | 1 pod (`docker.io/istio/pilot:1.31.4`), 100m / 512Mi, no autoscaler. One pod means no PodDisruptionBudget, so it never blocks a node drain; the gateways keep serving while it restarts |
| Gateway | Deployment + Service `istio-system/istio-ingressgateway`, labels `app=istio-ingressgateway`, **`istio=ingressgateway`** (what OpenG2P Gateways select). 2 pods (`proxyv2:1.31.4`), spread over workers, PDB maxUnavailable 1, 100m / 128Mi, memory limit 1 Gi, no CPU limit |
| Service | **ClusterIP only** (since 2026-12-01, release revision 2): **80** → container 8080 (HTTP), 15021 (health `/healthz/ready`). Not reachable from outside the cluster: ATI's Traefik is the front door and forwards to port 80. Until 2026-12-01 it was NodePort 30080 / 30443 / 30521 (the openg2p-test layout, for an outside proxy) |
| Mesh settings (from OpenG2P's `operator.yaml`) | access logs to stdout, `pathNormalization: MERGE_SLASHES`, proxy idle timeout off, `holdApplicationUntilProxyStarts` |
| Left out vs OpenG2P / openg2p-test | tracing (no backend); gateway port 5432 (PostgreSQL is outside the cluster); the `istio-envoyfilter` SPDY filter (only needed when Rancher itself is served through this Istio) |

**OpenG2P Gateway objects listen on port 8080** (e.g. openg2p-test's `test/internal`, `commons/commons-keycloak`), so the
Service maps 80 → 8080, as in openg2p-test. Envoy opens 8080 only once a Gateway object exists, so with no Gateway
port 80 refuses connections; that is expected.

## What Istio is used for here, and what not

Istio is used **only as the HTTP router between ATI's Traefik and the apps** (north-south traffic):

```
user / phone → DNS *.oan.ati.gov.et → Traefik (LoadBalancer 10.1.165.53, HTTPS ends, ATI's certificate)
             → istio-ingressgateway:80 (ClusterIP) → app Service chosen by hostname/path
```

It is there because the OpenG2P and OAN charts publish their web routes only as Istio `Gateway` / `VirtualService`
objects (commons-base creates Keycloak's unconditionally; the registry charts have no Ingress templates).

**Not used:** no service mesh. No sidecar injection (no namespace is labelled `istio-injection` / `istio.io/rev`), no
mTLS (`PeerAuthentication`), no `AuthorizationPolicy` / `RequestAuthentication`, no `DestinationRule` / `EnvoyFilter`,
no tracing, no egress gateway. Service-to-service (east-west) traffic is plain Kubernetes Services (Calico /
kube-proxy) and never passes through Istio. istiod only configures the gateway pods. The `istio` / `istio-remote`
GatewayClasses under Gateway.Networking are created by istiod automatically and are unused.

## Verified

| Check | Result |
|---|---|
| `helm list -n istio-system` (plain Helm, 12:34 UTC) | `istio-base`, `istiod`, `istio-ingressgateway`: revision 1, `deployed`, chart 1.31.4; 15 Istio CRDs; no `HelmChart` objects left in kube-system |
| Pods | istiod on jzr2k; gateways on vzv98 and w65wj; all ready; gateway image injected as `proxyv2:1.31.4` |
| No sidecar injection | no namespace labelled `istio-injection` or `istio.io/rev` |
| Health `:30521/healthz/ready` | 200 on all 8 nodes (5 workers + 3 masters) |
| Routing (temporary Gateway + VirtualService `istio-smoke-test.invalid` → `db-proxy/haproxy-metrics:8404/healthz`, deleted afterwards) | **200** through `:30080` on all 5 workers; unknown host **404**; request in the gateway access log |
| **2026-12-01: switched to ClusterIP** (`install/istio.sh istio-ingressgateway`, server dry run first; revision 2, gateway pods not restarted) | Service `ClusterIP` 15021/80; ports 30080 / 30443 / 30521 closed on all 8 nodes; via the ClusterIP: health 200, same smoke test **200**, unknown host **404**; smoke objects deleted, no Gateway/VirtualService left |

## Operating it

`kubectl` / `helm` run on a control-plane node (e.g. 10.1.165.113): `sudo /var/lib/rancher/rke2/bin/kubectl --kubeconfig /etc/rancher/rke2/rke2.yaml …`, `sudo helm --kubeconfig /etc/rancher/rke2/rke2.yaml …` (helm v3.22.1).

- **Use full resource names.** Traefik's CRDs include the Kubernetes Gateway API, so `kubectl get gateway` means
  `gateways.gateway.networking.k8s.io`, **not** Istio's. Use `gateways.networking.istio.io` and
  `virtualservices.networking.istio.io`.
- **Change a setting / upgrade:** edit `values/istio/<release>.yaml` (or `VERSION` in `install/istio.sh`) and run
  `install/istio.sh`. Upgrade order: base → istiod → gateway, one minor version at a time (Istio supports the control
  plane one minor ahead of the gateways, not behind). Rancher's Upgrade button also works, but then copy the change
  into `values/istio/` so the next scripted run doesn't undo it.
- **Gateway logs:** `kubectl -n istio-system logs -l app=istio-ingressgateway --tail=100`.
- **Never** label an app namespace `istio-injection=enabled`: that turns sidecars on for every pod in it.

## Open

| Item | Needs |
|---|---|
| Front door (agreed with ATI 2026-12-01): RKE2's Traefik, IngressClass `traefik`, Service `kube-system/rke2-traefik` LoadBalancer **10.1.165.53**. We add one Ingress (class `traefik`, host `*.oan.ati.gov.et`, namespace `istio-system`) → `istio-ingressgateway:80`, in the `ati-platform` chart | ATI: certificate for **`*.oan.ati.gov.et`** (from a **public** CA: pods call the public names and only trust public CAs; a `*.ati.gov.et` wildcard does not cover a second label), confirm 10.1.165.53 is fixed |
| The Istio Gateway for `*.oan.ati.gov.et` on 8080 (openg2p-test's `test/internal` equivalent), which every chart's `gateway:` values point at | in `ati-platform`, with the Ingress |
| DNS: `*.oan.ati.gov.et` → 10.1.165.53 in ATI's internal DNS (also used by the nodes, so pods resolve it), public DNS if phones/users outside need access | ATI |
| Traefik's settings (ATI's cluster config): entrypoint read timeout (Traefik 3 default 60 s, too short for large uploads), body size, forwarded headers | check with ATI |
