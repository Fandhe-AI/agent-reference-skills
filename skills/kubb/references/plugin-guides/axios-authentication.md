# plugin-axios: Authentication

Configure the `auth` resolver on the generated client. Operations use the OpenAPI security schemes, and requests stay unauthenticated until you supply credentials.

## Signature / Usage

```typescript
import { client } from './gen/.kubb/client'

client.setConfig({
  auth: () => localStorage.getItem('token') ?? undefined,
})
```

`auth` is a token string or a function. The function may be async and returns a token or `undefined` (skip that scheme). The runtime sends the first security requirement for which a token is available for every scheme it contains. A requirement that needs both an API key and a session cookie sends both.

`.kubb/client.ts` exports the spec's schemes by name as `securitySchemes`. `mutualTLS` schemes are excluded (the credential is the client certificate in the TLS handshake, not a token returned by the `auth` resolver). Generated operations reference the schemes here and add the scopes they need:

```typescript
security: [{ ...securitySchemes.petstore_auth, scopes: ['write:pets'] }]
```

The `Auth` object passed to the resolver lets you pick credentials per scheme:

```typescript
client.setConfig({
  auth: (auth) => (auth.type === 'apiKey' ? apiKey : localStorage.getItem('token') ?? undefined),
})
```

To use different tokens per environment (tenant etc.), create independent clients with `createClient`:

```typescript
import { createClient } from './gen/.kubb/client'

const tenant = createClient({
  baseURL: 'https://tenant.example.com',
  auth: () => tenantToken,
})

const { data } = await getPetById({ path: { petId: 1 }, client: tenant })
```

## Options / Props

| Spec scheme | `Auth` object | Where the token is sent |
| --- | --- | --- |
| `http` bearer | `{ type: 'http', scheme: 'bearer' }` | `Authorization: Bearer <token>` |
| `http` basic | `{ type: 'http', scheme: 'basic' }` | `Authorization: Basic <base64>` |
| `apiKey` header | `{ type: 'apiKey', name, in: 'header' }` | Request header `name` |
| `apiKey` query | `{ type: 'apiKey', name, in: 'query' }` | Query parameter `name` |
| `apiKey` cookie | `{ type: 'apiKey', name, in: 'cookie' }` | `Cookie` header |
| `oauth2` | `{ type: 'oauth2', scopes, flows }` | `Authorization: Bearer <token>` |
| `openIdConnect` | `{ type: 'openIdConnect', scopes, url }` | `Authorization: Bearer <token>` |

## Notes

- For basic auth, return the raw `username:password` string. The runtime base64-encodes it and adds the `Basic` prefix
- To override for a single request, pass `auth` to that call (useful for token refresh). Headers you set yourself (client-level `headers`, or `headers` passed to a call of an operation that declares header parameters) always take precedence over the resolved token
- For authentication outside the OpenAPI security schemes, add signatures or custom headers in an async request interceptor
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids such as `petId` become `number`. The default is `bigint`, and calls then pass `1n`
- `mutualTLS` scheme: the client certificate belongs on the connection, not the request. In Node.js, send it through an undici `Agent` that holds the certificate (use a custom transport). In browsers, the browser itself picks the client certificate
- Migration (5.x → 6.0): an auth requirement that needs several schemes now sends all of them (previously the runtime tried each scheme until one returned a token; see the 6.0 "Behavior changes" in the migration guide). Each security scheme is written once as `securitySchemes` in `.kubb/client.ts` (6.0.0 CHANGELOG)
- Without `auth`, the client sends no token. For an `oauth2` scheme, `metadataUrl` from the spec is also passed to `auth`. Header / query keys you set yourself take precedence over the token
- The content is identical to the plugin-fetch version (the source text is the same)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#authenticate-requests (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/configure-requests.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10). The official pages `authentication` / `base-url` / `interceptors` were merged into `configure-requests` in 6.0.4 (`@kubb/plugin-axios` CHANGELOG.md); this page corresponds to the relevant sections (Authenticate requests / Several security schemes / Mutual TLS). The shape of `Auth` follows the per-scheme table for the spec's security schemes (`type` / `scheme` / `name` / `in` / `scopes` / `flows` / `url`)

## Related

- [axios-interceptors](./axios-interceptors.md)
- [axios-base-url](./axios-base-url.md)
- [fetch-authentication](./fetch-authentication.md)
- [client-authentication](./client-authentication.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
