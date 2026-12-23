---
source: https://docs.cloud.google.com/apigee/docs/apihub/insights-overview
---

# Insights: Overview, Configuration and Dashboards

This page applies to **Apigee** and **Apigee hybrid**. Insights (formerly API insights) offers a unified view of your API traffic and performance across all connected gateways (also called plugin instances) in API hub, expanding on API analytics in Apigee. It enables proactive identification and mitigation of issues across your API ecosystem. To see data, depending on the gateway type you either attach a runtime project or create a plugin instance in API hub.

## Signature / Usage

### Attach a runtime project (Apigee and Apigee hybrid)

Attaching a runtime project is how you configure Insights for Apigee and Apigee hybrid gateways. To list the runtime projects attached to the API hub project:

```bash
gcloud apihub runtime-project-attachments list \
    --project=my-project --location=us-central1
```

### Configure by gateway type

- Apigee and Apigee hybrid: attach a runtime project to API hub. If an attached project shows no data, edit the project association settings to import the necessary API assets.
- Apigee Edge Public Cloud: create a plugin instance for the gateway, then set up the Apigee Edge API hub connector for your Apigee Edge organization (Apigee Edge documentation).
- Apigee Edge Private Cloud (OPDK): create a plugin instance, install the Apigee API hub for private cloud connector RPM package on the OPDK environment, configure its network, authentication and organization-specific settings, then configure the message processor (MP) runtime (Apigee Edge documentation).

## Options / Props

### Dashboards (API hub > Insights)

The dashboards are tabs, in this order; the page opens on the first one.

| Dashboard | Description |
|---|---|
| **AI performance** | Token usage and performance of the large language models (LLMs) called through your gateways, and how the semantic cache and Model Armor handle that traffic. Filters: gateway name, gateway type, model, provider. |
| **Tool performance** | Traffic and performance of your Model Context Protocol (MCP) tools, including MCP setup calls such as `initialize` and `tools/list`. |
| **API performance** | Usage, reliability and latency of your APIs, excluding MCP traffic. Grouped into Usage, Reliability and Performance sections. |
| **Target performance** | Traffic and performance of your targets (API and MCP traffic). |
| **Gateway performance** | Traffic and performance of your gateways (API and MCP traffic). |

### AI performance: semantic cache and Model Armor metrics

| Metric | Description |
|---|---|
| **Cache hit rate** | Percentage of semantic cache lookups that return a cached response. A failed cache lookup counts as a miss. |
| **Semantic cache effectiveness** | Time series of requests checked against the semantic cache, split into **Cache hit** and **Cache miss** (includes failed lookups). Requests that skip the lookup are excluded. |
| **Blocked by Model Armor** | Number of requests that Model Armor blocks, at the prompt or at the response. A match that isn't blocked isn't counted. |
| **Prompt screening** | Prompts that Model Armor screens, split into **Allowed** and **Blocked**. Prompts with no result are excluded. |
| **Response screening** | Model responses that Model Armor screens, split into **Allowed** and **Blocked**. Responses with no result are excluded. |
| **Filters matched** | Requests that match each Model Armor filter (counted even if not blocked; once per matching filter). |

### Policies that populate the AI performance dashboard

Attach these to the LLM-fronting API proxy.

| Policy | Populates |
|---|---|
| `VerifyAPIKey` | **Tokens usage by app** table. |
| `PromptTokenLimit` | **Prompt tokens by model** chart and the prompt-token portion of the scorecards. |
| `LLMTokenQuota` | **Response tokens by model**, **Model latency** and **Model error rate** charts, and the **Model** and **Provider** filters. |
| `SemanticCacheLookup`, `SemanticCachePopulate` | **Efficiency** section and **Cache hit rate**. Without a policy that populates the cache, every lookup is a miss. |
| `SanitizeUserPrompt` | **Prompt screening**; with the next policy also **Blocked by Model Armor** and **Filters matched**. |
| `SanitizeModelResponse` | **Response screening**. |

### IAM role

| IAM role | Permissions |
|---|---|
| **Cloud API hub Insights Viewer** (`roles/apihub.apiInsightsViewer`) | `apihub.locations.getApiInsights`, `apihub.apis.list`, `apihub.apis.get`, `apihub.plugininstances.list`, `apihub.plugininstances.get`, `apihub.deployments.list`, `apihub.deployments.get`, `apihub.apiHubInstances.get`, `apihub.apiHubInstances.list`, `monitoring.dashboards.get`, `monitoring.dashboards.list`, `monitoring.monitoredResourceDescriptors.list`, `monitoring.monitoredResourceDescriptors.get`, `monitoring.metricDescriptors.list`, `monitoring.metricDescriptors.get`, `apigee.projectorganizations.get` |

### Limitations and supported versions

