---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade
---

# Upgrade Apigee hybrid to version 1.17.9: preparation

This page applies to Apigee hybrid v1.17 (Helm-managed installations). The procedure covers upgrading from Apigee hybrid 1.16.x to 1.17.9 and from earlier 1.17.x releases to 1.17.9. Use the same procedure for minor upgrades (1.16 to 1.17) and patch upgrades (1.17.0 to 1.17.9). If you run hybrid 1.15 or older, upgrade to 1.16 first. This page holds the preparation steps; the runtime install steps are in [upgrade-install-runtime.md](./upgrade-install-runtime.md) and the rollback steps in [upgrade-rollback.md](./upgrade-rollback.md).

## Signature / Usage

### Check the ApigeeRedis version before the move to Valkey

```bash
kubectl -n APIGEE_NAMESPACE get apigeeredis default \
  -o jsonpath='{.metadata.labels.apigee\.cloud\.google\.com/hybrid-version}'
```

### Copy the `redis` overrides to a `valkey` block

```yaml
redis:
  auth:
    password: "PASSWORD"
  replicaCount: 2
valkey:
  auth:
    password: "PASSWORD"
  replicaCount: 2
```

### Pull the Apigee Helm charts

Make the backup copy of your 1.16 `APIGEE_HELM_CHARTS_HOME` directory listed in Notes first. Then pull the 1.17.9 charts into a new, empty directory (`NEW_CHARTS_DIR`, a path outside the 1.16 directory, for example a sibling directory), not into the 1.16 directory: each `helm pull ... --untar` unpacks its chart into a directory named after the chart (`apigee-operator/`, `apigee-datastore/` and so on) in the current directory, and the 1.16 directory already holds chart directories with these names. The source's rollback step pulls the earlier charts the same way ("In a new directory, pull the version 1.17.3 charts"). `mkdir` without `-p` stops if `NEW_CHARTS_DIR` already exists. Before you continue, check that the `version` in each chart's `Chart.yaml` is `1.17.9`.

