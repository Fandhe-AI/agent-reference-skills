---
source: https://docs.cloud.google.com/api-gateway/docs/get-started-api-hub
---

# Get started with API Gateway and API hub

A Google Cloud console tutorial that connects API Gateway with API hub so API metadata from an API Gateway project is published to API hub: set up API Gateway, set up API hub in a host project, deploy an API, attach the project, then view the API (and its MCP entry) in API hub. API hub's own features are in other categories of this skill.

## Signature / Usage

### Attach the runtime project with REST

The tutorial uses the console for the attach step. The same attachment can be created through the API hub REST API:

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/HUB_LOCATION/runtimeProjectAttachments?runtimeProjectAttachmentId=RUNTIME_PROJECT_ID" \
  -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{"runtimeProject":"projects/RUNTIME_PROJECT_ID"}'
```

## Options / Props

### Services API Gateway requires

| Name | Title |
|---|---|
| `apigateway.googleapis.com` | API Gateway API |
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |

### Tutorial tasks

| Step | Task |
|---|---|
| 1 | Before you begin: set up API Gateway in your project and API hub in your host project (grant IAM roles, provision API hub) |
| 2 | Deploy an API to API Gateway (the API Gateway quickstart: a "hello world" Cloud Run service and a gateway pointing to it) |
| 3 | Attach your API Gateway project to API hub (**Settings** > **Project associations** > **Attach runtime project**, select **API Gateway**) |
| 4 | View your API Gateway API in API hub (**APIs** page, filter **Gateway: API Gateway**) |
| 5 | View your MCP Gateway in API hub |
| 6 | Clean up (delete the gateway and the API, or the projects) |

## Notes

- The API Gateway services must be enabled and billing confirmed for the project; if you do not plan to keep the tutorial resources, use a new project and delete it afterwards. Billing applies to the resources created, so try this in a disposable project.
- A host project is the consumer project for all API hub resources; one API hub instance per host project. The source recommends one dedicated host project with several API Gateway runtime projects attached; if an API hub instance already exists in your organization or folder, skip provisioning and attach to it.
- Selecting API Gateway assets to import makes API hub create an API Gateway plugin instance for the runtime project (listed in **Associated plugins**), which enables real-time data ingestion.
- If the API Gateway API is configured as an MCP server, API hub adds a second entry named `<your-api> (MCP)` with MCP-specific metadata and tools; only MCP-enabled gateways show it. The MCP server also appears in the **MCP Servers** tab of Agent Registry (`gcp-agent-platform`), so agents can discover it through either catalog.
- The source mostly shows Console steps (page navigation and screenshots), which are omitted here.
- Snippet taken from https://docs.cloud.google.com/api-gateway/docs/api-hub-connect (the runtime project attachment request).
- Source: https://docs.cloud.google.com/api-gateway/docs/get-started-api-hub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-hub-connect.md](./api-hub-connect.md)
- [api-hub-view-apis.md](./api-hub-view-apis.md)
- [mcp-overview.md](./mcp-overview.md)
