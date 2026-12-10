# plugin-fetch: Authentication

Set an `auth` resolver on the generated client. Operations use the OpenAPI security schemes, and requests stay unauthenticated until you supply credentials.

## Signature / Usage

### Authenticate requests

Set `auth` to a token, or to a sync or async function that gets each [security scheme](https://spec.openapis.org/oas/v3.1.0#security-scheme-object) of the call and returns its token. Return `undefined` to skip the scheme:

```typescript
client.setConfig({
  auth: (auth) => (auth.type === 'apiKey' ? apiKey : localStorage.getItem('token') ?? undefined),
})
```

Without `auth`, the client adds no token. The scheme decides where the token goes:

| Scheme in the spec | `auth` gets                              | The token goes to               |
| ------------------ | ---------------------------------------- | ------------------------------- |
| `http` bearer      | `{ type: 'http', scheme: 'bearer' }`     | `Authorization: Bearer <token>` |
| `http` basic       | `{ type: 'http', scheme: 'basic' }`      | `Authorization: Basic <base64>` |
| `apiKey` in header | `{ type: 'apiKey', name, in: 'header' }` | the header named `name`         |
| `apiKey` in query  | `{ type: 'apiKey', name, in: 'query' }`  | the query parameter `name`      |
| `apiKey` in cookie | `{ type: 'apiKey', name, in: 'cookie' }` | the `Cookie` header             |
| `oauth2`           | `{ type: 'oauth2', scopes, flows }`      | `Authorization: Bearer <token>` |
| `openIdConnect`    | `{ type: 'openIdConnect', scopes, url }` | `Authorization: Bearer <token>` |

> [!NOTE]
> For basic auth, return the raw `username:password`. The runtime base64-encodes it and adds the `Basic` prefix.

For a credential that no security scheme describes, such as a request signature, add a request interceptor. See [Several security schemes](#several-security-schemes) and [Mutual TLS](#mutual-tls).

### Several security schemes

When an operation lists several security requirements, the runtime sends the first one whose schemes all get a token. A requirement that needs an API key and a session cookie sends both. A header or query key you set yourself wins over the token. An `oauth2` scheme also passes `metadataUrl` to `auth` when the spec has one.

`.kubb/client.ts` exports the spec's schemes by name as `securitySchemes`, and each generated call points at its own, with the scopes it needs:

```typescript
security: [{ ...securitySchemes.petstore_auth, scopes: ['write:pets'] }]
```

### Mutual TLS

`securitySchemes` leaves out a `mutualTLS` scheme, because its credential is a client certificate on the connection, not on the request. In Node.js, send through an undici `Agent` that holds the certificate, with a [custom transport](./fetch-transport.md). In the browser, the browser picks the client certificate itself.

## Notes

- The official docs merged the old `authentication` guide into `configure-requests` (kubb.dev redirects `/plugin-fetch/guides/authentication` to `configure-requests#authenticate-requests` with a 301). To keep existing links working, this skill keeps "Authenticate requests", "Several security schemes", and "Mutual TLS" on this page
- To override for a single request only, pass `auth` on that call (suited to token refresh). Headers you set yourself (client-level `headers`, or `headers` passed to a call of an operation that declares header parameters) win over the resolved token (as stated in the 6.0.1 guide; the 6.8.4 guide says "A header or query key you set yourself wins over the token")
- For per-client tokens, see "Where settings apply" in [fetch-base-url](./fetch-base-url.md) (`createClient({ baseURL, auth })`)
- The example sets [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so an `int64` id becomes `number`. The default is `bigint`, and calls then take `1n`
- Migration (5.x → 6.0): an auth requirement that needs several schemes now sends all of them (previously the runtime tried each scheme until one returned a token; see the 6.0 "Behavior changes" in the migration guide). Each security scheme is written once as `securitySchemes` in `.kubb/client.ts` (6.0.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#authenticate-requests (text of the `@kubb/plugin-fetch@6.8.4` tag, `packages/plugin-fetch/docs/guides/configure-requests.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [fetch-interceptors](./fetch-interceptors.md)
- [fetch-base-url](./fetch-base-url.md)
- [axios-authentication](./axios-authentication.md)
- [client-authentication](./client-authentication.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
