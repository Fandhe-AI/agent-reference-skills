---
source: https://modelcontextprotocol.io/extensions/apps/build
---

# Build an MCP App

Server-side and UI-side API surface used in the official MCP Apps quickstart (`@modelcontextprotocol/ext-apps`). Step-by-step project setup is in the samples.

## Signature / Usage

Server: register a tool with `_meta.ui.resourceUri` and a resource that serves the bundled HTML.

```typescript
import { originValidation } from "@modelcontextprotocol/express";
import { toNodeHandler } from "@modelcontextprotocol/node";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import {
  registerAppTool,
  registerAppResource,
  RESOURCE_MIME_TYPE,
} from "@modelcontextprotocol/ext-apps/server";
import fs from "node:fs/promises";
import path from "node:path";

// The ui:// scheme tells hosts this is an MCP App resource.
// The path structure is arbitrary; organize it however makes sense for your app.
const resourceUri = "ui://get-time/mcp-app.html";

// Called once per request, so concurrent requests don't share a server
function createServer() {
  const server = new McpServer({
    name: "My MCP App Server",
    version: "1.0.0",
  });

  // Register the tool that returns the current time
  registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      _meta: { ui: { resourceUri } },
    },
    async () => {
      const time = new Date().toISOString();
      return {
        content: [{ type: "text", text: time }],
      };
    },
  );

  // Register the resource that serves the bundled HTML
  registerAppResource(
    server,
    resourceUri,
    resourceUri,
    { mimeType: RESOURCE_MIME_TYPE },
    async () => {
      const html = await fs.readFile(
        path.join(import.meta.dirname, "dist", "mcp-app.html"),
        "utf-8",
      );
      return {
        contents: [
          { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
        ],
      };
    },
  );

  return server;
}
```

Expose it over HTTP. `createMcpHandler` calls `createServer` once per request, and `originValidation` rejects browser requests whose hostname is not listed.

Adapted (not in the official docs): the server binds to `127.0.0.1` only, and `cors()` plus a check before `originValidation` accept only the full origins in `allowedOrigins`; add the origin of each browser host that must call the server.

```typescript
import cors from "cors";
import express from "express";

// Expose the MCP server over HTTP
const expressApp = express();
const allowedOrigins = ["http://localhost:3001"];
expressApp.use(cors({ origin: allowedOrigins }));
expressApp.use((req, res, next) => {
  const origin = req.headers.origin;
  if (origin && !allowedOrigins.includes(origin)) {
    res.status(403).end();
    return;
  }
  next();
});
// Reject browser requests from any other site
expressApp.use(originValidation(["localhost", "claude.ai"]));
expressApp.use(express.json());

const handler = toNodeHandler(createMcpHandler(createServer));
expressApp.all("/mcp", (req, res) => void handler(req, res, req.body));

expressApp.listen(3001, "127.0.0.1", (err) => {
  if (err) {
    console.error("Error starting server:", err);
    process.exit(1);
  }
  console.log("Server listening on http://localhost:3001/mcp");
});
```

UI: use the `App` class to talk to the host.

```typescript
import { App } from "@modelcontextprotocol/ext-apps";

const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

const app = new App({ name: "Get Time App", version: "1.0.0" });

// Establish communication with the host
app.connect();

// Handle the initial tool result pushed by the host
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Proactively call tools when users interact with the UI
getTimeBtn.addEventListener("click", async () => {
  const result = await app.callServerTool({
    name: "get-time",
    arguments: {},
  });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `registerAppTool` | function | Registers a tool with the `_meta.ui.resourceUri` field; the UI is fetched and rendered when the host calls the tool, and the result is passed to it on arrival. |
| `registerAppResource` | function | Serves the bundled HTML when the host requests the UI resource. |
| `RESOURCE_MIME_TYPE` | constant | MIME type for the UI resource. |
| `resourceUri` | string | `ui://` URI; the path structure is arbitrary. |
| `app.connect()` | method | Establishes communication with the host; call once at initialization. |
| `app.ontoolresult` | callback | Fires when the host pushes a tool result to the app. |
| `app.callServerTool()` | method | Lets the app proactively call tools on the server; each call is a round-trip. |

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/aa5ff743903c20d5e6af50f16eeb0418705ea063/docs/extensions/apps/build.mdx (`main` commit `aa5ff74`, retrieved 2026-12-26; unversioned site path `/extensions/`). Signatures are as shown in the quickstart; the full SDK reference is on the ext-apps docs site and is not reproduced here.
- Prerequisite: Node.js 20 or higher. The UI is rendered in a secure iframe with a deny-by-default CSP; bundle assets into the HTML (the tutorial uses `vite-plugin-singlefile`) or configure CSP.
- Runtime caveat: the upstream snippet uses `import.meta.dirname`, which is only available from Node.js 20.11 / 21.2; on earlier 20.x releases use `path.dirname(fileURLToPath(import.meta.url))` (from `node:url`) instead.
- As published, the tutorial uses `cors()` with no options and relies on `originValidation`, which in `@modelcontextprotocol/express` 2.0.3 compares only the hostname of the `Origin` header (checked in the published package, https://registry.npmjs.org/@modelcontextprotocol/express/2.0.3, retrieved 2026-12-26); the full-origin allowlist above is an addition. Neither check is authentication: a request without an `Origin` header passes both.
- In the sample, `app.callServerTool()` is called from a user interaction (click) after `app.connect()`; `app.ontoolresult` is registered before the host pushes the initial tool result.
- The `App` class additionally provides methods for logging, opening URLs, and updating the model's context with structured data.
- Testing requires a host that supports MCP Apps (e.g., Claude via a custom connector, or the ext-apps `basic-host` example). For a custom connector through a tunnel, append `/mcp` to the tunnel URL.
- Distance from OpenAI Apps SDK: this is the MCP Apps extension (`ui://` resources, `registerAppTool` from `@modelcontextprotocol/ext-apps`), not the OpenAI Apps SDK (`window.openai`, ChatGPT-specific `_meta`); see the openai-apps-sdk skill.
- The quickstart also describes a `create-mcp-app` agent skill for coding agents; that is coding-assistant guidance, not a protocol feature (see anthropic-claude-code-extend for the SKILL.md format).

## Related

- [MCP Apps](./mcp-apps.md)
- [Extensions Overview](./extensions-overview.md)
