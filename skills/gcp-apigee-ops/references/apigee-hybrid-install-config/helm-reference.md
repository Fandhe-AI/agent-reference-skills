---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/helm-reference
---

# Apigee Hybrid Helm Charts Reference

Applies to **Apigee hybrid** v1.17. Apigee hybrid components are installed and managed by Helm charts. Use Helm 3.17.0 or later 3.x for hybrid 1.17: the supported platforms page lists Helm "3.17.0 through 3.x.x" for 1.17, while this page says "Apigee hybrid supports Helm v3.14.2+" (the range for 1.14 and 1.15). The charts depend on the Apigee hybrid Custom Resource Definitions (CRDs) being installed first.

## Signature / Usage

The charts are pulled from the Apigee hybrid chart repository with `helm pull`:

Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-download-charts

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

## Options / Props

### Helm charts for Apigee hybrid components

The table is arranged in the order you typically install the charts in a fresh installation (Apigee telemetry before Apigee Redis, as on the Helm chart installation page).

| Scope | Components | Helm chart |
|---|---|---|
| Apigee operator | Apigee operator | `apigee-operator` |
| Storage | Cassandra | `apigee-datastore` |
| Reporting | Logger, Metrics | `apigee-telemetry` |
| In-memory storage | Redis | `apigee-redis` |
| Ingress | Apigee Ingress gateway | `apigee-ingress-manager` |
| Organization | Apigee Connect Agent, MART, UDCA, Watcher | `apigee-org` |
| Environment | Runtime, Synchronizer | `apigee-env` |
| Environment group | virtualhost | `apigee-virtualhost` |

### Recommended upgrade order

| Order | Chart |
|---|---|
| 1 | `apigee-operator` |
| 2 | `apigee-datastore` |
| 3 | `apigee-telemetry` |
| 4 | `apigee-redis` |
| 5 | `apigee-ingress-manager` |
| 6 | `apigee-org` |
| 7 | `apigee-env` |
| 8 | `apigee-virtualhost` |

### Service accounts and Helm charts

| Apigee Helm chart | Service account | IAM roles |
|---|---|---|
| `apigee-operator` | `apigee-guardrails` | Service Usage Viewer |
| `apigee-datastore` | `apigee-cassandra` | Storage Object Admin |
| `apigee-telemetry` | `apigee-logger`, `apigee-metrics` | Logs Writer; Monitoring Metric Writer |
| `apigee-org` | `apigee-mart`, `apigee-watcher`, `apigee-mint-task-scheduler` (optional) | Apigee Connect Agent; Apigee Runtime Agent; No role required |
| `apigee-env` | `apigee-runtime`, `apigee-synchronizer` | No role required; Apigee Synchronizer Manager |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17 (Helm 3.17.0 through 3.x.x per the supported platforms page). The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- The source has no code of its own; the snippet above is borrowed from the `install-download-charts` page of the same category.
- Deprecated: "The `apigeectl` command-line tool has not been supported since Apigee hybrid v1.11. For information on using `apigeectl` in v1.11, see apigeectl reference (v1.11)."
- Source inconsistency: this page says `apigeectl` has not been supported since v1.11, while the `cli-reference` page says it "is deprecated in Apigee hybrid version 1.12 and later". Both kept as the source writes them.
- Deprecated: `apigeectl` is deprecated as of April 17, 2024, with a shutdown date of April 17, 2025 (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30).
- Corrected from the official docs: "Apigee hybrid supports Helm v3.14.2+." The Apigee hybrid supported platforms page lists Helm "3.14.2 through 3.x.x" for 1.14 and 1.15 and "3.17.0 through 3.x.x" for 1.16 and 1.17 (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30; see supported-platforms.md in the `apigee-hybrid-overview-install` category).
- Corrected from the official docs: the chart table, which the source says is "arranged in the order you will typically install them in during a fresh installation", lists `apigee-redis` before `apigee-telemetry`; the Helm chart installation page says "The sequence in which you install the components matters" and installs Apigee telemetry (3) before Apigee Redis (4) (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30), as does the recommended upgrade order below. The two rows are swapped.
- Source inconsistency: the chart table, the recommended upgrade order and the borrowed `helm pull` snippet do not list an `apigee-valkey` chart, while the hybrid v1.17 upgrade page pulls it (`helm pull $CHART_REPO/apigee-valkey --version $CHART_VERSION --untar`) and says that for 1.17.4 "`ao.args.valkeyBackend` is `true` by default; the `apigee-valkey` chart is installed during the upgrade." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade; see upgrade.md in the `apigee-hybrid-operations` category). The lists are copied as the source writes them; the source does not say whether a fresh installation installs `apigee-valkey`.
- Corrected from the official docs: the service accounts table row for `apigee-env` lists "No role required Apigee Synchronizer Manager, Storage Object Admin". The roles table in "About service accounts" gives `apigee-synchronizer` only `roles/apigee.synchronizerManager` and `apigee-runtime` no role, and Storage Object Admin to `apigee-cassandra` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about, retrieved 2026-11-30); the `create-service-account` tool assigns `apigee-synchronizer` only `roles/apigee.synchronizerManager` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account). Storage Object Admin is removed from the `apigee-env` row.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/helm-reference (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-download-charts.md](./install-download-charts.md)
- [sa-about.md](./sa-about.md)
- [cli-reference.md](./cli-reference.md)
