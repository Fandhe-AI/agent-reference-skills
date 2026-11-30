---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-mcp-proxies
---

# Create and Deploy MCP Proxies in API Hub

This page applies to **Apigee** and **Apigee hybrid**. API hub simplifies the creation of Model Context Protocol (MCP) proxies: you browse your registered API catalog, select operations across different versions, and API hub bundles them into a unified MCP discovery proxy, generates the MCP proxy specification and deploys it to your Apigee environment. MCP proxies can also be configured manually in Apigee; you can edit proxies created in either place from API hub.

## Signature / Usage

### Create or edit an MCP proxy (REST)

Use the Configure and deploy server API (`projects.locations.servers:configureAndDeployServer`). The same request creates a proxy and updates one.

```bash
    curl --location 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/servers:configureAndDeployServer' \
    --header "Authorization: Bearer $(gcloud auth print-access-token)" \
    --header 'Content-Type: application/json' \
    --data '{
      "mcp_server_config": {
        "apigee_x_target_details": {
          "environment": "APIGEE_ENVIRONMENT",
          "proxy": "APIGEE_PROXY",
          "target_project": "TARGET_PROJECT",
          "metadata": {
            "display_name": "DISPLAY_NAME",
            "description": "DESCRIPTION"
          }
        },
        "tools": [
          {
            "tool_id": "TOOL_1_ID",
            "description": "TOOL_1_DESCRIPTION",
            "operation": {
              "http_operation": {
                "spec": "projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_1_ID/versions/VERSION_1_ID/specs/SPEC_1_ID",
                "path": "HTTP_PATH",
                "method": "HTTP_METHOD"
              }
            }
          },
          {
            "tool_id": "TOOL_2_ID",
            "description": "TOOL_2_DESCRIPTION",
            "operation": {
              "operation": "projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_2_ID/versions/VERSION_2_ID/operations/OPERATION_ID"
            }
          }
        ]
      }
    }'
```

### Matching operations (troubleshooting)

The MCP proxy OAS operation (in Apigee) and the reverse proxy OAS operation (in API hub) must match on path (excluding any basepath) and HTTP method. The source gives this valid pair.

MCP proxy OAS operation:

```yaml
/v1/orders:
  get:
    operationId: getOrders
    summary: Get orders
```

Reverse proxy OAS operation:

```yaml
/orders:
  get:
    operationId: getOrders
    summary: Get orders
```

## Options / Props

### Before you begin

| Requirement | Description |
|---|---|
| `roles/apihub.admin` | Manage APIs and specifications within API hub. |
| `roles/apigee.admin` | Deploy and manage proxies in Apigee. |
| API hub setup | A Google Cloud runtime project is attached to API hub and the Apigee plugin is active. Only Apigee proxies imported using this plugin can be converted into MCP tools. |
| Specification files | The Apigee proxy has an OpenAPI specification (OAS) file in its proxy bundle; the Apigee plugin detects and uploads it to API hub. The path in the specification is the relative path of the operation, without the proxy basepath (otherwise mapping in API hub fails). |
| Deployment status | The source proxy is deployed in an Apigee environment attached to an environment group. |

### Placeholders

| Name | Description |
|---|---|
| `HUB_PROJECT` | The project ID of the API hub instance. |
| `HUB_LOCATION` | The location of the API hub instance. |
| `TARGET_PROJECT` | The target Google Cloud project ID for Apigee X. |
| `APIGEE_ENVIRONMENT` | The Apigee environment name (e.g., test). |
| `APIGEE_PROXY` | The name of the Apigee proxy. |
| `DISPLAY_NAME` | The display name of the server backend revision; any name. |
| `DESCRIPTION` | A description of the server configuration. |
| `TOOL_1_ID`, `TOOL_2_ID` | The ID for the tool (e.g., tool_1). |
| `TOOL_1_DESCRIPTION`, `TOOL_2_DESCRIPTION` | A description of the tool. |
| `API_1_ID`, `API_2_ID` | The ID of the API resource for the tool. |
| `VERSION_1_ID`, `VERSION_2_ID` | The ID of the API version for the tool. |
| `SPEC_1_ID` | The ID of the API spec for the tool. |
| `HTTP_PATH` | The HTTP path for the tool's operation (e.g., /entities). |
| `HTTP_METHOD` | The HTTP method for the tool's operation (e.g., GET). |
| `OPERATION_ID` | The ID of the tool's specific API operation. |

### Limitations

| Limitation |
|---|
| API hub only manages MCP tool-to-Apigee operation mappings. Policy modifications within the proxy must be done in Apigee. |
| Complete deletion of an MCP proxy is not supported in API hub. At least one tool must always remain. You can delete the MCP proxy directly in Apigee. |
| When adding a tool, you cannot select an API deployed in an environment group different from the one selected while configuring the MCP proxy in API hub. |
| If any configured tool loses its valid reverse proxy mapping (for example, the proxy was undeployed), you cannot edit the MCP proxy in API hub; fix the mapping in Apigee. |
| In API hub, you can only deploy an MCP proxy to a single environment. Multi-environment deployment for the same MCP proxy is not supported. |

### Troubleshooting

| Symptom | Cause and action |
|---|---|
| Missing specification files when adding tools | Specification ingestion failed for the API proxy; a valid OAS file must be in the proxy bundle. Verify the proxy is deployed in the selected environment, check the API version for a specification file in the APIs page, and if missing upload a valid OAS file to the Apigee proxy and redeploy it. |
| "Reverse proxy not found" when entering proxy details | The MCP proxy's operations in Apigee do not match the reverse proxy operations in API hub. Make the operation path (excluding any basepath) and HTTP method in the two OAS files match exactly. |
| Errors when selecting environment group | API hub supports one MCP proxy deployed to a single environment per environment group. Errors occur when multiple MCP proxies are deployed to different environments in the group, one MCP proxy is deployed to multiple environments in a group, or an MCP proxy is deployed to an environment attached to more than one group. Undeploy extras or move them to another group, reduce the deployment to one environment per group, or detach the environment from extra groups. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-mcp-proxies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- `roles/apihub.admin` and `roles/apigee.admin` are broad admin roles listed by the source; you can also use custom roles or other predefined roles that grant the required permissions.
- The Console flow (**APIs > Configure MCP tools**) collects the Apigee runtime project, environment group, MCP proxy name, description and deployment environment, then the tools (API, version, deployment, specification, operations; tool names must be unique within the MCP server), then **Deploy in Apigee**. Editing uses the **MCP** filter and **Apigee MCP tools**; the **Select deployment** dropdown appears only for proxies created manually in Apigee with multiple deployments. The source also shows these Console steps.
- The source repeats the same `configureAndDeployServer` request for the edit case; it is shown once above.
- Distance: the MCP proxy itself, MCP in Apigee and Apigee policies are covered by `gcp-apigee`; MCP concepts for registered APIs are in [mcp-apis.md](./mcp-apis.md).

## Related

- [mcp-apis.md](./mcp-apis.md)
- [mcp-tools.md](./mcp-tools.md)
- [google-cloud-plugins.md](./google-cloud-plugins.md)
