---
source: https://docs.cloud.google.com/apigee/docs/apihub/register-mcp-apis
---

# Register and View MCP APIs, Sync to Agent Registry

This page applies to **Apigee** and **Apigee hybrid**. API hub supports the Model Context Protocol (MCP) as a first-class API style, alongside REST, gRPC and others. You can import, register and manage MCP APIs and their tools in API hub, creating a central registry for agentic APIs and services. API hub can also automatically synchronize MCP tools and server metadata with Agent Registry (Preview).

## Signature / Usage

### Register an MCP API (REST)

Use the Create API REST API (`projects.locations.apis.create`). Set `api_style` to the `mcp-api` value as in the source.

Adapted (not in the official docs): added the missing closing `"` after `api_id=API_ID` and the missing `\` line continuations so the shell runs one `curl` command; removed trailing spaces; added the missing `attributes/` segment to the attribute key and the `attribute` value (`projects/HUB_PROJECT/locations/HUB_LOCATION/attributes/custom-attribute-1`), because the Discovery document gives the key format as `projects/{project}/locations/{location}/attributes/{attribute}`.

```bash
curl -X POST -H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis?api_id=API_ID" \
-d '{
  "display_name": "DISPLAY_NAME",
  "description": "DESCRIPTION",
  "owner": {
    "display_name": "OWNER_DISPLAY_NAME",
    "email": "OWNER_EMAIL"
  },
  "api_style": {
    "enum_values": {
      "values": [
        {
          "id": "mcp-api"
        }
      ]
    }
  },
  "attributes": {
    "projects/HUB_PROJECT/locations/HUB_LOCATION/attributes/custom-attribute-1": {
      "attribute": "projects/HUB_PROJECT/locations/HUB_LOCATION/attributes/custom-attribute-1",
      "enum_values": {
        "values": [
          {
            "id": "ATTRIBUTE_VALUE"
          }
        ]
      }
    }
  }
}'
```

### Import, view and sync (Console)

- Import: API hub automatically imports all MCP proxies created in your associated Apigee organization, registers them with the **MCP** API style and parses their specification files to extract MCP tools. Runtime projects not yet attached can be attached from **API hub > Settings**.
- View: in the API list view (**API hub > APIs**), select the **MCP** filter tag at the top of the list to see only registered MCP APIs.
- Agent Registry sync: **API hub > Settings > Actions > Agent Registry integration**, switch **Sync to Agent Registry** to **On** or **Off**. Enabling may take some time before data is reflected in Agent Registry.

## Options / Props

### Placeholders (Create API request)

| Name | Description |
|---|---|
| `HUB_PROJECT` | The project ID of the API hub instance. |
| `HUB_LOCATION` | The location of the API hub instance. |
| `API_ID` | The ID of the API resource. |
| `DISPLAY_NAME` | The display name of the API resource; any name. |
| `DESCRIPTION` | A description of the API resource. |
| `OWNER_DISPLAY_NAME` | The display name of the API owner. |
| `OWNER_EMAIL` | The email address of the API owner. |
| `ATTRIBUTE_VALUE` | Optional. The value of a custom user-defined attribute. |

### Agent Registry sync limitations

| Limitation |
|---|
| API hub does not sync APIs to Agent Registry whose style is manually set to MCP. API hub also does not remove data from Agent Registry when an API is manually converted from an MCP style to a non-MCP style. |
| API hub does not sync data for deployments linked to multiple API versions, because Agent Registry does not support versioning. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/register-mcp-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-agent-registry-integration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Preview: the Agent Registry integration is a product or feature subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA products and features are available "as is" and might have limited support.
- The Agent Registry sync is enabled by default; your MCP tools and server metadata are automatically synced to Agent Registry.
- Destructive: "Disabling this sync stops the injection of new MCP tools and server metadata and removes all previously synced API hub-sourced content from Agent Registry." Try it in a disposable project first.
- Known issue: when Apigee MCP proxies are imported, API hub identifies the associated OpenAPI Specification (OAS) files as MCP specs and parses them to extract MCP tools; the specification type is updated to **MCP**, but the underlying OAS file is not currently converted to the MCP specification schema. For proxies with multiple deployment revisions, only the latest deployed revision is parsed.
- Caution from the source: avoid adding sensitive data to user-defined attributes.
- Corrected from the official docs: the register block was written as `curl -X POST -H "Content-Type: application/json" ` / `-H "Authorization: ..." "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis?api_id=API_ID ` / `-d '{` with an unclosed URL quote and no `\` continuations; the attribute key and the `attribute` value were `"projects/HUB_PROJECT/locations/HUB_LOCATION/custom-attribute-1"`. The Discovery document (`GoogleCloudApihubV1Api.attributes`) says "The key is the attribute name. It will be of the format: `projects/{project}/locations/{location}/attributes/{attribute}`."
- The source also shows the Console steps for registering an API (set **API style** to **MCP** under **System attributes**, then **Register**).
- Distance: Agent Registry itself and Gemini / Agent Platform are covered by `gcp-agent-platform`; MCP in Apigee by `gcp-apigee`.
- The source writes the query parameter as `api_id`; the Discovery document names it `apiId`.

## Related

- [mcp-tools.md](./mcp-tools.md)
- [mcp-proxies.md](./mcp-proxies.md)
- [google-cloud-plugins.md](./google-cloud-plugins.md)
