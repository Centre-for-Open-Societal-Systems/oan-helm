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
| Service | **NodePort, on every node** (externalTrafficPolicy Cluster): **30080** → 80 → container 8080 (HTTP), 30443 → 443 → 8443 (HTTPS, unused for now), 30521 → 15021 (health `/healthz/ready`) |
| Mesh settings (from OpenG2P's `operator.yaml`) | access logs to stdout, `pathNormalization: MERGE_SLASHES`, proxy idle timeout off, `holdApplicationUntilProxyStarts` |
| Left out vs OpenG2P / openg2p-test | tracing (no backend); gateway port 5432 (PostgreSQL is outside the cluster); the `istio-envoyfilter` SPDY filter (only needed when Rancher itself is served through this Istio) |

**OpenG2P Gateway objects listen on port 8080** (e.g. openg2p-test's `test/internal`, `commons/commons-keycloak`), so the
Service maps 80 → 8080, as in openg2p-test. A Gateway server on 8443 would serve HTTPS behind NodePort 30443.

## Verified

| Check | Result |
|---|---|
| `helm list -n istio-system` (plain Helm, 12:34 UTC) | `istio-base`, `istiod`, `istio-ingressgateway`: revision 1, `deployed`, chart 1.31.4; 15 Istio CRDs; no `HelmChart` objects left in kube-system |
| Pods | istiod on jzr2k; gateways on vzv98 and w65wj; all ready; gateway image injected as `proxyv2:1.31.4` |
| No sidecar injection | no namespace labelled `istio-injection` or `istio.io/rev` |
| Health `:30521/healthz/ready` | 200 on all 8 nodes (5 workers + 3 masters) |
| Routing (temporary Gateway + VirtualService `istio-smoke-test.invalid` → `db-proxy/haproxy-metrics:8404/healthz`, deleted afterwards) | **200** through `:30080` on all 5 workers; unknown host **404**; request in the gateway access log |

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
| Where outside traffic enters: an ATI reverse proxy / load balancer → `<worker>:30080` (as nginx-rp-01 → :30080 on openg2p-test), or a Harvester LoadBalancer IP | ATI network decision |
| Where HTTPS ends (ATI proxy with ATI's certificate, or a wildcard certificate on the gateway via :30443) | ATI's domain + certificate |
| The Gateway object for ATI's domain (openg2p-test's `test/internal` equivalent), which every chart's `gateway:` values point at | the domain |
| Traefik (RKE2's default ingress) is still installed and unused by OpenG2P. Keep or disable (`rke2-traefik` in the cluster config) | your call; no conflict today |
