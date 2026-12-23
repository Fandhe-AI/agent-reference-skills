# Inspector

The MCP Inspector is a local web app for calling a server's tools. It starts the command you give it and connects over stdio.

> **Warning**: The Inspector runs the server command on your machine. Use it only with servers you trust.

## TypeScript: run from source

```bash
npx @modelcontextprotocol/inspector npx tsx src/index.ts
```

## TypeScript: run a built server

```bash
npx @modelcontextprotocol/inspector node ./build/server.js
```

## Python

```bash
uv run mcp dev server.py
```

## Notes

- Open the URL it prints, connect, and use the **Tools** tab.
- `mcp dev` needs `npx` on your `PATH`, and works only with `MCPServer`, not the low-level `Server`.
- These commands use the newest Inspector release. Version 2.20.0 needs Node.js `^22.23.4 || ^24.22.1 || >=26.12.1`, which is newer than the SDK's own minimum.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/get-started/first-server.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/stdio.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/index.md (pinned to v2.4.1, retrieved 2026-12-23)
