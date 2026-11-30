---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade
---

# Install the hybrid 1.17.5 runtime (upgrade)

This page applies to Apigee hybrid v1.17 (Helm-managed). It covers the Helm upgrade of each hybrid chart to 1.17.5, after the preparation steps in [upgrade.md](./upgrade.md). Run the commands from your `APIGEE_HELM_CHARTS_HOME` directory (the new directory with the 1.17.5 charts and your carried-over files, set in upgrade.md). The upgrade assumes the same namespace and service accounts; reflect any configuration changes in your overrides file before installing the charts.

## Signature / Usage

Upgrade in this order: operator, datastore, telemetry, redis, valkey, ingress manager, organization, environments (one at a time), environment groups (one at a time).

### Operator / controller

Dry run:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE \
  --dry-run=server \
  --hide-secret
```

Upgrade the chart:

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
kubectl -n APIGEE_NAMESPACE get deploy apigee-controller-manager
```

### Datastore, telemetry, redis

```bash
helm upgrade datastore apigee-datastore/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
helm upgrade telemetry apigee-telemetry/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
helm upgrade redis apigee-redis/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

### Valkey

```bash
helm upgrade valkey apigee-valkey/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
kubectl -n APIGEE_NAMESPACE wait apigeevalkey/default \
  --for=jsonpath='{.status.state}'=running \
  --timeout=10m
```

### Ingress manager, organization, environment, environment group

```bash
helm upgrade ingress-manager apigee-ingress-manager/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
helm upgrade ORG_NAME apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  -f OVERRIDES_FILE
```

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --set env=ENV_NAME \
  -f OVERRIDES_FILE
```

```bash
helm upgrade ENV_GROUP_RELEASE_NAME apigee-virtualhost/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --set envgroup=ENV_GROUP_NAME \
  -f OVERRIDES_FILE
```

### Verify that the runtime uses Valkey

```bash
kubectl -n APIGEE_NAMESPACE get apigeeorg \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.valkeyRef}{"\n"}{end}'
```

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-runtime \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.initContainers[*].name}{"\n"}{end}'
```

```bash
kubectl -n APIGEE_NAMESPACE logs deployment/apigee-controller-manager -c manager | grep "cannot be used yet"
```

### Check the ApigeeRoute state

```bash
kubectl -n APIGEE_NAMESPACE get arc
```

```bash
kubectl -n APIGEE_NAMESPACE get ar
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `OVERRIDES_FILE` | Your new overrides file for v1.17.5. |
| `ENV_RELEASE_NAME` | Helm release name that tracks installs and upgrades of the `apigee-env` chart; unique among the Helm release names. Usually the same as `ENV_NAME`; if an environment and an environment group share a name, use different names such as `dev-env-release` and `dev-envgroup-release`. |
| `ENV_NAME` | Name of the environment you are upgrading. |
| `ENV_GROUP_RELEASE_NAME` | Name with which you previously installed the `apigee-virtualhost` chart, usually `ENV_GROUP_NAME`; must be unique within the `apigee` namespace (for example `prod-envgroup` when an environment is also named `prod`). |
| `ORG_NAME` | Release name of the `apigee-org` chart. |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Caution from the source: "Do not create new environments during the upgrade process."
- Before executing any Helm upgrade or install command, use the Helm dry-run feature by adding `--dry-run` at the end of the command (with `helm upgrade`, add `--hide-secret` as well, as in the operator example above). The source shows a `--dry-run=server` variant of every command above; only the operator variant is reproduced here. Verification commands with sample output for the datastore, telemetry, redis, valkey, ingress manager, organization and environment steps are in the source.
- The operator upgrade step requires elevated cluster permissions.
- Do not upgrade the organization until the `ApigeeValkey` resource `default` state is `running` (`kubectl -n APIGEE_NAMESPACE get apigeevalkey default`).
- If the organization or environment upgrade fails with `Forbidden: state: releasing`, the existing components are still releasing. Wait for the current update to finish and retry (`kubectl get org -n APIGEE_NAMESPACE`, `kubectl get env -n APIGEE_NAMESPACE`).
- Upgrade one environment at a time (`--set env=ENV_NAME`) and one environment group at a time (`--set envgroup=ENV_GROUP_NAME`); repeat for each environment group in the overrides file. Installing the virtual hosts creates an `ApigeeRouteConfig` (ARC), which creates an `ApigeeRoute` (AR) once the Apigee watcher pulls environment group details from the control plane; check that the AR state is `running`.
- After the organization and environments are upgraded (every environment `running` in `kubectl -n APIGEE_NAMESPACE get apigeeenv`), the Apigee operator moves the runtime to the `apigee-valkey-envoy-default` service and the runtime pods of each environment restart. Each runtime pod must list the init container `apigee-valkey-envoy-readiness`; `apigee-redis-envoy-readiness` means the pod still uses `ApigeeRedis`: wait for the restart and run the command again. If pods do not change, make sure the `ApigeeValkey` resource is running and `ao.args.valkeyBackend` is not `false`; the operator log has the text `cannot be used yet, using redisRef` when it is not running.
- To test the upgrade, call a proxy against the new installation (see Part 3, Step 2: Deploy an API proxy in the Apigee hybrid 1.17 installation guide).
- Distance: Apigee proxy deployment itself is covered by `gcp-apigee`.

## Related

- [upgrade.md](./upgrade.md)
- [upgrade-rollback.md](./upgrade-rollback.md)
