---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/web-standard.md
---

# Serve on web-standard runtimes

## Signature / Usage

```sh
npm install @modelcontextprotocol/server
```

### Mount the handler

`createMcpHandler` returns a `{ fetch }` object — the shape Cloudflare Workers, Deno, and Bun expect from a module's default export — so `export default handler` would mount it. That publishes the endpoint with no `Host`, `Origin`, or token checks, so default-export the protected wrapper built below instead.

```ts
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';
import * as z from 'zod/v4';

const handler = createMcpHandler(() => {
    const server = new McpServer({ name: 'notes', version: '1.0.0' });
    server.registerTool('add-note', { description: 'Append a note', inputSchema: z.object({ text: z.string() }) }, async ({ text }) => ({
        content: [{ type: 'text', text: `Saved: ${text}` }]
    }));
    return server;
});
```

The deployed worker answers MCP requests on every path, with no Node adapter and no body middleware. The factory runs once per request, so a fresh `McpServer` serves every call: [Serve over HTTP](./http.md#understand-the-per-request-factory) covers that model.

### Protect against DNS rebinding

The handler performs no `Host` or `Origin` validation, and on a bare fetch-native runtime there is no app factory to arm it for you. Put the framework-agnostic response helpers in front of `fetch`.

```ts
import { hostHeaderValidationResponse, originValidationResponse } from '@modelcontextprotocol/server';

const rejectForeignRequest = (request: Request) =>
    hostHeaderValidationResponse(request, ['api.example.com']) ?? originValidationResponse(request, ['app.example.com']);
```

The default export below returns this `403` before `handler.fetch` runs for a request whose `Host` is not on the list; both helpers take hostnames, port-agnostic, and a request without an `Origin` header always passes. For a localhost-only process, `localhostAllowedHostnames()` and `localhostAllowedOrigins()` (same package) replace the explicit lists. A client that runs as a browser extension sends its extension ID as `Origin`: add that ID to the `originValidationResponse` list to admit one extension, or a lowercase scheme entry such as `'moz-extension://*'` to admit every extension of that browser, which Firefox needs because its IDs differ on every install. `http://*` and `https://*` are not honoured.

### Forward auth and the parsed body

There is no body middleware on a fetch-native runtime — `fetch` reads the `Request` itself, so there is no `parsedBody` to forward. The handler never derives auth from request headers either: verify the token in front of it and pass the result as `fetch`'s second argument, and handlers read it as `ctx.http.authInfo`. Compose the `Host` / `Origin` check, the token gate, and the handler into the one object you default-export.

```ts
import { requireBearerAuth } from '@modelcontextprotocol/server';

const mcpServerUrl = new URL('https://api.example.com/mcp');
const gate = requireBearerAuth({ verifier: { verifyAccessToken }, requiredScopes: ['mcp'], expectedResource: mcpServerUrl });

export default {
    async fetch(request: Request): Promise<Response> {
        const rejected = rejectForeignRequest(request);
        if (rejected) return rejected;
        const auth = await gate(request);
        if (auth instanceof Response) return auth;
        return handler.fetch(request, { authInfo: auth });
    }
};
```

A rejected request never reaches `handler.fetch`: the gate resolves to a challenge `Response` (`401` or `403`), which the wrapper returns as is. `verifyAccessToken` is your token verification: it returns the `AuthInfo` or throws. [Authorization](./authorization.md) covers writing it and serving the OAuth metadata documents.

### Run it and verify

Deploy the default export on your runtime — `wrangler dev server.ts` puts it on `http://127.0.0.1:8787`; `deno serve server.ts` and `bun run server.ts` serve the same `{ fetch }` shape. The wrapper admits only the listed `Host` names, so send the `tools/list` request to the deployed `api.example.com` with a valid access token; a `127.0.0.1` run answers `403` unless you use the localhost lists above.

```sh
curl -s -X POST https://api.example.com/mcp \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

The response is a single SSE `message` event carrying the `tools/list` result:

```
event: message
data: {"result":{"tools":[{"name":"add-note","description":"Append a note","inputSchema":{"type":"object","$schema":"https://json-schema.org/draft/2020-12/schema","properties":{"text":{"type":"string"}},"required":["text"]}}]},"jsonrpc":"2.0","id":1}
```

## Notes

- Editorial note: the `curl` request under "Run it and verify" carries no per-request `_meta` envelope, so `createMcpHandler` serves it through its default 2025-era path (`legacy: 'stateless'`), which answers over SSE. The single JSON body and `responseMode` described in [Serve over HTTP](./http.md#shape-the-response-stream) do not apply to that path (checked in `packages/server/src/server/createMcpHandler.ts` and `packages/core-internal/src/shared/inboundClassification.ts` at v2.6.0).
- Adapted: the upstream page defines the guard (`guarded`) and the auth wrapper (`secured`) as separate objects and keeps `export default handler`, so adding them as shown leaves the unprotected handler exported. This page composes both into the single default export, replaces the user-supplied `verifyToken` with the `requireBearerAuth` gate from [Authorization](./authorization.md), and changes the `curl` request to match (checked against `packages/server/src/server/middleware/bearerAuth.ts` at v2.6.0).
- Omitted: the Recap section.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/serving/web-standard.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Serve over HTTP](./http.md)
- [Serve with Hono](./hono.md)
