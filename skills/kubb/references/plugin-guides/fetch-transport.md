# plugin-fetch: Transport

## Signature / Usage

Replace the network send of the generated Fetch client with another HTTP library or your own function. The client still builds the request, runs the interceptors, and decodes the result.

### Write a transport function

A transport gets the resolved request and returns a web `Response` with its body unread:

```typescript
type Transport = (request: ResolvedRequest) => Promise<Response | TransportResult>

type ResolvedRequest = {
  url: string // with the query
  method: string
  headers: Record<string, string> // auth headers included
  body?: RequestBody // already encoded
  signal?: AbortSignal
  credentials?: RequestCredentials
  options?: NativeOptions // RequestInit plus Next.js's `next`
  stream?: boolean // do not buffer the body
  retry?: boolean // the client retries, so turn off the library's retry
}

type TransportResult = { webResponse: Response; request: Request; response: Response }
```

A `TransportResult` sets the `request` and `response` that results and errors carry. For a plain `Response`, `request` is built from the resolved request without its body, or is the resolved request itself when `Request` cannot parse the URL, such as a relative one in Node.js.

### Send with another library

For a library that returns a `Response`, `toRequestInit(request)` gives the `RequestInit` that `fetch` and [ky](https://github.com/sindresorhus/ky) take. For Ky with its retries and hooks, use [`@kubb/plugin-ky`](https://kubb.dev/extensions/kubb-labs/plugin-ky).

```typescript
import ky from 'ky'
import { client, toRequestInit } from './gen/.kubb/client'

client.setConfig({
  transport: (request) => ky(request.url, { ...toRequestInit(request), throwHttpErrors: false, retry: 0, timeout: false }),
})
```

> [!IMPORTANT]
> The library must return the body unread, and must not throw or retry on an error status. ky's `timeout` never ends a started body or stream, so turn it off and bound the call with `signal: AbortSignal.timeout(ms)`.

### Wrap the default transport

Wrap `defaultTransport`, the `fetch` send, to add tracing or headers:

```typescript
client.setConfig({ transport: (request) => withSpan(request, () => defaultTransport(request)) })
```

### Mock the network in tests

Pass a client with a fixed `Response` to the call or to a query plugin:

```typescript
const testClient = createClient({ transport: async () => Response.json({ id: 1, name: 'Fluffy' }) })

const { data } = await getPetById({ path: { petId: 1 }, client: testClient }) // { id: 1, name: 'Fluffy' }
```

### Where to set it

| Scope             | How                               |
| ----------------- | --------------------------------- |
| Every call        | `client.setConfig({ transport })` |
| A separate client | `createClient({ transport })`     |
| One call          | `transport` on the call           |

`createClient()` copies the shared `transport` at creation, so a later `setConfig` does not reach it. Without a `transport`, a client sends with the global `fetch`.

### Several security schemes

With several security requirements, the runtime sends the first one whose schemes all get a token. A header or query key you set yourself wins over the token. An `oauth2` scheme also passes `metadataUrl` to `auth` when the spec has one.

`.kubb/client.ts` exports the spec's schemes by name as `securitySchemes`, and each generated call points at its own, such as `security: [{ ...securitySchemes.petstore_auth, scopes: ['write:pets'] }]`.

### Mutual TLS

`securitySchemes` leaves out `mutualTLS`, a client certificate on the connection. In Node.js, send through an undici `Agent` that holds the certificate, with a custom transport. The browser picks the certificate itself.

## Notes

- Migration (5.x → 6.0): a transport now returns a web `Response`, or `{ webResponse, request, response }` to also set the native objects (built with `toRequestInit(request)`), instead of the former `TransportResult` with `data` / `status` / `statusText` / `headers`; `ResolvedRequest.responseType` is replaced by `stream`; the former `Transport` mock that returned `{ data, status, ... }` becomes `async () => Response.json({ id: 1 })` (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/transport (`packages/plugin-fetch/docs/guides/transport.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#several-security-schemes (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#mutual-tls (`packages/plugin-fetch/docs/guides/configure-requests.md` of `@kubb/plugin-fetch@6.10.1`, retrieved 2026-12-26)

## Related

- [fetch-interceptors](./fetch-interceptors.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [axios-transport](./axios-transport.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
