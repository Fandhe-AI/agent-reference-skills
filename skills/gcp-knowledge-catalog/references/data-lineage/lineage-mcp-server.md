---
source: https://docs.cloud.google.com/knowledge-catalog/docs/use-lineage-mcp
---

# Data lineage remote MCP server

The data lineage remote MCP server lets AI applications and agents query lineage graphs, find upstream provenance, analyze downstream impact and list runs of lineage processes. It is generally available (GA, release note of December 17, 2026) and is enabled when you enable the Data Lineage API. It is a different server from the Knowledge Catalog remote MCP server (`dataplex.googleapis.com/mcp`).

## Signature / Usage

Endpoints (transport: Streamable HTTP): global `https://datalineage.googleapis.com/mcp`, regional `https://REGION-datalineage.googleapis.com/mcp`.

Grant the roles to call tools and view lineage:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:USER_EMAIL" \
    --role="roles/mcp.toolUser"
```

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member="user:USER_EMAIL" \
    --role="roles/datalineage.viewer"
```

List the tools (`tools/list` needs no authentication):

```bash
curl -X POST https://datalineage.googleapis.com/TOOLSET_ENDPOINT \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json' \
    -H 'MCP-Protocol-Version: MCP_PROTOCOL_VERSION' \
    -H 'Mcp-Method: tools/list' \
    -d '{
      "jsonrpc": "2.0",
      "id": 1,
      "method": "tools/list",
      "params": {
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "MCP_PROTOCOL_VERSION",
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": {
              "io.modelcontextprotocol/ui": {
                "mimeTypes": ["text/html;profile=mcp-app"]
              }
            }
          }
        }
      }
    }'
```

`TOOLSET_ENDPOINT` is the rest of the endpoint after the service name (for example `mcp/toolset-name`); `MCP_PROTOCOL_VERSION` is for example `2026-07-28`.

To get full process details from `search_lineage`, configure the client to send this header:

```bash
X-Goog-FieldMask: links,links.processes.process,unreachable
```

## Options / Props

### Required roles (on the project where you use the server)

| Role | Purpose | Permission named by the source |
|---|---|---|
| MCP Tool User (`roles/mcp.toolUser`) | Make MCP tool calls | `mcp.tools.call` |
| Data Lineage Viewer (`roles/datalineage.viewer`) | View lineage | `datalineage.locations.searchLinks`, `datalineage.runs.list` |

### OAuth scopes

| Scope | Access |
|---|---|
| `https://www.googleapis.com/auth/datalineage.readonly` | Read only |
| `https://www.googleapis.com/auth/datalineage.read-write` | Read and modify |

### Choosing an endpoint

| Point | Detail |
|---|---|
| Data in one region | Use that regional endpoint |
| Data in several regions | Add one server entry per regional endpoint |
| `list_runs` | Only processes in the endpoint's location; on the global endpoint send `Mcp-Param-Region` (for example `us-east4`) |
| `search_lineage` | Works on any endpoint: set `parent` to the endpoint's location and list every location to search in `locations` |

## Notes

- The source recommends a separate identity for agents that use MCP tools, so access can be controlled and monitored. IAM allow and deny policies can restrict MCP use by principal, tool read-only attribute, service or tool name and OAuth client ID.
- The MCP tools reference lists `datalineage.events.get` (entity-level), `datalineage.events.getFields` (column-level) and `datalineage.processes.get` as the permissions for `search_lineage`. They are needed on the projects where the links and processes are stored.
- Without the `X-Goog-FieldMask` header, `search_lineage` returns only process resource names for each link.
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/use-lineage-mcp (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/reference/data-lineage/mcp (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/dataplex-release-notes.xml (December 17, 2026 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [about-data-lineage.md](./about-data-lineage.md)
- [use-lineage.md](./use-lineage.md)
