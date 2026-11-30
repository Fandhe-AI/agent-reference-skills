---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/customizing-features
---

# Customizing Kf features through the KfSystem resource (Kf 2.11)

Cluster-wide Kf behavior is customized by patching the `kfsystem` custom resource: Build retention, the Istio sidecar on Build pods, Build pod resource limits, a CA certificate for self-signed service brokers, and CPU minimums and ratios. The source warns: proceed with caution, and test before using any customizations in production.

## Signature / Usage

### Build retention

Sets the number of Kf Builds kept before garbage collection (this example sets 1; change the value as needed).

Adapted (not in the official docs): valid JSON in `-p` (double-quoted keys and strings inside a single-quoted string).

```bash
kubectl patch \
kfsystem kfsystem \
--type='json' \
-p='[{"op": "replace", "path": "/spec/kf/config/buildRetentionCount", "value": 1}]'
```

### Enable or disable the Istio sidecar for Build pods

Set `true` to disable the sidecar, `false` to enable it.

Adapted (not in the official docs): valid JSON in `-p`.

```bash
kubectl patch \
kfsystem kfsystem \
--type='json' \
-p='[{"op": "replace", "path": "/spec/kf/config/buildDisableIstioSidecar", "value": true}]'
```

### Build pod resource limits

Increase the default pod resource size for very large builds; the units are `Mi` or `Gi`.

Adapted (not in the official docs): valid JSON in `-p`.

```bash
kubectl patch \
kfsystem kfsystem \
--type='json' \
-p='[{"op": "replace", "path": "/spec/kf/config/buildPodResources", "value": {"limits": {"memory": "234Mi"}}}]'
```

### Self-signed certificates for service brokers

For TLS (`https` instead of `http`) with self-signed certificates on the service broker URL, the Kf controller requires the CA certificate. Create an immutable Kubernetes secret in the `kf` namespace and point `kfsystem.spec.kf.config.secrets.controllerCACerts.name` at it. Use the default secret name `cacerts` or customize it; replace `/path/to/cert/certs.pem` with your certificate path.

```bash
kubectl create secret generic cacerts -nkf --from-file /path/to/cert/certs.pem
```

Adapted (not in the official docs): valid JSON in `-p`.

```bash
kubectl patch -nkf secret cacerts \
  --type='json' \
  -p='[{"op":"add","path":"/immutable","value":true}]'
```

This redeploys the controller pod with the certificates mounted as a volume.

Adapted (not in the official docs): valid JSON in `-p`; the patch adds the child member `/spec/kf/config/secrets/controllerCACerts` instead of adding `/spec/kf/config/secrets`, so the existing secrets are kept.

```bash
kubectl patch \
  kfsystem kfsystem \
  --type='json' \
  -p='[{"op":"add","path":"/spec/kf/config/secrets/controllerCACerts","value":{"name":"cacerts"}}]'
```

### CPU minimums and ratios

`appCPUMin` sets a minimum amount of CPU per application, even if the developer specified less.

Adapted (not in the official docs): valid JSON in `-p`.

```bash
kubectl patch \
    kfsystem kfsystem \
    --type='json' \
    -p='[{"op":"add","path":"/spec/kf/config/appCPUMin","value":"200m"}]'
```

`appCPUPerGBOfRAM` sets a default amount of CPU for each app per GB of RAM requested.

Adapted (not in the official docs): valid JSON in `-p`.

```bash
kubectl patch \
    kfsystem kfsystem \
    --type='json' \
    -p='[{"op":"add","path":"/spec/kf/config/appCPUPerGBOfRAM","value":"250m"}]'
```

## Options / Props

| Property under `/spec/kf/config/` | Description |
|---|---|
| `buildRetentionCount` | Number of Kf Builds kept before garbage collection. |
| `buildDisableIstioSidecar` | `true` disables the Istio sidecar on Build pods; `false` enables it. |
| `buildPodResources` | Build pod resource limits, in `Mi` or `Gi`. |
| `secrets.controllerCACerts.name` | Name of the secret with the CA certificate for self-signed service broker TLS. |
| `appCPUMin` | Minimum CPU per application, in CPU units (typically millicpus, `m`). |
| `appCPUPerGBOfRAM` | Default CPU per GB of RAM requested, in CPU units. |

## Notes

- Corrected from the official docs: every `kubectl patch` above is written in the source as `-p="[{'op': ..., 'path': ..., 'value': ...}]"` (for example `'value': {'limits': {'memory': '234Mi'}}`), with single-quoted JSON keys and strings, which is not valid JSON.
- `buildPodResources` applies only to built-in Tasks (normal for a `kf push` build). For V2 buildpack builds the limit is set on two steps (and one step for V3 buildpacks or Dockerfiles), so the required Pod size is double the limit; for example a 1Gi memory limit requires 2Gi.
- Setting `appCPUMin` too low may cause initial liveness checks to fail, because many application runtimes are CPU intensive while initializing.
- Choosing `appCPUPerGBOfRAM`: use the ratio of CPU to RAM of the cluster's nodes to maximize utilization, or 1 CPU to 4 GB of RAM, which typically works well for I/O or memory bound web applications.
- Corrected from the official docs: the source adds the CA certificate with `{'op':'add','path':'/spec/kf/config/secrets','value':{'controllerCACerts':{'name':'cacerts'}}}`. A JSON Patch `add` replaces a member that already exists, so this replaces the whole `secrets` value set at install time (`secrets.workloadidentity` on GKE, `secrets.build` outside Google Cloud) with `controllerCACerts` only. The example adds the child path `/spec/kf/config/secrets/controllerCACerts` instead, which keeps the other secrets (checked offline with kubectl v1.33.9, `kubectl patch -f ... --local`).
- If `spec.kf.config.secrets` does not exist yet, the child-path `add` fails with "add operation does not apply: doc is missing path" and the resource is left unchanged (kubectl v1.33.9). In that case use a JSON merge patch, which creates the missing members and keeps the others: `kubectl patch kfsystem kfsystem --type='merge' -p='{"spec":{"kf":{"config":{"secrets":{"controllerCACerts":{"name":"cacerts"}}}}}}'` (`kubectl patch --help`: patch types "one of [json merge strategic]"; "Strategic merge patch is not supported for custom resources.").
- The other patches on this page target the setting itself (`buildRetentionCount`, `buildDisableIstioSidecar`, `buildPodResources`, `appCPUMin`, `appCPUPerGBOfRAM`), not a parent object; `buildPodResources` is replaced as a whole with the given `limits`.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/customizing-features (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [compute-isolation.md](./compute-isolation.md)
- [deploying-cloud-sb.md](./deploying-cloud-sb.md)
- [../kf-overview-install/install-kf-and-dependencies.md](../kf-overview-install/install-kf-and-dependencies.md)
