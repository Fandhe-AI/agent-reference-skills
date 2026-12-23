---
source: https://modelcontextprotocol.io/extensions/overview
---

# Extensions Overview

MCP extensions are optional additions to the specification that define capabilities beyond the core protocol. They may be modular (e.g., authentication), specialized (industry-specific logic), or experimental (incubated for potential core inclusion).

## Signature / Usage

Extensions are identified by an _extension identifier_ with the format `{vendor-prefix}/{extension-name}`, e.g. `io.modelcontextprotocol/oauth-client-credentials`. Clients advertise support in `_meta["io.modelcontextprotocol/clientCapabilities"]` within each request:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "get_weather",
    "arguments": {
      "location": "New York"
    },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/ui": {
            "mimeTypes": ["text/html;profile=mcp-app"]
          }
        }
      },
      "io.modelcontextprotocol/clientInfo": {
        "name": "ExampleClient",
        "version": "1.0.0"
      }
    }
  }
}
```

Servers advertise extension support in the `server/discover` response:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "resultType": "complete",
    "supportedVersions": ["2026-07-28"],
    "capabilities": {
      "tools": {},
      "extensions": {
        "io.modelcontextprotocol/ui": {}
      }
    },
    "_meta": {
      "io.modelcontextprotocol/serverInfo": {
        "name": "ExampleServer",
        "version": "1.0.0"
      }
    },
    "ttlMs": 3600000,
    "cacheScope": "public"
  }
}
```

Each extension specifies the schema of its settings object; an empty object indicates no settings.

### Official extensions

| Extension | Repository | Stage | Description |
| --- | --- | --- | --- |
| OAuth Client Credentials | `modelcontextprotocol/ext-auth` | Stable | OAuth 2.0 client credentials flow for machine-to-machine authentication. |
| Enterprise-Managed Authorization | `modelcontextprotocol/ext-auth` | Stable | Framework for enterprise environments requiring centralized access control. |
| MCP Apps | `modelcontextprotocol/ext-apps` | Stable | Allows MCP Servers to display interactive UI elements (charts, forms, video players) inline within conversations. |
| MCP Tasks | `modelcontextprotocol/ext-tasks` | Beta, to Core | Asynchronous task execution for long-running operations, with polling, mid-flight input, and durable handles. |
| Skills over MCP | `modelcontextprotocol/ext-skills` | Beta, destination not yet stated | Discover workflow instructions and read supporting files through MCP resources. |
| Server Cards | `modelcontextprotocol/ext-server-card` | Beta, destination not yet stated | Lets clients discover a server's metadata before connecting to it. |
| Events | `modelcontextprotocol/ext-events` | Beta, destination not yet stated | Subscribe to upstream events and receive them by polling, push or webhook. |

### Extension lifecycle stages

| Stage | Protocol changes | Changes approved by | Entry | What implementers can expect |
| --- | --- | --- | --- | --- |
| Experimental | Any change, at any time, without notice | Extension Maintainer | An Extension Maintainer adds it, or any Maintainer creates an `experimental-ext-` repository | Nothing. The design may change or disappear. |
| Beta | Any change, with breaking changes expected to be rare | Extension Maintainer | Extensions Track SEP | Real usage is welcome. Breaking changes are documented. |
| Stable | Only with a new core protocol revision | Extension Maintainer | Second Extensions Track SEP | Behavior is fixed within a protocol revision. |

### Initialization-based versions (`2025-11-25` and earlier)

