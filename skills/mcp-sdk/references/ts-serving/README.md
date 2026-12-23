# ts-serving

TypeScript SDK v2 (`@modelcontextprotocol/*`). This is not the Python SDK (`mcp`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| Serve over stdio | `serveStdio` factory, stderr logging, Inspector, clean shutdown | [stdio.md](./stdio.md) |
| Serve over HTTP | `createMcpHandler`, per-request factory, mounting, Host / Origin checks, `authInfo`, response shape | [http.md](./http.md) |
| Serve with Express | `createMcpExpressApp` mount, DNS rebinding protection, auth forwarding | [express.md](./express.md) |
| Serve with Hono | `createMcpHonoApp` mount, `parsedBody`, DNS rebinding protection | [hono.md](./hono.md) |
| Serve with Fastify | `createMcpFastifyApp` mount, DNS rebinding protection, auth forwarding | [fastify.md](./fastify.md) |
| Serve on web-standard runtimes | `export default handler` on Workers / Deno / Bun, Host / Origin guards | [web-standard.md](./web-standard.md) |
| Sessions, state, and scaling | Sessions, `EventStore` resumability, multi-node `ServerEventBus`, serverless | [sessions-state-scaling.md](./sessions-state-scaling.md) |
| Require authorization | `requireBearerAuth`, token verification, protected resource metadata, per-operation scopes | [authorization.md](./authorization.md) |
| Support legacy clients | `legacy` option, `isLegacyRequest` routing, frozen SSE transport | [legacy-clients.md](./legacy-clients.md) |
