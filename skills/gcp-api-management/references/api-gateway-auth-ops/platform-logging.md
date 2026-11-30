---
source: https://docs.cloud.google.com/api-gateway/docs/platform-logging
---

# API Gateway platform logs

Google Cloud services automatically generate platform logs for each API Gateway request. They show request handling, authentication and interactions with other Google Cloud services, and help with debugging gateway errors, analyzing performance and understanding traffic patterns. API Gateway has two types of logs: platform logs (this page) and audit logs.

## Signature / Usage

### Request logs

```text
resource.type="apigateway.googleapis.com/Gateway"
resource.labels.gateway_id="GATEWAY_ID"
resource.labels.location="LOCATION"
log_name="projects/PROJECT_ID/logs/apigateway.googleapis.com%2Frequests"
```

### JWKS queries logs

```text
resource.type="apigateway.googleapis.com/Gateway"
resource.labels.gateway_id="GATEWAY_ID"
resource.labels.location="LOCATION"
log_name="projects/PROJECT_ID/logs/apigateway.googleapis.com%2Fjwks_queries"
```

### Service Control queries logs

```text
resource.type="apigateway.googleapis.com/Gateway"
resource.labels.gateway_id="GATEWAY_ID"
resource.labels.location="LOCATION"
log_name="projects/PROJECT_ID/logs/apigateway.googleapis.com%2Fservice_control_queries"
```

### Produced API logs

```text
resource.type="api"
resource.labels.service="MANAGED_SERVICE"
```

## Options / Props

### Log types

| Log | Log name suffix | Content |
|---|---|---|
| Request logs | `apigateway.googleapis.com%2Frequests` | Each entry represents a query served by your API Gateway: HTTP status code, latency, response reason, request/response sizes, and more. For an MCP request, also the MCP method in `jsonPayload.mcp.method` and, for a `tools/call` request, the tool name in `jsonPayload.mcp.tool`. |
| JWKS queries logs | `apigateway.googleapis.com%2Fjwks_queries` | Successful and unsuccessful requests to the JWKS endpoint in your API config (periodic callouts when using JWT authentication). |
| Service Control queries logs | `apigateway.googleapis.com%2Fservice_control_queries` | Populated only if a `check` (verifying quota and API keys) or a `report` (metrics and logs) call to Service Control fails. |
| Produced API logs | `resource.type="api"` | Associated with your managed service; view logs across all API Gateways implementing a specific managed service. |

### Query placeholders

| Name | Description |
|---|---|
| `GATEWAY_ID` | The name of your API Gateway instance. |
| `LOCATION` | The region where your API Gateway instance is deployed. |
| `PROJECT_ID` | Your Google Cloud project ID. |
| `MANAGED_SERVICE` | The name of your managed service, found by querying your API Gateway API resource. |

## Notes

- The source says that for MCP request observability see the "Configure Model Context Protocol" page (`https://docs.cloud.google.com/api-gateway/docs/mcp-configure#observability`).
- Audit logs are described on a separate page (`https://docs.cloud.google.com/api-gateway/docs/audit-logging`).
- Distance line: Cloud Logging query language, log sinks and Cloud Audit Logs in general are covered by `gcp-observability`; Service Control is documented under Service Infrastructure (`gcp-foundation`).
- Source: https://docs.cloud.google.com/api-gateway/docs/platform-logging (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring.md](./monitoring.md)
- [troubleshoot.md](./troubleshoot.md)