Many SDKs, clients, and servers negotiate extensions during the `initialize` handshake, using `params.capabilities.extensions` in the request and `result.capabilities.extensions` in the response.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-11-25",
    "capabilities": {
      "elicitation": {},
      "extensions": {
        "io.modelcontextprotocol/ui": {
          "mimeTypes": ["text/html;profile=mcp-app"]
        }
      }
    },
    "clientInfo": {
      "name": "ExampleClient",
      "version": "1.0.0"
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2025-11-25",
    "capabilities": {
      "tools": {},
      "extensions": {
        "io.modelcontextprotocol/ui": {}
      }
    },
    "serverInfo": {
      "name": "ExampleServer",
      "version": "1.0.0"
    }
  }
}
```

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/extensions/overview.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/extensions/`).
- Official extensions use the `io.modelcontextprotocol` vendor prefix and live in repositories with the `ext-` prefix in the Model Context Protocol GitHub organization. One repository can hold several related extensions; the spec directory shows the stage (`specification/experimental/`, `beta/`, `stable/`; promoted or ended ones move to `archived/`). Repositories that predate the lifecycle are still moving to this layout, so the table above is the reference for each stage. Third-party extensions should use a reversed domain name they own as the vendor prefix (e.g., `com.example/my-extension`).
- An Experimental extension lives under `specification/experimental/` in an `ext-` repository or in its own `experimental-ext-` repository. It needs a Working Group or Interest Group, `experimental-ext-` repositories and published packages must indicate the experimental status, implementers should pin to a tag or commit, and Core Maintainers can archive or remove it.
- An extension starts as Experimental and must pass through Beta unless the Core Maintainers waive that by a recorded vote. From Beta it either becomes Stable or is promoted to Core by a Standards Track SEP (a Stable extension can also be promoted later). The identifier does not change when the stage changes.
- Process: prototype, propose Beta (Extensions Track SEP stating the intended destination), at least one reference implementation in an official SDK before review, Core Maintainer review, move to `specification/beta/`, keep a public list of implementations and feedback, then a second Extensions Track SEP to Stable (two independent interoperating implementations, one client-side and one server-side, plus a conformance scenario) or a Standards Track SEP into the core. See SEP-3392.
- Extension specifications need to use RFC 2119 language, and need an associated working group or interest group and at least one Extension Maintainer in the repository's `MAINTAINERS.md`.
- SDKs can choose to implement extensions; it is not required for protocol conformance. Extensions are always disabled by default and require explicit opt-in from the developer, at every stage.
- Changes are approved by Extension Maintainers (stage changes need a Core Maintainer). Experimental: anything at any time. Beta: prefer additive changes; breaking changes should be rare, batched, announced in the group first and recorded in a changelog. Stable: revisions keyed to core protocol revisions (e.g. `specification/stable/<name>/2026-07-28/`), published revisions are immutable, and changes accumulate in `draft/` until a new core revision.
- Breaking changes keep the identifier; a new one (e.g. `.../my-extension-v2`) is used only when old and new behavior must coexist under one protocol revision. An Experimental or Beta extension making a breaking change should add or increment a `revision` string in its settings; an absent `revision` means the initial one, and a peer receiving an unknown `revision` should not enable the extension. Breaking changes include removing or renaming fields, changing field types, altering semantics and adding required fields.
- Promotion to Core in revision R: the feature is core behavior for requests declaring R or later; for earlier revisions the extension's final revision still applies, so clients supporting them should keep advertising it.
- Extensions became an official part of the protocol in `2026-07-28`. In earlier versions the `extensions` field is not part of the published schemas and supporting it is not required; if the other side omits it, treat the extension as unsupported.
- Graceful degradation: if one side does not support an extension, the supporting side either falls back to core protocol behavior or rejects the request with an appropriate error if the extension is mandatory.
- This skill covers the protocol and its official extensions; host-side configuration and SDK usage live in the host skills (anthropic-claude-code-extend, anthropic-api-tools-mcp, openai-agents, openai-apps-sdk).

## Related

- [Extension Client Matrix](./client-matrix.md)
- [MCP Apps](./mcp-apps.md)
- [Tasks Extension](./tasks.md)
- [Authorization Extensions](./auth-extensions.md)
- [Skills Extension](./skills.md)
- [Events Extension](./events.md)
