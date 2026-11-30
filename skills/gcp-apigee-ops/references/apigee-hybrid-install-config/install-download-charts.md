---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-download-charts
---

# Download the Apigee Hybrid Helm Charts

Applies to **Apigee hybrid** v1.17. This installation step downloads the Helm charts used to install and manage Apigee hybrid. The charts are hosted in Google Artifact Registry at `oci://us-docker.pkg.dev/apigee-release/apigee-hybrid-helm-charts`. Helm 3.17.0 or later 3.x is required for hybrid 1.17 (the supported platforms page lists "3.17.0 through 3.x.x"; this page says v3.14.2+).

## Signature / Usage

### Prepare the directory structure (optional but recommended)

The procedures refer to the `$APIGEE_HELM_CHARTS_HOME` environment variable for the directory where you download the charts.

```bash
mkdir -p APIGEE_HYBRID_BASE/APIGEE_HELM_CHARTS_HOME
```

For example:

```bash
mkdir -p apigee-hybrid/helm-charts
```

Save the location of the Helm charts directory to an environment variable:

```bash
cd APIGEE_HYBRID_BASE/APIGEE_HELM_CHARTS_HOME
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export APIGEE_HELM_CHARTS_HOME="${PWD}"
```

### Pull the Apigee Helm charts

In the `$APIGEE_HELM_CHARTS_HOME` directory, use `helm pull` to copy all of the Apigee hybrid Helm charts to local storage:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export CHART_REPO=oci://us-docker.pkg.dev/apigee-release/apigee-hybrid-helm-charts
export CHART_VERSION=1.17.5
helm pull "${CHART_REPO}/apigee-operator" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-datastore" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-env" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-ingress-manager" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-org" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-redis" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-telemetry" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-virtualhost" --version "${CHART_VERSION}" --untar
```

Optionally verify the result with the `tree` command. If your operating system has no `tree` command, use a recursive directory command (UNIX/Linux: `ls -R`, Windows: `dir /s /b`).

## Options / Props

| Chart | Notes from the expanded directory listing |
|---|---|
| `apigee-operator` | Contains `etc/crds`, `etc/examples/helmfiles` and `etc/tools` (`apigee-pull-push.sh`, `common.sh`, `create-service-account`, `dump_kubernetes.sh`). |
| `apigee-datastore` | Cassandra datastore, backup and restore templates. |
| `apigee-redis` | Redis templates. |
| `apigee-telemetry` | Logger and metrics service account templates. |
| `apigee-ingress-manager` | Ingress manager and istiod templates. |
| `apigee-org` | Organization-level templates (MART, UDCA, watcher, Apigee Connect agent). |
| `apigee-env` | Environment-level templates (runtime, synchronizer, UDCA). |
| `apigee-virtualhost` | Route config and certificate templates. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17 (chart version `1.17.5` in the source example). The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- The source also shows the full `tree` output of the expanded charts (about 240 lines); it is omitted here. The `Options / Props` summary above lists only the top-level contents the source tree shows.
- Source inconsistency: the `helm pull` list has no `apigee-valkey` chart, while the hybrid v1.17 upgrade page pulls it (`helm pull $CHART_REPO/apigee-valkey --version $CHART_VERSION --untar`) and says that for 1.17.4 "`ao.args.valkeyBackend` is `true` by default; the `apigee-valkey` chart is installed during the upgrade." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade; see upgrade.md in the `apigee-hybrid-operations` category). The command list is copied as the source writes it; the source does not say whether a fresh installation pulls `apigee-valkey`.
- Corrected from the official docs: "If you have not already installed Helm v3.14.2+, follow the instructions in Installing Helm"; the Apigee hybrid supported platforms page lists Helm "3.14.2 through 3.x.x" for 1.14 and 1.15 and "3.17.0 through 3.x.x" for 1.16 and 1.17 (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30; see supported-platforms.md in the `apigee-hybrid-overview-install` category).
- Step 2 of the installation; the next step is "Step 3: Create the apigee namespace".
- Distance line: the Helm charts are pulled from Artifact Registry; Artifact Registry itself is covered by `gcp-devops`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-download-charts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [helm-reference.md](./helm-reference.md)
- [create-service-account.md](./create-service-account.md)
- [install-create-tls-certificates.md](./install-create-tls-certificates.md)
