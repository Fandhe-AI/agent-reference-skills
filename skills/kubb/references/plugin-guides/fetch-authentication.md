# plugin-fetch: Authentication

## Signature / Usage

Set `auth` to a token, or to a sync or async function that gets each [security scheme](https://spec.openapis.org/oas/v3.1.0#security-scheme-object) of the call and returns its token, or `undefined` to skip it.

```typescript
client.setConfig({ auth: (auth) => (auth.type === 'apiKey' ? apiKey : getToken()) })
```

| Scheme in the spec | `auth` gets                              | The token goes to                                                    |
| ------------------ | ---------------------------------------- | -------------------------------------------------------------------- |
| `http` bearer      | `{ type: 'http', scheme: 'bearer' }`     | `Authorization: Bearer <token>`                                      |
| `http` basic       | `{ type: 'http', scheme: 'basic' }`      | `Authorization: Basic <base64>`. Return the raw `username:password`. |
| `apiKey` in header | `{ type: 'apiKey', name, in: 'header' }` | the header `name`                                                    |
| `apiKey` in query  | `{ type: 'apiKey', name, in: 'query' }`  | the query parameter `name`                                           |
| `apiKey` in cookie | `{ type: 'apiKey', name, in: 'cookie' }` | the `Cookie` header                                                  |
| `oauth2`           | `{ type: 'oauth2', scopes, flows }`      | `Authorization: Bearer <token>`                                      |
| `openIdConnect`    | `{ type: 'openIdConnect', scopes, url }` | `Authorization: Bearer <token>`                                      |

For a credential that no security scheme describes, such as a request signature, add a request interceptor.

### Several security schemes

With several security requirements, the runtime sends the first one whose schemes all get a token. A header or query key you set yourself wins over the token. An `oauth2` scheme also passes `metadataUrl` to `auth` when the spec has one.

`.kubb/client.ts` exports the spec's schemes by name as `securitySchemes`, and each generated call points at its own, such as `security: [{ ...securitySchemes.petstore_auth, scopes: ['write:pets'] }]`.

### Mutual TLS

`securitySchemes` leaves out `mutualTLS`, a client certificate on the connection. In Node.js, send through an undici `Agent` that holds the certificate, with a [custom transport](./fetch-transport.md). The browser picks the certificate itself.

## Notes

- Migration (5.x → 6.0): an auth requirement that needs several schemes now sends all of them (previously the runtime tried each scheme until one returned a token; see the 6.0 "Behavior changes" in the migration guide). Each security scheme is written once as `securitySchemes` in `.kubb/client.ts` (6.0.0 CHANGELOG)
- To override for one request only, pass `auth` on that call: the same key on a call wins over the client ([Where settings apply](./fetch-base-url.md#where-settings-apply)).
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#authenticate-requests (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#several-security-schemes (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#mutual-tls (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)

## Related

- [fetch-interceptors](./fetch-interceptors.md)
- [fetch-base-url](./fetch-base-url.md)
- [axios-authentication](./axios-authentication.md)
- [client-authentication](./client-authentication.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