Adapted (not in the official docs): the pulls run in a new, empty directory (`mkdir` and `cd`, as in the source's rollback step) instead of the 1.16 charts directory. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
mkdir NEW_CHARTS_DIR
cd NEW_CHARTS_DIR
export CHART_REPO=oci://us-docker.pkg.dev/apigee-release/apigee-hybrid-helm-charts
export CHART_VERSION=1.17.9
helm pull "${CHART_REPO}/apigee-operator" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-datastore" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-env" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-ingress-manager" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-org" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-redis" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-valkey" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-telemetry" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-virtualhost" --version "${CHART_VERSION}" --untar
```

### Carry over your files to the new charts directory

Copy these files from the 1.16 directory to the same relative paths in `NEW_CHARTS_DIR`. The overrides refer to some of them with paths relative to a chart directory, and the following steps and the runtime upgrade use the chart directories with relative paths:

| File | Location in the 1.16 `APIGEE_HELM_CHARTS_HOME` directory |
|------|------------------------------------------------------------|
| Overrides file | `overrides.yaml` in the directory itself (see install-create-overrides.md in the `apigee-hybrid-install-overrides` category) |
| TLS certificate and key files (`.crt`, `.key`, `.pem`) | `apigee-virtualhost/` (the `certs/` directory that install-create-tls-certificates.md in the `apigee-hybrid-install-config` category creates) |
| Service account key files, or credential configuration files with Workload Identity Federation | The chart directories listed for each file in install-create-overrides.md |
| Any other file that your overrides refer to with a path relative to a chart directory | The same chart directory |

Then, in `NEW_CHARTS_DIR`, set `APIGEE_HELM_CHARTS_HOME` to the new directory and run the following steps and upgrade-install-runtime.md from it. Keep the 1.16 directory unchanged for a rollback (upgrade-rollback.md).

Adapted (not in the official docs): the source's `export APIGEE_HELM_CHARTS_HOME=$PWD` from "Back up your hybrid installation", run here in `NEW_CHARTS_DIR`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export APIGEE_HELM_CHARTS_HOME="${PWD}"
echo "${APIGEE_HELM_CHARTS_HOME}"
```

### Custom Apigee namespace for the CRDs

Edit `apigee-operator/etc/crds/default/kustomization.yaml` only if the Apigee namespace is not `apigee`:

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization

namespace: APIGEE_NAMESPACE
```

### Install the updated Apigee CRDs

Dry run first, then apply (requires elevated cluster permissions; run from your `APIGEE_HELM_CHARTS_HOME` directory):

```bash
kubectl apply -k  apigee-operator/etc/crds/default/ --server-side --force-conflicts --validate=false --dry-run=server
```

```bash
kubectl apply -k  apigee-operator/etc/crds/default/ \
  --server-side \
  --force-conflicts \
  --validate=false
```

```bash
kubectl get crds | grep apigee
```

### Set the `apigee-ca` certificate `rotationPolicy` to `Never` (before upgrading cert-manager to 1.18 or 1.19)

```bash
kubectl get certificate apigee-ca -n cert-manager -o yaml
```

```bash
kubectl patch Certificate \
  --dry-run=server \
  -n cert-manager \
  --type=json \
  -p='[{"op": "replace", "path": "/spec/privateKey/rotationPolicy", "value": "Never"}]' \
  -o=yaml \
  apigee-ca
```

```bash
kubectl patch Certificate \
  -n cert-manager \
  --type=json \
  -p='[{"op": "replace", "path": "/spec/privateKey/rotationPolicy", "value": "Never"}]' \
  -o=yaml \
  apigee-ca
```

```bash
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.19.2/cert-manager.yaml
```

## Options / Props

### Changes from Apigee hybrid v1.16

| Feature | Description |
|---------|-------------|
| Model Context Protocol (MCP) support | Managed MCP endpoints let agentic AI applications use your APIs as tools; hybrid routes, authorizes and secures the tool calls. |
| Root CA certificate rotation | Rotate the root CA certificate that anchors TLS trust between runtime components, without downtime, in phases. |
| TLS 1.3 support | Configure on the ingress gateway. |
| Forward proxy support for AI policies | Outbound calls of AI policies such as Model Armor and semantic caching can go through an HTTP forward proxy. |
| Semantic cache PSC endpoint support | Semantic caching policies can reach their backing services over a Private Service Connect endpoint. |

### Prerequisites

| Item | Requirement |
|------|-------------|
| Starting version | Hybrid older than v1.16 must upgrade to 1.16 first. |
| Helm | 3.17.0 or later for 1.17 (supported-versions table); the prerequisites text says v3.14.2+ (see Notes). |
| kubectl | A supported version for your Kubernetes platform version. |
| cert-manager | A supported version; upgrade it in the cert-manager step if needed. |

### Valkey migration across 1.17 patch releases

Versions 1.17.3, 1.17.4, and 1.17.6 replace the `ApigeeRedis` resource with the new `ApigeeValkey` resource in three steps. Install these patch releases in order. Before you upgrade to 1.17.4, confirm that the cluster runs version 1.17.3 or later, or version 1.16.13 or a later 1.16 version (if not, upgrade all charts to 1.17.3, or to 1.16.13, first).

| Version | Runtime backend | Notes |
|---------|-----------------|-------|
| 1.17.3 | `ApigeeRedis` | Adds the `ApigeeValkey` CRD, the `apigee-valkey` chart, the `valkey` properties and `ao.args.valkeyBackend` (`false` by default; leave it `false`). |
| 1.17.4 | `ApigeeValkey` | `ao.args.valkeyBackend` is `true` by default; the `apigee-valkey` chart is installed during the upgrade. |
| 1.17.5 | `ApigeeValkey` | No further change; `ApigeeRedis` is still installed. |
| 1.17.6 | `ApigeeValkey` | Removes `ApigeeRedis`. Upgrade to 1.17.6 or later before upgrading to 1.18. |

### Supported platforms and versions (supported hybrid versions)

| Platform | 1.15 | 1.16 | 1.17 |
|----------|------|------|------|
| GKE on Google Cloud | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x |
| Google Distributed Cloud (software only) on VMware | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| Google Distributed Cloud (software only) on bare metal | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| EKS | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x |
| AKS | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.34.x 1.35.x 1.36.x 1.37.x |
| OpenShift | 4.16 4.17 4.18 4.19 4.20 4.21 4.22 | 4.16 4.18 4.19 4.20 4.21 4.22 | 4.20 4.21 4.22 |
| Rancher Kubernetes Engine (RKE) | v1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x |
| Cloud Service Mesh | 1.22.x | 1.22.x | 1.22.x |
| JDK | JDK 11 | JDK 11 | JDK 17 |
| cert-manager | 1.16.x 1.17.x 1.20.x 1.21.x | 1.16.x 1.17.x 1.18.x 1.19.x 1.20.x 1.21.x | 1.17.x 1.18.x 1.19.x 1.20.x 1.21.x |
| Cassandra | 4.0 | 4.0 | 4.0 |
| Kubernetes | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x |
| kubectl | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x | 1.33.x 1.34.x 1.35.x 1.36.x 1.37.x |
| Helm | 3.14.2 through 3.x.x | 3.17.0 through 3.x.x | 3.17.0 through 3.x.x |
| Secret Store CSI driver | 1.4.6+ | 1.4.6+ | 1.4.6+ |
| Vault | 1.17.2 | 1.17.2 | 1.19.0+ |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Upgrading to hybrid 1.17 may require downtime. When the Apigee controller is upgraded to 1.17.9 all Apigee deployments undergo a rolling restart. To minimize downtime in production, run at least two clusters, divert all production traffic to one cluster, take the cluster to upgrade offline, upgrade it, and repeat for each cluster.
- Apigee recommends upgrading all clusters as soon as possible after the first one. There is no time limit, but until all clusters are upgraded, Cassandra backup and restore cannot work with mixed versions (a backup from hybrid 1.16 cannot restore a hybrid 1.17 instance).
- Management plane changes do not need to be fully suspended during an upgrade.
- Back up before upgrading: keep a copy of your 1.16 Helm charts directory (`APIGEE_HELM_CHARTS_HOME`), back up Cassandra (see Cassandra backup and recovery in the v1.17 docs), and keep the TLS `.crt`, `.key` and `.pem` files in `apigee-virtualhost/` (of the 1.16 directory; copy them to the new charts directory as described in "Carry over your files to the new charts directory"). The source also shows the Linux / macOS / Windows environment variable and `tar` commands for the Helm charts backup.
- Moving the runtime to `ApigeeValkey` resets the rate-limit counters to zero; while the runtime pods restart, old and new pods keep separate counters and the runtime can allow more requests than a rate limit permits. Plan the upgrade for low traffic.
- Keep the `apigee-redis` chart installed and keep upgrading it; do not uninstall it. The runtime uses `ApigeeRedis` if `ApigeeValkey` is not running, and a rollback needs it.
- The 1.17.3 or later (or 1.16.13 or later when upgrading from 1.16) check is also made by the `apigee-operator` chart, also with `--dry-run=server`; the error starts with `ApigeeRedis default in namespace`. Do not set the `disableMandatoryPreviousHybridVersionCheckForValkey` property, which skips the check.
- Do not copy the `redis.image` properties to `valkey`; the `apigee-valkey` chart uses the new `apigee-valkey` image. If you copy images to a private registry, also copy `gcr.io/apigee-release/hybrid/apigee-valkey` with the same tag. If `redis.auth.secret` is set, set `valkey.auth.secret` to the same Kubernetes secret; if `redis.auth.secretProviderClass` (Vault) is set, set `valkey.auth.secretProviderClass` to the same value and rewrite the `apigee-redis` Vault role with `vault write`, adding the service accounts `apigee-valkey-default` and `apigee-valkey-envoy-default` to `bound_service_account_names` (the command replaces the whole list). The `PASSWORD` values are placeholders.
- The CRD install is the only supported method: do not use `kubectl apply` without `-k`, and do not omit `--server-side`. It needs elevated cluster permissions. The source also shows the sample `kubectl get crds` output.
- Check node labels: by default data pods are scheduled on nodes labeled `cloud.google.com/gke-nodepool=apigee-data` and runtime pods on `cloud.google.com/gke-nodepool=apigee-runtime`; see configure-dedicated-nodes.md.
- cert-manager: this procedure is optional if you use cert-manager 1.16.3 or higher. In cert-manager 1.18 the default of `Certificate.Spec.PrivateKey.rotationPolicy` changed from `Never` to `Always`, which can cause a traffic issue on upgraded installations (not on fresh 1.17 installs). Before upgrading cert-manager to 1.18 or 1.19, set `rotationPolicy` to `Never` on the `apigee-ca` certificate (only in the primary region for multi-region deployments; skip secondary regions if they have no `apigee-ca` certificate), or keep cert-manager at 1.17.x or lower. Perform these steps before upgrading cert-manager; otherwise you may trigger a certificate rotation. Replace `cert-manager` with your namespace if you use a custom cert-manager namespace.
- The `kubectl apply -f` of the cert-manager manifest downloads and installs cert-manager v1.19.2 from a GitHub release URL; inspect the manifest before applying it. See Known Issue 465834046 for cert-manager 1.18 and later.
- Table footnotes: Apigee hybrid is tested on OpenShift with the Kubernetes version bundled with each OCP version; OpenShift 4.19, 4.20, 4.21 and 4.22 support is available with hybrid 1.15.2 and newer (1.15 column); the footnotes also name 1.14.4 and newer; Vault is not certified on Google Distributed Cloud for VMware; Cloud Service Mesh is installed automatically with hybrid 1.9 and newer; hybrid installations are not currently supported on Autopilot clusters. The official EOL dates for hybrid 1.14 and older have been reached: regular monthly patches are no longer available and those releases are no longer officially supported except for customers with explicit and official exceptions; other customers must upgrade. The source also lists the unsupported 1.6 to 1.14 columns, and the cert-manager recommendations per hybrid version.
- Valkey capacity (from the source's caution): the `apigee-valkey` chart adds 2 Valkey pods (`valkey.replicaCount`) that run beside the 2 `ApigeeRedis` pods, by default on the `apigee-runtime` node pool, each requesting 500m CPU and 6Gi of memory (1 CPU and 12Gi in total). Check for room before you install the chart: without it, a Valkey pod stays `Pending`, the `ApigeeValkey` resource stays `releasing`, and Helm reports no error. `valkey.resources.requests.memory` lowers the memory request. The default of `valkey.auth.password` is public: set your own password or a Kubernetes secret in `valkey.auth.secret`.
- JWKS certificate verification (breaking in 1.17.6, also in 1.16.15, 1.15.12 and 1.14.11): `VerifyJWT`, `VerifyJWS` and `GenerateJWT` now verify the certificate and hostname when they fetch a JWKS from `uri` / `uriRef`. A self-signed or private-CA certificate, or a hostname mismatch, makes the policy fail (for `VerifyJWT`, `steps.jwt.InvalidKeyConfiguration`, HTTP 401). Before you upgrade, serve the JWKS with a publicly trusted certificate, or fetch it with a `ServiceCallout` policy that has `<SSLInfo>` with `<Enforce>true</Enforce>` and a `<TrustStore>` that holds your CA certificate (the release note gives the caching pattern). The temporary flag `conf_feature-flags_jwt.utils.use.trustAll.certs.reattempt` (`true` under `runtime.cwcAppend`) restores the old behavior, with this warning from the source: "Setting `conf_feature-flags_jwt.utils.use.trustAll.certs.reattempt` to `true` disables certificate and hostname verification for every JWKS fetch whose first attempt fails, for any reason, and reopens the vulnerability. Use it only until your JWKS endpoint presents a trusted certificate or your proxies use the `ServiceCallout` pattern."
- Known issue 594238478 (1.17.7 only, fixed in 1.17.8): `JavaCallout` policies that make outbound HTTPS calls with `HttpsURLConnection` or `SSLSocket` fail with `AccessControlException`. The workaround is to stay on 1.17.6 or use a `ServiceCallout` policy.
- 1.17.8 also adds `valkey.crdCheck.enabled` (default `true`; the `apigee-valkey` chart checks that the `ApigeeValkey` CRD is installed) and moves the Java runtime of the `apigee-runtime`, `apigee-mart-server`, `apigee-synchronizer` and `apigee-mint-task-scheduler` images from Eclipse Temurin 17 JRE to Temurin 21 JRE; this matters for custom `JavaCallout` policies. The compatibility table above still lists "JDK 17" for 1.17.
- 1.17.9 (release notes, 2026-12-23): Message Processor outbound TLS 1.3 connections to targets and syslog servers offer post-quantum key exchange (`X25519MLKEM768`) by default and fall back to classical TLS when a target rejects or doesn't respond to it. To disable it for a Message Processor, set `conf_http_HTTPClient.outbound.tls.pqc.enabled` to `false` under `runtime.cwcAppend` in `overrides.yaml` and upgrade the `apigee-env` chart; `conf_http_HTTPClient.tls.pqc.fallback.ttl.seconds` (default `3600`, same place) sets how long a target that fell back stays on classical TLS. To opt out one target endpoint, set the target connection property `allow.pqc.key.exchange` to `false`; the `actualTargetTlsKeyExchange` flow variable reports the negotiated key exchange. HTTP/2 target connections time out after 10 seconds if the TLS handshake doesn't complete and `connect.timeout.millis` is greater than `10000` or set to `0`.
- 1.17.9 changes HTTP and HTTPS health checks of load-balanced targets to use the runtime HTTP client instead of OkHttp, with the same DNS resolution, address filtering, TLS and proxy handling as runtime traffic. From the release notes: "Health checks no longer follow redirects. Unless `SuccessResponse` explicitly lists `301` or `302`, Apigee evaluates a `301` or `302` response as `200` instead of following the redirect." Health checks send `Apigee-HealthCheck/1.0` as the default `User-Agent` when none is configured, and check HTTP/2 targets over HTTP/2. To revert to the previous client, set `conf_message-processor-communication_HealthMonitor.useRuntimeHttpClient` to `false` under `runtime.cwcAppend` and upgrade the `apigee-env` chart, which restarts the runtime pods.
- 1.17.9 fixes: debug masking no longer logs unmasked request URIs or raw XML / JSON parser exception messages; Java components no longer drop intermediate CA certificates from `tls.crt` (Cassandra mTLS and CA rotation with a bring-your-own subordinate CA); Redis and Valkey Envoy proxies no longer reject store certificates in the `CREATE_NEW_LEAF` rotation phase (upgrading `apigee-operator` restarts the Redis and Valkey store pods and their Envoy pods once); `XSLTransform` on streaming-enabled proxies runs inside the Java security sandbox; and an XML parser hash-collision denial of service. The release also has CVE fixes for container images (see the release notes).
- Source inconsistency: the upgrade page says "Version 1.17.6 removes `ApigeeRedis`", while the 1.17.7, 1.17.8 and 1.17.9 release notes say that the `ApigeeRedis` resource and `apigee-redis` chart "remain installed and aren't removed" in those versions and that a rollback needs the chart (https://docs.cloud.google.com/apigee/docs/hybrid/release-notes). The "Valkey migration across 1.17 patch releases" table is kept as the upgrade page writes it: keep the `apigee-redis` chart installed and keep upgrading it.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/release-notes (retrieved 2026-12-26)
- Source: https://docs.cloud.google.com/apigee/docs/release/known-issues (retrieved 2026-12-26)
- Source inconsistency: the page says "Apigee hybrid v1.17 supports cert-manager releases 1.16 through 1.19", while the table lists 1.17.x, 1.18.x, 1.19.x, 1.20.x and 1.21.x for 1.17.
- Source inconsistency: the prerequisites say "Helm version v3.14.2+", while the table lists "3.17.0 through 3.x.x" for 1.17; the Options row shows both.
- Adapted from the official docs: the source defines `APIGEE_HELM_CHARTS_HOME` as "the directory in your file system where you have installed the Helm charts" in "Back up your hybrid installation", does not say where to run the 1.17.9 pulls, and says "From this step onwards, all commands should be run under the chart repo root directory". The 1.16 directory already holds chart directories with the names that `helm pull --untar` unpacks into, so this page pulls the 1.17.9 charts into a new, empty directory, as the source's rollback step does for the 1.17.3 charts ("In a new directory, pull the version 1.17.3 charts"), carries over the overrides, TLS and service account files, and sets `APIGEE_HELM_CHARTS_HOME` to the new directory. The file locations come from the source's backup step (TLS files in `apigee-virtualhost/`) and from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides (retrieved 2026-11-30; `overrides.yaml` in `$APIGEE_HELM_CHARTS_HOME`, key files in the chart directories).
- Distance: GKE and Google Distributed Cloud (software only) clusters are covered by `gcp-gke`; cert-manager and Vault are third-party tools; Cloud Service Mesh and MCP in Apigee proxies are outside this page (`gcp-apigee` holds MCP and AI policies).

## Related

- [upgrade-install-runtime.md](./upgrade-install-runtime.md)
- [upgrade-rollback.md](./upgrade-rollback.md)
- [configure-dedicated-nodes.md](./configure-dedicated-nodes.md)
- [security-patching.md](./security-patching.md)