| Item | Description |
|---|---|
| Custom plugins and API observations | Insights does not support data ingestion for custom plugins and API observations. |
| Supported gateways | Apigee, Apigee hybrid, Apigee Edge Public Cloud, and Apigee Edge Private Cloud (OPDK) only. |
| Apigee hybrid versions | Apigee hybrid versions **1.14.0** and later. |
| OPDK versions | OPDK versions **4.52.02.xx** and **4.53.00.xx**. |
| Semantic cache metrics | Apigee version 1-18-0-apigee-5 or later, or Apigee hybrid 1.17.0 or later. |
| Model Armor metrics | Apigee version 1-18-0-apigee-5 or later, Apigee hybrid 1.16.14 or later (1.16), or 1.17.3 or later (1.17). |
| Displayed resources | Time-series charts and tables display only the top **50** resources. |
| Data access | Insights data is not accessible through API calls. |
| Export | Insights does not support exporting metric data to other Google Cloud services such as BigQuery, Cloud Storage, or Data Studio. |
| Data Residency | Insights does not support creating a plugin instance if Data Residency (DRZ) is enabled for your Apigee organization. |

## Notes

- Renamed: API insights is now Insights. The API error analysis and Latency analysis dashboards were removed; use the Reliability and Performance sections of API performance instead (links to the removed dashboards open API performance). The API performance dashboard also lost the Average response time (ms) per API chart, the MCP tool name filter and the MCP option of the API style filter, and no longer includes MCP traffic, so its totals are lower for APIs that receive MCP traffic.
- Console path: `/apigee/api-hub/insights`; the previous `/apigee/api-hub/api-insights` path redirects.
- Requests served from the semantic cache don't call the model, so the token, model latency and model error rate metrics don't include them. The token and model metrics include only requests for which `LLMTokenQuota` records a model name.
- The **Model** and **Provider** filters don't apply to the **Cache hit rate** and **Blocked by Model Armor** scorecards or to the Efficiency and Safety and governance sections.
- On runtime versions below the ones listed, semantic cache activity isn't shown, and Model Armor scorecards can show 0 even when Model Armor blocks requests. The Safety and governance section shows counts and filter names only, not prompt or response text.
- Calls that an MCP tool makes to a backend API proxy are API calls, so API performance includes them.
- Comparing with API analytics: Insights plots a value at the end time of its collection interval, API analytics at the start time, so the time axes are shifted by the aggregation interval.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/insights-overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/insights-dashboard (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/gcp-release-notes.xml (December 15, 2026, Apigee API hub; retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/configure-insights (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/runtime-project-attachments/list (gcloud 593.0.0 help)
- The gcloud 593.0.0 help for `gcloud apihub runtime-project-attachments create` is self-contradictory: its DESCRIPTION says "The positional argument for Runtime Project Attachment ID is currently not supported. Please use the --runtime-project-attachment flag", but its SYNOPSIS has only the positional `RUNTIME_PROJECT_ATTACHMENT`, and the parser of the same release rejects its own EXAMPLES block ("unrecognized arguments: --runtime-project-attachment=my-attachment"). The gcloud 593.0.0 command definition takes the attachment ID only as the positional argument, so the `create` example with the ID as the positional argument and `--runtime-project=projects/...` is on [apihub-runtime-project-attachments.md](../gcloud/apihub/apihub-runtime-project-attachments.md#gcloud-apihub-runtime-project-attachments-create) (Adapted there); you can also attach the runtime project with the REST call on [manage-project-associations.md](../apihub-overview-provision/manage-project-associations.md) or in the Console.
- When you provision API hub as part of Apigee provisioning, it automatically identifies and attaches any associated Apigee runtime projects; Insights for those projects are collected and analyzed automatically.
- The IAM roles for Insights provide broad access: they apply across all configured gateways rather than offering gateway-specific permissions, so a granted user can view data from all your gateways in the Insights page.
- Considerations: a plugin instance recreated with the same ID as a previously deleted one inherits the insights of the previous instance; creating plugin instances with a custom curation logic might cause runtime data sync issues, so use the default curation logic; use unique API display names because Insights identifies APIs by display name; empty API data values are shown as `Not set`.
- This feature includes GeoLite Data created by MaxMind, available from https://www.maxmind.com. The source uses the terms "gateways" and "plugin instances" interchangeably.
- Apigee Edge behavior is documented separately and is not described here.
- Distance: Apigee API analytics are covered by `gcp-apigee`; Cloud Monitoring dashboards by `gcp-observability`.

## Related

- [google-cloud-plugins.md](./google-cloud-plugins.md)
- [plugin-instances.md](./plugin-instances.md)
- [api-security-scores.md](./api-security-scores.md)
- [curations.md](./curations.md)
