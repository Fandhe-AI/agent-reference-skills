---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-crds
---

# Install the Apigee hybrid CRDs (v1.17)

Step 10 of the Apigee hybrid v1.17 installation: install the Apigee Custom Resource Definitions (CRDs) with `kubectl apply -k` from the Helm charts directory.

## Signature / Usage

From this step onwards, all commands should be run from the `$APIGEE_HELM_CHARTS_HOME` directory.

### Set the namespace (only if not the default `apigee`)

Edit `apigee-operator/etc/crds/default/kustomization.yaml` and change the namespace to match:

```yaml
namespace: APIGEE_NAMESPACE
```

For example:

```yaml
namespace: my-namespace
```

### Dry run

```bash
kubectl apply -k  apigee-operator/etc/crds/default/ \
  --server-side \
  --force-conflicts \
  --validate=false \
  --dry-run=server
```

### Install the CRDs

```bash
kubectl apply -k  apigee-operator/etc/crds/default/ \
  --server-side \
  --force-conflicts \
  --validate=false
```

### Validate the installation

```bash
kubectl get crds | grep apigee
```

Your output should look something like the following:

```text
apigeedatastores.apigee.cloud.google.com            2024-12-16T19:44:48Z
apigeedeployments.apigee.cloud.google.com           2024-12-16T19:44:49Z
apigeeenvironments.apigee.cloud.google.com          2024-12-16T19:44:50Z
apigeeissues.apigee.cloud.google.com                2024-12-16T19:44:52Z
apigeeorganizations.apigee.cloud.google.com         2024-12-16T19:44:53Z
apigeeredis.apigee.cloud.google.com                 2024-12-16T19:44:55Z
apigeerouteconfigs.apigee.cloud.google.com          2024-12-16T19:44:56Z
apigeeroutes.apigee.cloud.google.com                2024-12-16T19:44:56Z
apigeetelemetries.apigee.cloud.google.com           2024-12-16T19:44:58Z
apigeevalkeys.apigee.cloud.google.com               2024-12-16T19:44:59Z
cassandradatareplications.apigee.cloud.google.com   2024-12-16T19:45:00Z
secretrotations.apigee.cloud.google.com             2024-12-16T19:45:00Z
```

## Options / Props

| Flag | Meaning in the source's command |
|---|---|
| `-k apigee-operator/etc/crds/default/` | Kustomize directory containing the Apigee CRDs |
| `--server-side` | Required; do not omit |
| `--force-conflicts` | Used in both the dry run and the install |
| `--validate=false` | Used in both the dry run and the install |
| `--dry-run=server` | Dry run only; check the installation before installing |

## Notes

- Applies to Apigee hybrid v1.17. "This is the only supported method for installing Apigee CRDs. Do not use `kubectl apply` without `-k`, do not omit `--server-side`."
- "This step requires elevated cluster permissions." CRDs are cluster-scoped; try the steps in a disposable cluster first.
- `--force-conflicts` and `--validate=false` turn off conflict and validation checks; keep them exactly as the source writes them.
- You may see warnings about deprecated terms; this will not impact the installation of the Apigee hybrid CRDs.
- The sample output timestamps (2024-12-16) are copied from the source.
- Next step: install Apigee hybrid using Helm charts (official: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-crds (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-cert-manager.md](./install-cert-manager.md)
- [install-create-namespace.md](./install-create-namespace.md)
- Install with Helm charts (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
