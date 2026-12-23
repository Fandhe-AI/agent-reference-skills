---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/index.md
---

# MCP TypeScript SDK

The **Model Context Protocol** (MCP) is an open standard that connects AI applications to the systems where your data and tools live. You write a **server** that exposes tools, resources, and prompts; any MCP **host** — Claude Code, VS Code, Cursor, your own application — connects to it and lets a model use them. The protocol is defined by [the MCP specification](https://modelcontextprotocol.io/specification/latest); this SDK is its TypeScript implementation, on Node.js, Bun, and Deno.

## Signature / Usage

A complete server is one file:

```ts
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

serveStdio(() => {
    const server = new McpServer({ name: 'weather', version: '1.0.0' });

    server.registerTool(
        'get-forecast',
        {
            description: 'Get the weather forecast for a city',
            inputSchema: z.object({ city: z.string() })
        },
        async ({ city }) => ({
            content: [{ type: 'text', text: `Sunny in ${city} all week.` }]
        })
    );

    return server;
});
```

Any MCP host that launches this program lists and calls `get-forecast`; the SDK validates every call against that `z.object(...)` schema before your handler runs. [Build a server](./first-server.md) installs the packages and runs it end to end.

### Pick a path

- Expose your API or data to AI applications → **[Build a server](./first-server.md)**
- Build an application that talks to MCP servers → **[Build a client](./first-client.md)**
- Drop MCP into the app you already run → **[Express](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/express.md)** · **[Hono](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/hono.md)** · **[Fastify](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/fastify.md)** · **[Workers](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/web-standard.md)**

For exact signatures, go to the [API reference](https://ts.sdk.modelcontextprotocol.io/v2/api/).

### Examples

Looking for code that shows how to do something specific? Browse the [example library](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/examples) — every example is a complete client–server pair that CI runs on every pull request, so they stay correct as the SDK changes.

[`cli-client/`](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/examples/cli-client) and [`todos-server/`](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/examples/todos-server) are the reference pair — a full LLM chat host and the server it drives — if you want to see everything working together in one place.

## Notes

- **Info (v2)**: This is the documentation for **v2** of the SDK, the stable release line implementing the [2026-07-28 spec](https://modelcontextprotocol.io/specification/2026-07-28).
- Editorial note: the upstream Examples page is merged here as "Examples".
- Omitted: the Recap section; the "Coming from v1" link in "Pick a path" (migration is out of scope here); the request to report issues and the v1 documentation pointer; the request to suggest a new example.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/index.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/get-started/examples.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Build your first server](./first-server.md)
- [Build your first client](./first-client.md)
- [Packages and subpath exports](./packages.md)
