---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-mcp-tools
---

# Add and Manage MCP Tools for MCP APIs

This page applies to **Apigee** and **Apigee hybrid**. MCP APIs are designed for AI agents and are registered with the **MCP** API style. You can import MCP APIs from Apigee or register them manually, then add MCP tools to an API version through the Operations API, or let API hub extract them from an MCP specification file attached to a version.

## Signature / Usage

### Add an MCP tool to an API version (REST)

Use the Create operations API (`projects.locations.apis.versions.operations.create`). The template placeholders are listed under Options / Props; this is the source's example.

```bash
curl --location 'https://apihub.googleapis.com/v1/projects/apihub-test-api/locations/us-central1/apis/apihub-test-api/versions/1/operations?api_operation_id=get-weather' \
--header "Authorization: Bearer $(gcloud auth print-access-token)" \
--header 'Content-Type: application/json; charset=utf-8' \
--data '{
    "details": {
      "description": "Fetches the current weather for a given location.",
      "documentation": {
        "externalUri": "https://www.example.com/weather"
      },
      "deprecated": false,
      "mcpTool": {
        "name": "get-weather",
        "title": "Get Weather",
        "description": "Fetches the current weather for a given location.",
        "annotations": {
          "title": "Weather Tool",
          "readOnlyHint": true,
          "destructiveHint": false,
          "idempotentHint": true,
          "openWorldHint": true,
          "additionalHints": {
            "apiProvider": "Some Weather API"
          }
        },
        "inputSchema": {
          "jsonSchema": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city and state, e.g., San Francisco, CA"
              }
            },
            "required": [
              "location"
            ]
          }
        },
        "outputSchema": {
          "jsonSchema": {
            "type": "object",
            "properties": {
              "temperature": {
                "type": "number"
              },
              "unit": {
                "type": "string"
              },
              "description": {
                "type": "string"
              }
            }
          }
        }
      }
    }
  }'
```

### Example MCP specification file

Upload this file as a specification of type **MCP Schema** to a version of an MCP API; the tools are extracted automatically.

```json
{
  "tools": [
    {
      "name": "get-weather",
      "title": "Get Weather",
      "description": "Fetches the current weather for a given location.",
      "inputSchema": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g., San Francisco, CA"
          }
        },
        "required": [
          "location"
        ]
      },
      "outputSchema": {
        "type": "object",
        "properties": {
          "temperature": {
            "type": "number"
          },
          "unit": {
            "type": "string"
          },
          "description": {
            "type": "string"
          }
        }
      },
      "annotations": {
        "title": "Weather Tool",
        "readOnlyHint": true,
        "destructiveHint": false,
        "idempotentHint": true,
        "openWorldHint": true,
        "additionalHints": {
          "apiProvider": "Some Weather API"
        }
      }
    },
    {
      "name": "send-email",
      "title": "Send Email",
      "description": "Sends an email."
    },
    {
      "name": "tool with spaces and Upper"
    }
  ],
  "resources": [],
  "prompts": [],
  "errors": []
}
```

## Options / Props

### Placeholders (Create operations request)

| Name | Description |
|---|---|
| `PROJECT` | Your Google Cloud project ID. |
| `LOCATION` | The location of your API. |
| `API_ID` | The ID of your API. |
| `VERSION_ID` | The ID of the API version. |
| `TOOL_ID` | The ID of the tool. |
| `DESCRIPTION` | A description of the tool. |
| `EXTERNAL_URI` | A URI that provides more information about the tool. |
| `TOOL_NAME` | The name of the tool. Required and must not be empty; used to generate the operation ID. |
| `TOOL_TITLE` | A human-readable title for the tool. |
| `TOOL_DESCRIPTION` | A description of what the tool does. |
| `TOOL_ANNOTATION_TITLE` | An annotation title for the tool. |
| `TOOL_ANNOTATION_CUSTOM_HINT` | A custom hint for the tool. |

### MCP specification file schema (top level)

| Property | Type | Description |
|---|---|---|
| `tools` | array | Required. A list of tool objects. |
| `resources` | array | Optional array of resource objects; the parser does not strictly define their content. |
| `prompts` | array | Optional array of prompt objects; the parser does not strictly define their content. |
| `errors` | array | Optional array of error objects; the parser does not strictly define their content. |

### Tool object properties

| Property | Type | Description |
|---|---|---|
| `name` | string | Required, must not be empty; used to generate the operation ID. |
| `title` | string | Optional human-readable title. |
| `description` | string | Optional description of what the tool does. |
| `inputSchema` | object | Optional JSON Schema object for the input parameters; any valid JSON object. |
| `outputSchema` | object | Optional JSON Schema object for the output structure; any valid JSON object. |
| `annotations` | object | Optional. Properties: `title` (string), `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint` (boolean hints), `additionalHints` (map of string key-value hints). No other annotation properties are allowed. |

### Specification upload rules

| Rule |
|---|
| Specification ID: 4-500 characters; uppercase letters (A-Z), lowercase letters (a-z), numbers (0-9) and hyphens (-); the full resource name `projects/PROJECT/locations/LOCATION/apis/API_ID/versions/VERSION_ID/specs/SPEC_ID` is limited to 1000 characters. |
| Specification file type: **MCP Schema**; a valid JSON file with a `tools` array. |
| Tools without a `name` field are ignored while parsing. |
| Tool `name` must be unique; if duplicates are found, the tool with the last instance of the duplicate `name` is used. |
| Do not select **Restrict upload of spec file containing errors**: selecting it may prevent the specification file from being uploaded due to current validation limitations. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-mcp-tools (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Private Preview, MCP in Apigee: extracting MCP tools from Apigee MCP proxies is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- API hub automatically imports all MCP proxies created in your associated Apigee organization, registers them with the **MCP** API style and parses their specification files to extract tools (**API hub > APIs**, select an API and a version, **MCP Tools** section).
- Known issue: when Apigee MCP proxies are imported, API hub identifies the associated OpenAPI Specification (OAS) files as MCP specs and parses them; the specification type is updated to **MCP**, but the underlying OAS file is not currently converted to the MCP specification schema.
- For Apigee MCP proxies with multiple deployment revisions, API hub only parses MCP tools from the latest deployed revision; tools from earlier revisions are not available or supported.
- The source also shows the REST request template (same body with placeholders), the full JSON schema block of the specification file, and the Console steps for **Add specification**.
- Distance: MCP proxies and policies in Apigee are covered by `gcp-apigee`; the MCP protocol itself is not described here.
- The source writes the query parameter as `api_operation_id`; the Discovery document names it `apiOperationId`.
- ID characters: the Discovery document's `specId` parameter (`projects.locations.apis.versions.specs.create`) says "This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}`, its length is limited to 1000 characters and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `spec_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "its length is limited to 1000 characters and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above says "uppercase letters (A-Z), lowercase letters (a-z), numbers (0-9) and hyphens (-)", without `_`, which the proto comment includes.

## Related

- [mcp-apis.md](./mcp-apis.md)
- [mcp-proxies.md](./mcp-proxies.md)
