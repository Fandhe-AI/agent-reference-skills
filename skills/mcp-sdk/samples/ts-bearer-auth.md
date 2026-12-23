---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/bearer-auth/server.ts
---

# Bearer-protected HTTP server and client (TypeScript)

A resource server that verifies bearer tokens in Express middleware and exposes the caller to its tools, and a client that asserts the `401` challenge and then calls a tool with a token.

## Signature / Usage

### `server.ts`

Adapted (not in the official docs): the private `@mcp-examples/shared` helper is replaced with an inline port, and `app.listen` binds `127.0.0.1`.

```ts
/**
 * Minimal Resource-Server-only auth: `requireBearerAuth` + `OAuthTokenVerifier`
 * in front of `createMcpHandler`. The verifier accepts a single static
 * `demo-token`; the verified `authInfo` reaches the factory as `ctx.authInfo`.
 *
 * No Authorization Server here, and no metadata endpoints — see `examples/oauth/`
 * for the full RS + AS discovery flow. HTTP-only by definition.
 */
import type { OAuthTokenVerifier } from '@modelcontextprotocol/express';
import { createMcpExpressApp, requireBearerAuth } from '@modelcontextprotocol/express';
import { toNodeHandler } from '@modelcontextprotocol/node';
import type { AuthInfo, McpServerFactory } from '@modelcontextprotocol/server';
import { createMcpHandler, McpServer, OAuthError, OAuthErrorCode } from '@modelcontextprotocol/server';
import * as z from 'zod/v4';

const buildServer: McpServerFactory = ctx => {
    const server = new McpServer({ name: 'bearer-auth-example', version: '1.0.0' });
    server.registerTool('whoami', { description: 'Returns the authenticated subject.', inputSchema: z.object({}) }, async () => ({
        content: [{ type: 'text', text: `client=${ctx.authInfo?.clientId ?? 'anon'}` }]
    }));
    return server;
};

const port = Number(process.env.PORT ?? 3000);
const mcpServerUrl = new URL(`http://127.0.0.1:${port}/mcp`);

// Replace with JWT verification, RFC 7662 introspection, etc.
const staticTokenVerifier: OAuthTokenVerifier = {
    async verifyAccessToken(token): Promise<AuthInfo> {
        if (token !== 'demo-token') {
            throw new OAuthError(OAuthErrorCode.InvalidToken, 'unknown token');
        }
        // `resource` says which server the token was issued for: the token's `aud` in a real verifier.
        return { token, clientId: 'demo-client', scopes: ['mcp'], expiresAt: Math.floor(Date.now() / 1000) + 3600, resource: mcpServerUrl };
    }
};

// Bearer auth is HTTP-layer (no stdio arm). The MCP handler is the canonical
// `createMcpHandler(buildServer)`; the Express auth middleware in front of it
// is the point of this story.
const handler = createMcpHandler(buildServer);

const app = createMcpExpressApp();
// `expectedResource`: only tokens the verifier reports as issued for this server are accepted.
const auth = requireBearerAuth({ verifier: staticTokenVerifier, requiredScopes: ['mcp'], expectedResource: mcpServerUrl });
// `requireBearerAuth` sets `req.auth`; `toNodeHandler` reads it and passes it
// to the factory as `ctx.authInfo`.
const node = toNodeHandler(handler);
app.all('/mcp', auth, (req, res) => void node(req, res, req.body));

app.listen(port, '127.0.0.1', () => {
    console.error(`[server] listening on http://127.0.0.1:${port}/mcp`);
});
```

### `client.ts`

Adapted (not in the official docs): the private `@mcp-examples/shared` helpers are replaced with inline code, and the client always negotiates with `mode: 'auto'`.

```ts
/**
 * Asserts a bare request is `401` with a `WWW-Authenticate` header, and that
 * a request with `Authorization: Bearer demo-token` reaches the `whoami` tool
 * with the verified `authInfo`.
 */
import { strict as check } from 'node:assert';

import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';

const url = `http://127.0.0.1:${process.env.PORT ?? 3000}/mcp`;

// Unauthenticated → 401 + WWW-Authenticate.
const unauth = await fetch(url, {
    method: 'POST',
    headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream' },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'ping' })
});
check.equal(unauth.status, 401);
check.match(unauth.headers.get('www-authenticate') ?? '', /Bearer/);

// Authenticated → 200 and the tool sees the authInfo.
const client = new Client(
    { name: 'bearer-auth-example-client', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto' } }
);
await client.connect(new StreamableHTTPClientTransport(new URL(url), { authProvider: { token: async () => 'demo-token' } }));

const result = await client.callTool({ name: 'whoami', arguments: {} });
check.equal(result.content?.[0]?.type === 'text' ? result.content[0].text : '', 'client=demo-client');

await client.close();
```

### Run it

In a project with `"type": "module"`:

Adapted (not in the official docs): commands for this page.

```sh
npm install @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/node @modelcontextprotocol/express express@5 zod@4
npm install --save-dev tsx

# Use two terminals:
npx tsx server.ts
npx tsx client.ts
```

## Notes

- Adapted: the original imports argument parsing and `check` from `@mcp-examples/shared`, a private package of the SDK repository (`examples/shared/src/args.ts`).
- Adapted: the original calls `app.listen(port)` with no host, so Node listens on every network interface. `createMcpExpressApp()` checks `Host` and `Origin` for its default host `127.0.0.1` but doesn't bind the socket (`packages/middleware/express/src/express.ts`).
- `demo-token` is a placeholder that anyone can read. Replace `staticTokenVerifier` with JWT verification or token introspection, and set `resource` from the token's audience.
- This example has no authorization server and no protected resource metadata, so an OAuth client can't discover where to get a token.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/bearer-auth/server.ts (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/bearer-auth/client.ts (pinned to v2.6.0, retrieved 2026-12-23)
- License: Apache-2.0 (contributions not yet relicensed stay under MIT).

## Related

- [Require authorization](../references/ts-serving/authorization.md)
- [Serve with Express](../references/ts-serving/express.md)
- [Authenticate without a user](../references/ts-clients/machine-auth.md)
