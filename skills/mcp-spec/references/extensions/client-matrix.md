---
source: https://modelcontextprotocol.io/extensions/client-matrix
---

# Extension Client Matrix

Community-maintained matrix of which MCP clients implement which official extensions. Extensions are always opt-in: a client only uses an extension if both client and server declare support in the `extensions` field of their capabilities.

## Signature / Usage

Declare support in the `extensions` field of the `io.modelcontextprotocol/clientCapabilities` sent in each request's `_meta`, and read the server's `extensions` from its `server/discover` response:

```json
{
  "_meta": {
    "io.modelcontextprotocol/clientCapabilities": {
      "extensions": {
        "io.modelcontextprotocol/oauth-client-credentials": {}
      }
    }
  }
}
```

### Extension identifiers

| Extension | Identifier | Description |
| --- | --- | --- |
| MCP Apps | `io.modelcontextprotocol/ui` | Interactive HTML interfaces rendered inline in the conversation |
| OAuth Client Credentials | `io.modelcontextprotocol/oauth-client-credentials` | Machine-to-machine auth without interactive user login |
| Enterprise-Managed Authorization | `io.modelcontextprotocol/enterprise-managed-authorization` | Centralized access control via enterprise IdP |
| Skills over MCP | `io.modelcontextprotocol/skills` | Discover skills and read their instructions and supporting files |
| Tasks | `io.modelcontextprotocol/tasks` | Asynchronous task execution for long-running operations |
| Events | `io.modelcontextprotocol/events` | Subscribe to upstream events and receive them by poll, push or webhook |

## Options / Props

### Host applications

Apps where people use MCP servers directly, such as chat assistants, IDEs and coding agents.

| Client | MCP Apps | Client Credentials | Enterprise Auth | Skills | Tasks | Events |
| --- | --- | --- | --- | --- | --- | --- |
| Claude (web) | yes | - | - | yes | yes | - |
| Claude Desktop | yes | - | - | - | - | - |
| Claude Code | - | - | - | yes | yes | Poll, push |
| VS Code GitHub Copilot | yes | - | - | yes | - | - |
| Microsoft 365 Copilot | yes | - | - | - | - | - |
| Goose | yes | - | - | - | - | - |
| ChatGPT | yes | - | - | Partial | - | Webhook |
| Cursor | yes | - | - | - | - | - |
| Kiro | Partial | yes | yes | yes | yes | - |
| Glean | yes | - | yes | yes | yes | - |
| OpenCode | - | - | - | yes | - | Push |
| Hermes Agent | - | - | - | - | - | Webhook |
| OpenClaw | - | - | - | - | - | Webhook |
| Paperclip | yes | yes | - | yes | yes | - |
| Cherry Studio | Partial | - | - | Partial | - | - |
| Docker Agent | - | - | - | yes | yes | Push |

### Developer tools

Tools for building, testing and debugging MCP servers.

| Client | MCP Apps | Client Credentials | Enterprise Auth | Skills | Tasks | Events |
| --- | --- | --- | --- | --- | --- | --- |
| Postman | yes | - | - | - | - | yes |
| MCPJam | yes | - | - | yes | yes | yes |
| MCP Inspector | yes | - | yes | yes | yes | yes |
| mcpc MCP CLI | - | yes | yes | yes | - | - |

### Frameworks and SDKs

Libraries for building your own MCP client or agent.

| Client | MCP Apps | Client Credentials | Enterprise Auth | Skills | Tasks | Events |
| --- | --- | --- | --- | --- | --- | --- |
| MCP TypeScript SDK | Via ext-apps | yes | yes | yes | yes | yes |
| MCP Python SDK | - | yes | yes | yes | - | - |
| MCP C# SDK | - | - | yes | yes | yes | - |
| MCP Go SDK | - | Partial | yes | - | - | - |
| MCP Rust SDK | - | yes | yes | yes | yes | - |
| MCP Ruby SDK | - | yes | yes | yes | yes | - |
| MCP Swift SDK | Partial | yes | yes | yes | yes | - |
| MCP Java SDK | - | - | - | - | - | - |
| MCP PHP SDK | - | yes | yes | - | - | - |
| MCP Kotlin SDK | - | - | - | - | - | - |
| fast-agent | - | - | - | yes | yes | Poll, push |
| mcp-use | yes | - | - | yes | - | Poll, webhook |
| Eve | - | - | - | - | - | Webhook |
| Mastra | yes | - | - | yes | yes | yes |
| FastMCP | - | - | - | yes | yes | yes |
| Microsoft Agent Framework | - | - | - | Partial | Partial | - |
| Strands Agents | - | Partial | - | - | yes | - |

### Platforms and gateways

Platforms that manage or route connections between MCP clients and servers.

| Client | MCP Apps | Client Credentials | Enterprise Auth | Skills | Tasks | Events |
| --- | --- | --- | --- | --- | --- | --- |
| Archestra.AI | yes | - | yes | yes | - | - |
| agentgateway | yes | - | yes | yes | yes | - |
| ToolHive | - | - | - | yes | - | - |

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/aa5ff743903c20d5e6af50f16eeb0418705ea063/docs/extensions/client-matrix.mdx (`main` commit `aa5ff74`, retrieved 2026-12-26; unversioned site path `/extensions/`). The list is community-maintained; "yes" corresponds to a check mark in the source table and "-" to an empty cell. Implementation links are on the source page.
- An Events entry that names delivery modes means the client supports only those modes out of poll, push and webhook; clients marked with a check support all three. Most of these implementations predate SEP-3415 reaching Final and track the draft specification.
- Auth extension support is tracked separately from the core MCP authorization features (DCR, CIMD); check each extension's specification and the ext-auth repository for the latest status.
- Steps to add extension support to a client: review the extension specification (ext-auth / ext-apps repositories), declare support in `_meta` and read the server's `extensions` from `server/discover`, implement the extension's protocol requirements, then submit a PR to update the matrix.

## Related

- [Extensions Overview](./extensions-overview.md)
- [MCP Apps](./mcp-apps.md)
- [OAuth Client Credentials](./oauth-client-credentials.md)
- [Enterprise-Managed Authorization](./enterprise-managed-authorization.md)
