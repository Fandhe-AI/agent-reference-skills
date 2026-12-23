---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/oauth-client-credentials/client.ts
---

# Machine-to-machine OAuth client (TypeScript)

A client with no user: it checks that the server answers `401` with a metadata URL, then connects with `ClientCredentialsProvider` and lists the tools.

## Signature / Usage

### `client.ts`

Adapted (not in the official docs): the URL, issuer and credentials come from environment variables instead of the repository's demo server, and the client lists tools instead of calling the demo `whoami` tool.

```ts
import { strict as check } from 'node:assert';

import { Client, ClientCredentialsProvider, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';

const url = process.env.MCP_SERVER_URL;
const clientId = process.env.OAUTH_CLIENT_ID;
const clientSecret = process.env.OAUTH_CLIENT_SECRET;
const expectedIssuer = process.env.OAUTH_EXPECTED_ISSUER;
if (!url || !clientId || !clientSecret || !expectedIssuer) {
    throw new Error('Set MCP_SERVER_URL, OAUTH_CLIENT_ID, OAUTH_CLIENT_SECRET and OAUTH_EXPECTED_ISSUER');
}

// Unauthenticated → 401 + WWW-Authenticate naming the PRM URL.
const unauth = await fetch(url, {
    method: 'POST',
    headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream' },
    body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'ping' })
});
check.equal(unauth.status, 401, 'bare request must be 401');
check.match(unauth.headers.get('www-authenticate') ?? '', /Bearer/);
check.match(unauth.headers.get('www-authenticate') ?? '', /oauth-protected-resource/);

// Authenticated via client_credentials → 200.
// `expectedIssuer` names the AS the client is registered with.
const provider = new ClientCredentialsProvider({
    clientId,
    clientSecret,
    expectedIssuer,
    scope: 'mcp:tools mcp:read'
});
const client = new Client(
    { name: 'client-credentials-client', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto' } }
);
await client.connect(new StreamableHTTPClientTransport(new URL(url), { authProvider: provider }));

const tokens = provider.tokens();
check.ok(tokens?.access_token, 'ClientCredentialsProvider obtained an access_token');
check.equal(tokens?.token_type, 'Bearer');

const { tools } = await client.listTools();
console.log(tools.map(tool => tool.name));

await client.close();
```

### Run it

In a project with `"type": "module"`:

Adapted (not in the official docs): commands for this page.

```sh
npm install @modelcontextprotocol/client
npm install --save-dev tsx

# Set MCP_SERVER_URL, OAUTH_EXPECTED_ISSUER, OAUTH_CLIENT_ID and OAUTH_CLIENT_SECRET from your secret store, then run:
npx tsx client.ts
```

## Notes

- Adapted: the original talks to a demo resource server and authorization server that live in the SDK repository (`examples/oauth-client-credentials/server.ts`, `examples/shared/src/clientCredentialsAuthServer.ts`) with a hard-coded secret, and imports `check` and `parseExampleArgs` from the private `@mcp-examples/shared` package. The original's file header and comments about that server are left out.
- The environment variables follow the pattern of `examples/oauth/dualModeAuth.ts`.
- Change `scope` to the scopes your authorization server grants to this client.
- `expectedIssuer` stops the SDK from sending the secret to another authorization server: on a mismatch it throws `AuthorizationServerMismatchError`.
- Use HTTPS for `MCP_SERVER_URL` and `OAUTH_EXPECTED_ISSUER` outside local development.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/oauth-client-credentials/client.ts (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/oauth/dualModeAuth.ts (pinned to v2.6.0, retrieved 2026-12-23)
- License: Apache-2.0 (contributions not yet relicensed stay under MIT).

## Related

- [Authenticate without a user](../references/ts-clients/machine-auth.md)
- [Authenticate a user with OAuth](../references/ts-clients/oauth.md)
