---
source: https://docs.cloud.google.com/apigee/docs/apihub/api-insights-overview
---

# API Insights: Overview and Configuration

This page applies to **Apigee** and **Apigee hybrid**. API insights offers a unified view of your API traffic and performance across all connected gateways (also called plugin instances) in API hub, expanding on API analytics in Apigee. To see data, depending on the gateway type you either attach a runtime project or create a plugin instance in API hub.

## Signature / Usage

### Attach a runtime project (Apigee and Apigee hybrid)

Attaching a runtime project is how you configure API insights for Apigee and Apigee hybrid gateways. To list the runtime projects attached to the API hub project:

```bash
gcloud apihub runtime-project-attachments list \
    --project=my-project --location=us-central1
```

### Configure by gateway type

- Apigee and Apigee hybrid: attach a runtime project to API hub. If an attached project shows no data, edit the project association settings to import the necessary API assets.
- Apigee Edge Public Cloud: create a plugin instance for the gateway, then set up the Apigee Edge API hub connector for your Apigee Edge organization (Apigee Edge documentation).
- Apigee Edge Private Cloud (OPDK): create a plugin instance, install the Apigee API hub for private cloud connector RPM package on the OPDK environment, configure its network, authentication and organization-specific settings, then configure the message processor (MP) runtime (Apigee Edge documentation).

## Options / Props

### Dashboards (API hub > API insights)

| Dashboard | Description |
|---|---|
| **Gateway performance** | Traffic and performance of your gateways. |
| **API performance** | Traffic and performance of your APIs. |
| **API error analysis** | Errors encountered while using your APIs. |
| **Latency analysis** | Latency of your APIs across multiple percentiles. |
| **Target performance** | Traffic and performance of your targets. |
| **AI performance** | Token usage and performance of the large language models (LLMs) called through your gateways. |
| **Tool performance** | Traffic and performance of your Model Context Protocol (MCP) tools. |

### IAM role

| IAM role | Permissions |
|---|---|
| **API hub API Insights Viewer** (`roles/apihub.apiInsightsViewer`) | `apihub.locations.getApiInsights`, `apihub.apis.list`, `apihub.apis.get`, `apihub.plugininstances.list`, `apihub.plugininstances.get`, `apihub.deployments.list`, `apihub.deployments.get`, `apihub.apiHubInstances.get`, `apihub.apiHubInstances.list`, `monitoring.dashboards.get`, `monitoring.dashboards.list`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.metricDescriptors.get`, `apigee.projectorganizations.get` |

### Limitations and supported versions

| Item | Description |
|---|---|
| Custom plugins and API observations | API insights does not support data ingestion for custom plugins and API observations. |
| Supported gateways | Apigee, Apigee hybrid, Apigee Edge Public Cloud, and Apigee Edge Private Cloud (OPDK) only. |
| Apigee hybrid versions | Apigee hybrid versions **1.14.0** and later. |
| OPDK versions | OPDK versions **4.52.02.xx** and **4.53.00.xx**. |
| Data access | API insights data is not accessible through API calls. |
| Export | API insights does not support exporting metric data to other Google Cloud services such as BigQuery, Cloud Storage, or Data Studio. |
| Data Residency | API insights does not support creating a plugin instance if Data Residency (DRZ) is enabled for your Apigee organization. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/api-insights-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/configure-api-insights (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/runtime-project-attachments/list (gcloud 593.0.0 help)
- The gcloud 593.0.0 help for `gcloud apihub runtime-project-attachments create` is self-contradictory: its DESCRIPTION says "The positional argument for Runtime Project Attachment ID is currently not supported. Please use the --runtime-project-attachment flag", but its SYNOPSIS has only the positional `RUNTIME_PROJECT_ATTACHMENT`, and the parser of the same release rejects its own EXAMPLES block ("unrecognized arguments: --runtime-project-attachment=my-attachment"). The gcloud 593.0.0 command definition takes the attachment ID only as the positional argument, so the `create` example with the ID as the positional argument and `--runtime-project=projects/...` is on [apihub-runtime-project-attachments.md](../gcloud/apihub/apihub-runtime-project-attachments.md#gcloud-apihub-runtime-project-attachments-create) (Adapted there); you can also attach the runtime project with the REST call on [manage-project-associations.md](../apihub-overview-provision/manage-project-associations.md) or in the Console.
- When you provision API hub as part of Apigee provisioning, it automatically identifies and attaches any associated Apigee runtime projects; API insights for those projects are collected and analyzed automatically.
- The IAM roles for API insights provide broad access: they apply across all configured gateways rather than offering gateway-specific permissions, so a granted user can view data from all your gateways in the API insights page.
- Considerations: a plugin instance recreated with the same ID as a previously deleted one inherits the insights of the previous instance; creating plugin instances with a custom curation logic might cause runtime data sync issues, so use the default curation logic; use unique API display names because API insights identifies APIs by display name; empty API data values are shown as `Not set`.
- This feature includes GeoLite Data created by MaxMind, available from https://www.maxmind.com. The source uses the terms "gateways" and "plugin instances" interchangeably.
- Apigee Edge behavior is documented separately and is not described here.
- Distance: Apigee API analytics are covered by `gcp-apigee`; Cloud Monitoring dashboards by `gcp-observability`.

## Related

- [google-cloud-plugins.md](./google-cloud-plugins.md)
- [plugin-instances.md](./plugin-instances.md)
- [api-security-scores.md](./api-security-scores.md)
- [curations.md](./curations.md)
