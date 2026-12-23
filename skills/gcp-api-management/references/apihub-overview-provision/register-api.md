---
source: https://docs.cloud.google.com/apigee/docs/apihub/register-api
---

# Register an API and view Insights

Registering an API creates an API resource: a searchable entity with operational and descriptive information, to which attributes can be added at registration or later. Also covers the Register an API quickstart and per-API Insights. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Register an API (REST)

Adapted (not in the official docs): the `#` comments are removed from the JSON body, the single quote around `-d` is closed after the body, and the URL is quoted.

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -d '{
    "display_name": "DISPLAY_NAME",
    "description": "DESCRIPTION"
    }' 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis?api_id=API_ID'
```

## Options / Props

### Placeholders

| Name | Required | Description |
|---|---|---|
| `HUB_PROJECT` | Yes | Name of your API hub host project, selected when API hub was provisioned. |
| `HUB_LOCATION` | Yes | Location of the host project, chosen when API hub was provisioned. |
| `API_ID` | Optional | Unique ID, 4-500 characters; valid characters `/[A-Z][a-z][0-9]-/.`. If omitted the system generates one. It is the last component of `projects/PROJECT/locations/LOCATION/apis/API_ID`. |
| `DISPLAY_NAME` | Yes | Display name of the API resource. |
| `DESCRIPTION` | Optional | Description; other optional attributes (owner, documentation link and more) are listed in the API resource definition. |

### Insights (Insights tab on the API details page)

You can filter the insights by **Deployment name** and **MCP tool name**.

| Insight | Description |
|---|---|
| Summary scorecards | Total API traffic (calls in the selected period) and Avg TPS. |
| Total API traffic | Time-series graph of total API calls. |
| Request processing latency (ms) (p50, p90, p99) | Percentiles of latency in the request processing phase. |
| Response processing latency (ms) (p50, p90, p99) | Percentiles of latency in the response processing phase. |
| API traffic per gateway | Time-series graph of calls per gateway. |
| API traffic (success vs. error) | Successful calls compared with error calls. |
| Top HTTP methods by % API traffic | HTTP methods used and percentage of calls per method. |

### Insights limitations

| Limitation |
|---|
| Data ingestion is not supported for custom plugins. |
| API hub does not support REST APIs for the Insights feature. |
| Exporting metric data to BigQuery, Cloud Storage or Data Studio is not supported. |
| Time-series charts and tables display only the top **50** API resources. |
| If data volume or the number of resources (APIs, deployments, plugin instances, target IPs) is high the UI may not display data; use smaller time ranges and keep resources below 1000. |

## Notes

- Corrected from the official docs: the source's request body has `"display_name": "DISPLAY_NAME",            # Required attribute` and `"description": "DESCRIPTION"               # description is an optional attribute` inside the JSON, and the `-d '{ ... }` quote is never closed.
- Prerequisite: API hub must be provisioned in a project you can access. In the Console quickstart the display name is required; owner information and description are optional; user-defined attributes appear only after they are created (see `quickstart-settings.md`). The source also shows the Console steps and viewing API details; the quickstart continues with creating an API version.
- Insights prerequisites: grant `roles/apihub.apiInsightsViewer` and `roles/apihub.viewer`; insights can be filtered by deployment name and MCP tool name.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/register-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/quickstart-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/view-api-resource-insights (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- To register an AI agent by uploading its A2A agent card (Preview), see [register-agents.md](../apihub-plugins-mcp-insights/register-agents.md).
- The source writes the query parameter as `api_id`; the Discovery document names it `apiId`.
- ID characters: the Discovery document's `apiId` parameter (`projects.locations.apis.create`) says "This value should be 4-500 characters, and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `api_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "This value should be 4-500 characters, and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above gives `/[A-Z][a-z][0-9]-/.`, without `_`, which the proto comment includes.

## Related

- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
- [quickstart-settings.md](./quickstart-settings.md)
- [gcloud-cli-apihub.md](./gcloud-cli-apihub.md)
