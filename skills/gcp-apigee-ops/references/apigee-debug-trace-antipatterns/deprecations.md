---
source: https://docs.cloud.google.com/apigee/docs/deprecations
---

# Apigee deprecations

Google Cloud's terms of service define the deprecation policy that applies to Apigee; the deprecation policy only applies to the features or services listed therein. After a feature is officially deprecated it continues to be available for at least the period defined in the terms of service, after which it is scheduled for shutdown. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

The `apigeectl` command line interface is replaced by Helm for installing and managing Apigee hybrid. The first chart of a Helm installation (Apigee Operator/Controller), as a server-side dry run from the `APIGEE_HELM_CHARTS_HOME` directory:

Adapted (not in the official docs): `--hide-secret` is added to the `helm upgrade` dry run, so the Kubernetes Secrets that the chart renders are not printed.

```bash
helm upgrade operator apigee-operator/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml \
  --dry-run=server \
  --hide-secret
```

## Options / Props

### Current deprecations (earliest shutdown first)

| Feature | Shutdown announced | Shutdown date | Details |
|---------|--------------------|---------------|---------|
| Apigee Classic UI | May 29, 2025 | August 29, 2025 | https://docs.cloud.google.com/apigee/docs/deprecations/apigee-classic-ui |

### Deprecated and shut down (latest shutdown date first)

| Feature | Deprecated | Shutdown date | Details |
|---------|------------|---------------|---------|
| GenAI Incident Summary (Preview) | July 10, 2026 | (not given in the source row) | https://docs.cloud.google.com/apigee/docs/deprecations/genai-incident-summary |
| Gemini Code Assist `@Apigee` tool | October 9, 2025 | October 14, 2025 | https://docs.cloud.google.com/apigee/docs/deprecations/apigee-tool |
| `apigeectl` command line interface | April 17, 2024 | April 17, 2025 | https://docs.cloud.google.com/apigee/docs/deprecations/apigeectl |
| `ProxyV2` and `TargetV2` metrics | April 17, 2024 | April 17, 2025 | https://docs.cloud.google.com/apigee/docs/deprecations/proxyv2-targetv2-metrics |
| Configurable API proxies (Preview) | August 17, 2023 | November 10, 2023 | https://docs.cloud.google.com/apigee/docs/deprecations/configurable-proxies |

## Notes

- Adapted from the official docs: `--hide-secret` is added to the `helm upgrade --dry-run` commands. The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." and lists "--hide-secret  hide Kubernetes Secrets when also using the --dry-run flag" (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Deprecated: "| Apigee Classic UI | May 29, 2025 | August 29, 2025 | See [Apigee Classic UI shutdown](https://docs.cloud.google.com/apigee/docs/deprecations/apigee-classic-ui) |" (https://docs.cloud.google.com/apigee/docs/deprecations.md.txt, retrieved 2026-11-30). Only individual features, a UI, a CLI and metrics are listed; Apigee and Apigee hybrid themselves continue.
- Source inconsistency: the source lists "Apigee Classic UI" with shutdown date August 29, 2025 under "current" deprecations, although that date is before the retrieval date (2026-11-30); the row is copied as the source writes it.
- Shut down: the Apigee release notes (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-11-30) say, in the November 02, 2025 entry, "The Apigee Classic UI shutdown is complete. The shutdown was finalized on November 2, 2025, completing the migration of Apigee to the Google Cloud console."
- Source inconsistency: the "GenAI Incident Summary (Preview)" row has one fewer cell than the table header; the date July 10, 2026 sits in the "Deprecated" column and no shutdown date is given. The feature's deprecation page says it "is deprecated and shut down as of July 10, 2026", while the July 10, 2026 release notes entry says it "is deprecated and shut down as of July 9, 2026" (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-11-30).
- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (step "Install Apigee Operator/Controller", dry run); it relates to the `apigeectl` row: the hybrid v1.17 CLI reference (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cli-reference) says "`apigeectl` is deprecated in Apigee hybrid version 1.12 and later. Use Helm to install and manage Apigee hybrid instead." The deprecations page has no code; the other rows have no command.
- Source: https://docs.cloud.google.com/apigee/docs/deprecations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [debug-overview.md](./debug-overview.md)
