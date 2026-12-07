---
source: https://antigravity.google/docs/mcp-apps
---

# MCP Apps

Let an MCP tool ship an interactive HTML interface (`ui://` resource) alongside plain-text model output, rendered in the Antigravity App.

## Signature / Usage

```prompt
/mcp-app-development Build an MCP App plugin for Antigravity that tracks release checklist items inline in chat and in a side panel board using @modelcontextprotocol/ext-apps.
```

## Options / Props

Where MCP Apps appear:

| Surface | Declared with | How it opens and behaves |
| --- | --- | --- |
| **Inline in chat** | `_meta.ui.resourceUri` | Replaces the collapsed MCP tool step card directly in the conversation stream. Auto-resizes up to `800 px` (`150 px` fallback). Tools with `aux_pane` or `global` entrypoints do not render inline. |
| **Side panel** (`aux_pane`) | `aux_pane` entrypoint | Opens beside the conversation when the agent finishes calling the tool, from **Open in side pane**, or from **Overview** > **Plugins**, the side panel **`+`** menu, or **More actions** (`⋯`) > **Plugins**. One tab per `(server, tool)`. Manual launches pass `{}`; repeat agent calls update the open tab in place. |
| **Full page** (`global`) | `global` entrypoint | Opens full-width outside any conversation from **Plugins** in the left sidebar. Manual launch passes `{}`. Conversation-only capabilities (`message`, `updateModelContext`) are omitted. |
| **File viewer** (`file`) | `file` entrypoint | Replaces the built-in viewer for files matching a claimed extension. Uses the plugin's `logo` as the tab icon, stays hidden from the model regardless of `visibility`, and receives `{"file": {"name", "resourceUri"}}`. |
| **Antigravity CLI** (`agy`) | `mcp_config.json` | Connects to `<plugin>_<server>` through `/mcp` with no iframe rendering. Ignores `_meta.ui.visibility` (exposing all listed tools to the model, including `visibility: ["app"]` helpers and `file` entrypoint tools) and reads plain-text `content` directly. |

## Notes

- Available on: Antigravity App. Interactive `ui://` views render in the Antigravity App (`v2.34.0+`) when the client advertises `capabilities.extensions["io.modelcontextprotocol/ui"]` during MCP `initialize`. On the CLI, IDE, and other non-UI MCP clients the plugin connects and runs its tools as plain-text MCP tools without mounting iframes. Always return clear plain-text `content` alongside `structuredContent`.
- Antigravity implements the open MCP Apps specification (`io.modelcontextprotocol/ui`) and adds Antigravity-specific entrypoints (`com.google.antigravity/ui`) for side panel, full-page, and file viewer surfaces. Specification, iframe bridge lifecycle, theming tokens, and SDK reference: https://modelcontextprotocol.io/extensions/apps/overview and https://apps.extensions.modelcontextprotocol.io/api/.
- Every MCP App comes from a plugin or MCP server that you install or build.
- Use MCP Apps for reusable tool or plugin UIs backed by a live MCP server, side panel views, or custom file viewers. Use `/generative_ui` for one-off diagrams, charts, or prototypes generated for a single conversation.
- Build by hand: (1) follow the MCP Apps specification and `@modelcontextprotocol/ext-apps` API reference to bundle a single-file `ui://` HTML resource (`text/html;profile=mcp-app`) and link it from `_meta.ui.resourceUri`; (2) package the server inside a plugin with `mcp_config.json` at the plugin root (using `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` for local `stdio` servers, or `serverUrl` for remote Streamable HTTP servers); (3) validate and install locally with `agy plugin validate <path> --strict` and `agy plugin install <path>`.
- MCP Apps are an Antigravity feature layered on the MCP protocol (mcp-spec); they are not Claude Code, OpenAI Codex, OpenCode, or Gemini CLI features (anthropic-claude-code-extend, openai-codex, opencode-usage, google-gemini-cli). The ChatGPT Apps SDK is a different product (openai-apps-sdk).
- Source: https://antigravity.google/docs/mcp-apps (retrieved 2026-12-07)

## Related

- [mcp-apps-extensions.md](./mcp-apps-extensions.md)
- [mcp.md](./mcp.md)
- [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md)
