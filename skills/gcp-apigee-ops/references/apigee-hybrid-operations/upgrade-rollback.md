---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade
---

# Roll back an Apigee hybrid 1.17 upgrade

This page applies to Apigee hybrid v1.17 (Helm-managed). To roll back, use the older chart version to undo the upgrade in reverse order: start with `apigee-virtualhost`, work back to `apigee-operator`, and then revert the CRDs. A separate procedure rolls version 1.17.4 back to 1.17.3 after the runtime moved to `ApigeeValkey`.

## Signature / Usage

### Roll back to the previous version (1.16.x charts)

The following commands assume you are using the charts from the previous version (v1.16.x), as the source says. Run them from a directory that holds the 1.16 charts (for example your 1.16 charts directory, which upgrade.md leaves unchanged by pulling the 1.17.5 charts into a new directory, or the backup copy of it from upgrade.md, restored into a separate directory), not from the directory with the 1.17.5 charts, because the chart paths (`apigee-virtualhost/` and so on) and the CRD path are relative.

Revert the charts in this order: `apigee-virtualhost` (each environment group), `apigee-env` (each environment), `apigee-org`, `apigee-ingress-manager`, `apigee-redis`, `apigee-telemetry`, `apigee-datastore`, `apigee-operator`.

```bash
helm upgrade ENV_GROUP_RELEASE_NAME apigee-virtualhost/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set envgroup=ENV_GROUP_NAME \
  -f 1.16_OVERRIDES_FILE
```

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env=ENV_NAME \
  -f 1.16_OVERRIDES_FILE
```

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f 1.16_OVERRIDES_FILE
```

When rolling back to version 1.16, remove the conversion webhook from the `apigeedatastores`, `apigeeredis` and `apigeevalkeys` CRDs before reverting the CRDs:

```bash
kubectl patch crd apigeedatastores.apigee.cloud.google.com --type=merge \
  -p '{"spec":{"conversion":{"strategy":"None","webhook":null}}}'
kubectl patch crd apigeeredis.apigee.cloud.google.com --type=merge \
  -p '{"spec":{"conversion":{"strategy":"None","webhook":null}}}'
kubectl patch crd apigeevalkeys.apigee.cloud.google.com --type=merge \
  -p '{"spec":{"conversion":{"strategy":"None","webhook":null}}}'
```

Revert the CRDs by reinstalling the older CRDs:

```bash
kubectl apply -k apigee-operator/etc/crds/default/ \
  --server-side \
  --force-conflicts \
  --validate=false
```

### Roll back version 1.17.4 to version 1.17.3

Make sure the `ApigeeRedis` resource is running (the state must be `running`):

```bash
kubectl -n APIGEE_NAMESPACE get apigeeredis default
```

In a new directory, pull the version 1.17.3 charts. `PREVIOUS_CHARTS_DIR` is a new, empty directory at a path outside the directory with your current charts; `mkdir` without `-p` stops if it already exists:

