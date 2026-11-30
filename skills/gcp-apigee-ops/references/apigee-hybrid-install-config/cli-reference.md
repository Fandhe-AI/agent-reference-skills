---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cli-reference
---

# apigeectl Deprecation Notice

Applies to **Apigee hybrid** v1.17. `apigeectl` is deprecated in Apigee hybrid version 1.12 and later. Use Helm to install and manage Apigee hybrid instead; the `apigeectl` description and command reference exist only in the hybrid v1.11 documentation.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see [install-download-charts.md](./install-download-charts.md)), because the chart paths such as `apigee-env/` are relative to it.

Helm replaces `apigeectl` for installing and managing hybrid components, for example installing the `apigee-env` chart for an environment:

Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/environment-create

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  --set env=ENV_NAME \
  -f OVERRIDES_FILE
```

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Deprecated: "`apigeectl` is deprecated in Apigee hybrid version 1.12 and later. Use Helm to install and manage Apigee hybrid instead."
- Deprecated: `apigeectl` is deprecated as of April 17, 2024, with a shutdown date of April 17, 2025 (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30).
- Source inconsistency: the `helm-reference` page says `apigeectl` "has not been supported since Apigee hybrid v1.11"; this page says it is deprecated in 1.12 and later. Both kept as the source writes them.
- The source has no code of its own; the snippet above is borrowed from the `environment-create` page of the same category.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cli-reference (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [helm-reference.md](./helm-reference.md)
- [install-download-charts.md](./install-download-charts.md)
