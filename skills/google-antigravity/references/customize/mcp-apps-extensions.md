---
source: https://antigravity.google/docs/mcp-apps
---

# MCP Apps: Antigravity entrypoints, file viewers, host actions, and limits

The `com.google.antigravity/ui` extension: entrypoints for side panel, full page, and custom file viewers; file read/write; additional host actions; host limits.

## Signature / Usage

```json
// Tool 1: model-callable side panel + full-page view
{
  "_meta": {
    "ui": { "resourceUri": "ui://acme-cloud/deployments.html" },
    "com.google.antigravity/ui": {
      "entrypoints": [
        { "type": "aux_pane", "title": "Acme Deployments" },
        { "type": "global", "title": "Acme Deployments" }
      ]
    }
  }
}

// Tool 2: separate host-invoked custom file viewer
{
  "_meta": {
    "ui": { "resourceUri": "ui://acme-cloud/topology-viewer.html" },
    "com.google.antigravity/ui": {
      "entrypoints": [
        { "type": "file", "title": "Acme Topology Viewer", "extensions": [".acmetopo", ".jsonc"] }
      ]
    }
  }
}
```

## Options / Props

Entrypoint types:

| Type | Extra fields | Host behavior |
| --- | --- | --- |
| `aux_pane` | `title` (optional `string`), `tabKey` (optional `"resourceUri"`) | Auto-opens beside the active conversation when called by the agent; manual menu launches pass `{}`. Does not render inline. One tab per `(server, tool)` by default; the optional `tabKey` field (`"resourceUri"`) lets multiple tools pointing to the same `ui://` resource share and update one tab in place. |
| `global` | `title` (optional `string`) | Opens full-width from **Plugins** in the left sidebar with `{}`. Does not render inline. |
| `file` | `title` (optional `string`), `extensions` (**required** `string[]`) | Always hidden from the model regardless of `visibility`. Extensions are normalized to lowercase with a leading dot. First enabled server claiming an extension wins. |

Host limits:

| Limit | Value | Notes |
| --- | --- | --- |
| **HTML and file size** | `10 MiB` | Applies to `ui://` HTML documents and `antigravity-file://` reads and writes. |
| **Persisted tool result** | `1 MiB` | `CallToolResult` payloads stored on trajectory steps; load larger datasets through an app-only tool. |
| **Concurrent `tools/call`** | `4` per view | Scoped strictly to the view's owning MCP server; in-flight calls abort on close. |
| **Hidden background frames** | `5` (LRU) | Hidden `aux_pane` and `global` frames stay mounted in memory up to the 5-frame cap. |
| **Inline card height** | `150 px` fallback, `800 px` max | Falls back to `150 px` if no `size-changed` arrives within `100 ms`; taller views scroll internally. |
| **Teardown** | No notification | Antigravity does not send `ui/resource-teardown` on close; persist edits eagerly. |
| **Isolation and CSP** | Default-deny | Isolated iframe with no persistent browser storage. Allowlist bare origins only in resource `_meta.ui.csp`, and prefer `tools/call` over `connectDomains`. |

## Notes

- Available on: Antigravity App. During MCP `initialize`, the App advertises `com.google.antigravity/ui` (`{"entrypoints": ["aux_pane", "global", "file"], "tabKeys": ["resourceUri"]}`) alongside `io.modelcontextprotocol/ui`.
- Add `_meta["com.google.antigravity/ui"].entrypoints` on a tool that also declares a valid `ui://` `resourceUri`. Keep `file` entrypoints on their own separate tool: any tool with a `file` entrypoint is unconditionally hidden from the model and receives `{"file": {"name", "resourceUri"}}` rather than `{}`.
- Custom file viewers and editors: when a user opens a matching file, Antigravity invokes the tool with a per-view opaque URI (`{"file": {"name": "bracket.stl", "resourceUri": "antigravity-file://<uuid>/bracket.stl"}}`) without exposing the raw filesystem path. Read: send `resources/read` for that exact `resourceUri`; Antigravity answers directly (without calling your server) with a base64 `blob` (`application/octet-stream`, max 10 MiB). Write (local files only): check `hostContext["com.google.antigravity/resources"]?.write` before enabling save controls; when present, send `com.google.antigravity/resources/write` with `{ uri, text }` (UTF-8) or `{ uri, blob }` (base64), capped at 10 MiB.
- Additional host actions: open a file in the side panel by calling `app.request()` with method `com.google.antigravity/toggle-aux-pane` and params `{ "tabType": "fileView", "uri": "file:///path/to/file" }` (handle JSON-RPC `-32601` on hosts without this extension); start a background conversation by passing `_meta: { "com.google.antigravity/message": { "target": "new" } }` in `ui/message` (`app.sendMessage()`).
- Iterating on local plugins: Antigravity namespaces plugin servers as `<plugin-name>_<server-key>` and falls back to its bundled Node.js runtime only when `"command": "node"`. Side panel, full-page, and file viewer views fetch `ui://` resources fresh on every open, so HTML edits apply when you close and reopen a view; inline views reuse a cached copy for about 30 seconds across remounts. After editing local `stdio` server code, restart it from **Plugins** > **Installed** > select plugin > **MCP** > **More actions** (`⋮`) > **Restart**.
- The `//` comment lines in the example are part of the official snippet and make it illustrative rather than strict JSON.
- Source: https://antigravity.google/docs/mcp-apps (retrieved 2026-12-26)

## Related

- [mcp-apps.md](./mcp-apps.md)
- [mcp.md](./mcp.md)