Adapted (not in the official docs): `mkdir` without `-p`, so that the pulls do not unpack into an existing directory. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
mkdir PREVIOUS_CHARTS_DIR
cd PREVIOUS_CHARTS_DIR
export CHART_REPO=oci://us-docker.pkg.dev/apigee-release/apigee-hybrid-helm-charts
export CHART_VERSION=1.17.3
helm pull "${CHART_REPO}/apigee-operator" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-datastore" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-env" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-ingress-manager" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-org" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-redis" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-telemetry" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-virtualhost" --version "${CHART_VERSION}" --untar
```

Before you revert any chart, copy these files from the directory with your current charts to the same relative paths in `PREVIOUS_CHARTS_DIR`, as in "Carry over your files to the new charts directory" in upgrade.md. The overrides refer to some of them with paths relative to a chart directory:

| File | Location in the directory with your current charts |
|------|-----------------------------------------------------|
| Overrides file (`PREVIOUS_OVERRIDES_FILE`) | The overrides file that you used for version 1.17.3; this is not necessarily the current overrides file, which can already contain changes for a later version such as the `valkey` block |
| TLS certificate and key files (`.crt`, `.key`, `.pem`) | `apigee-virtualhost/` (the `certs/` directory that install-create-tls-certificates.md in the `apigee-hybrid-install-config` category creates) |
| Service account key files, or credential configuration files with Workload Identity Federation | The chart directories listed for each file in install-create-overrides.md in the `apigee-hybrid-install-overrides` category |
| Any other file that your overrides refer to with a path relative to a chart directory | The same chart directory |

Revert the organization (after reverting each environment group and each environment the same way):

```bash
helm upgrade ORG_NAME apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f PREVIOUS_OVERRIDES_FILE
```

Verify that the runtime uses `ApigeeRedis`:

```bash
kubectl -n APIGEE_NAMESPACE get pods -l app=apigee-runtime \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.initContainers[*].name}{"\n"}{end}'
```

Uninstall the `apigee-valkey` chart, then revert the other charts (`apigee-ingress-manager`, `apigee-redis`, `apigee-telemetry`, `apigee-datastore`, `apigee-operator`) and the CRDs:

```bash
helm uninstall valkey --namespace APIGEE_NAMESPACE
```

## Options / Props

| Item | Description |
|------|-------------|
| `PREVIOUS_CHARTS_DIR` | A new, empty directory for the version 1.17.3 charts, outside the directory with your current charts; copy your overrides, TLS and service account files into it and run the following commands from it. |
| `PREVIOUS_OVERRIDES_FILE` | The overrides file that you used for version 1.17.3. |
| `1.16_OVERRIDES_FILE` | The overrides file of the previous version (1.16.x). |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Caution from the source: "Don't use the `helm rollback` command to roll back version 1.17.4 to an earlier version. The `valkey` release has no earlier revision, and you uninstall it only after all runtime pods use `ApigeeRedis` again." For other rollbacks, if you know the last release version, you can use `helm rollback` instead of the `helm upgrade` commands.
- Skipping the conversion webhook removal makes the CRD step fail with `spec.conversion.strategy: Required value`; the 1.17 CRDs add a conversion webhook to these CRDs and the 1.16 CRDs do not have one. The three `kubectl patch crd` commands change cluster-scoped resources.
- The commands of the omitted charts (`apigee-org`, `apigee-ingress-manager`, `apigee-redis`, `apigee-telemetry`, `apigee-datastore`) use the same `helm upgrade ... --install --namespace APIGEE_NAMESPACE --atomic -f 1.16_OVERRIDES_FILE` form as the operator command; the source shows each one.
- Moving the runtime back to `ApigeeRedis` resets the rate-limit counters to zero; while the runtime pods restart, old and new pods keep separate counters.
- 1.17.4 to 1.17.3: if the `ApigeeRedis` state is not `running`, do not continue and contact Google Cloud Customer Care. If your Apigee namespace is not `apigee`, edit `apigee-operator/etc/crds/default/kustomization.yaml` and replace the `namespace` value. Order: revert each environment group, each environment and the organization first; after the organization is reverted it no longer names the `ApigeeValkey` resource, the operator moves the runtime back to `ApigeeRedis` and the runtime pods restart. Each runtime pod must list the init container `apigee-redis-envoy-readiness`; wait until all pods restarted before continuing. Version 1.17.3 runs the operator with `ao.args.valkeyBackend` set to `false`.
- `helm uninstall valkey` removes the Valkey release; run it only after every runtime pod uses `ApigeeRedis` again. Try rollbacks in a disposable cluster first.
- Adapted from the official docs: the source pulls the 1.17.3 charts with `mkdir -p PREVIOUS_CHARTS_DIR` and goes on to `helm upgrade ... -f PREVIOUS_OVERRIDES_FILE` without copying any file into the new directory. The overrides refer to TLS files in `apigee-virtualhost/` and to service account files in the chart directories with chart-relative paths (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides, retrieved 2026-11-30), so this page uses `mkdir` without `-p` and copies these files first, as upgrade.md does for the 1.17.5 charts.
- Cassandra backups are not interchangeable across mixed hybrid versions until all clusters run the same version (see the preparation page).

## Related

- [upgrade.md](./upgrade.md)
- [upgrade-install-runtime.md](./upgrade-install-runtime.md)
