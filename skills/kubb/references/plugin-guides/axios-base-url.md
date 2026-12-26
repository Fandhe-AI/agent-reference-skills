# plugin-axios: Base URL

## Signature / Usage

A call uses the first base URL it finds. The spec's top-level `servers` URL is never used, even with the `server` option of `adapterOas`.

| Order | Source                                                                                                                 |
| ----- | ---------------------------------------------------------------------------------------------------------------------- |
| 1     | `baseURL` on the call.                                                                                                 |
| 2     | The operation's own `servers`, then its path's `servers`. See [Which server a call picks](#which-server-a-call-picks). |
| 3     | The client passed as `client`.                                                                                         |
| 4     | `client.setConfig({ baseURL })`, or a [named server](#named-servers).                                                  |
| 5     | The plugin's [`baseURL`](../plugins/plugin-axios.md#baseurl) option.                   |

### Which server a call picks

For an operation or path with its own `servers`, the [`server.index`](../adapters/adapter-oas.md#server) of `adapterOas` picks the entry, else the first. Kubb skips a relative URL such as `/v2`, or one with `{variable}` placeholders, and falls through to the next source.

### Named servers

When an OpenAPI 3.2 server has a `name`, `.kubb/client.ts` exports its URL in `servers`, so `client.setConfig({ baseURL: servers.staging })` picks the one named `staging`.

### Several security schemes

With several security requirements, the runtime sends the first one whose schemes all get a token. A header or query key you set yourself wins over the token. An `oauth2` scheme also passes `metadataUrl` to `auth` when the spec has one.

`.kubb/client.ts` exports the spec's schemes by name as `securitySchemes`, and each generated call points at its own, such as `security: [{ ...securitySchemes.petstore_auth, scopes: ['write:pets'] }]`.

### Mutual TLS

`securitySchemes` leaves out `mutualTLS`, a client certificate on the connection. The browser picks it itself. In Node.js, give an axios instance the certificate:

```typescript
import { Agent } from 'node:https'

const instance = axios.create({ httpsAgent: new Agent({ cert: readFileSync('client.crt'), key: readFileSync('client.key') }) })
client.setConfig({ transport: createAxiosTransport(instance) })
```

### Credentials with axios

`credentials` maps to axios's `withCredentials`: in the browser, only `'include'` sends cookies on a cross-origin call. The axios fetch adapter takes the value as is, and in the browser `'omit'` switches the call to it, because XHR cannot leave out same-origin cookies. An `options.adapter` on the call is always kept. An adapter on `getAxiosInstance()` is kept unless it equals axios's default adapter list, and a kept XHR adapter cannot leave out same-origin cookies for `'omit'`.

Snippet taken from https://kubb.dev/extensions/kubb-labs/plugin-axios/options#baseurl:

```typescript
pluginAxios({ baseURL: '${process.env.API_URL}' })
```

## Notes

- Migration (5.x → 6.0): a `servers` entry on a path or operation is now that operation's default `baseURL`; a `baseURL` on the call still wins (6.0.0 CHANGELOG)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: The top-level OpenAPI server URL does not set the client's `baseURL`, even with the `server` option of `adapterOas`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Relative server URLs (such as `/v2`) and URLs containing `{variable}` placeholders are ignored, and the client's `baseURL` is used
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: A value containing `${...}` interpolation stays dynamic and is emitted as a template literal in the generated client config. `baseURL: '${process.env.API_URL}'` reads the environment variable at runtime instead of baking in the build-time value
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Precedence (the first one found is used): 1. `baseURL` on the call, 2. the operation's own `servers`, 3. the path's `servers`, 4. a client passed as `client` via `createClient({ baseURL })`, 5. `client.setConfig({ baseURL })`, 6. the `baseURL` option of `pluginAxios`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: For independent clients there are also `createAxios({ ... })` (starts from `.kubb/config.ts` and does not inherit the shared `client` / `getAxiosInstance()`, 6.8.0) and `client.extend({ ... })` (copies the shared config and runs the parent's interceptors first). `createClient()` copies the shared config without interceptors
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: When an operation's `servers` is selected and `server.index` is not set on `adapterOas`, the first entry is used. The `baseURL` option is written to `.kubb/config.ts`, and `.kubb/client.ts` passes it to `setConfig`
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#set-the-base-url (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#less-common-cases (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-base-url](./fetch-base-url.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
