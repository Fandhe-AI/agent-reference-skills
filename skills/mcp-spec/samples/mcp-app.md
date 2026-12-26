---
source: https://modelcontextprotocol.io/extensions/apps/build
---

# MCP App

Server registers a tool linked to a `ui://` resource that serves bundled HTML; the UI uses the `App` class to talk to the host.

```bash
npm install @modelcontextprotocol/ext-apps @modelcontextprotocol/server @modelcontextprotocol/node @modelcontextprotocol/express express cors
npm install -D typescript vite vite-plugin-singlefile @types/express @types/cors tsx
```

`server.ts`:

Adapted (not in the official docs): the server binds to `127.0.0.1` only, and `cors()` plus a check before `originValidation` accept only the full origins in `allowedOrigins`; add the origin of each browser host that must call the server.

```typescript
// server.ts
console.log("Starting MCP App server...");

import { originValidation } from "@modelcontextprotocol/express";
import { toNodeHandler } from "@modelcontextprotocol/node";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import {
  registerAppTool,
  registerAppResource,
  RESOURCE_MIME_TYPE,
} from "@modelcontextprotocol/ext-apps/server";
import cors from "cors";
import express from "express";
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

`src/mcp-app.ts` (UI side):

```typescript
// src/mcp-app.ts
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

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/aa5ff743903c20d5e6af50f16eeb0418705ea063/docs/extensions/apps/build.mdx (`main` commit `aa5ff74`, retrieved 2026-12-26; unversioned site path `/extensions/`). The tutorial also shows `mcp-app.html`, `package.json`, `tsconfig.json` and `vite.config.ts` (Vite with `vite-plugin-singlefile` bundles the UI into one HTML file); see the source URL.
- Change from the official tutorial: a `127.0.0.1` bind, a `cors()` allowlist and a full-origin check (403 on mismatch) were added to match the localhost-bind SHOULD and the Origin-validation MUST in the spec (basic/transports/streamable-http, Security Warning). The tutorial itself uses `cors()` with no options and `originValidation(["localhost", "claude.ai"])`. In `@modelcontextprotocol/express` 2.0.3, `originValidation` compares only the hostname of the `Origin` header (checked in the published package, https://registry.npmjs.org/@modelcontextprotocol/express/2.0.3, retrieved 2026-12-26). Neither check is authentication: a request without an `Origin` header passes both.
- The UI resource is rendered in a secure iframe with a deny-by-default CSP; unbundled assets require CSP configuration.
- MCP Apps (official extension: `ui://` resources, `_meta.ui.resourceUri`, `@modelcontextprotocol/ext-apps`) is distinct from the OpenAI Apps SDK (`window.openai`, ChatGPT-specific `_meta`), covered by openai-apps-sdk.
- Tutorial code is otherwise reproduced as published; SDK protocol-version support is not stated in the source.
