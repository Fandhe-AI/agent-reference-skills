# plugin-fetch: Transport

Replace the generated Fetch client's network send with another HTTP library or your own function. The client still builds the URL, serializes parameters, resolves authentication, runs `client.interceptors`, and decodes the result.

## Signature / Usage

### Write a transport function

A transport gets the resolved request and returns a web `Response` with its body unread:

```typescript
type Transport = (request: ResolvedRequest) => Promise<Response | TransportResult>

type ResolvedRequest = {
  url: string // built, with the query
  method: string
  headers: Record<string, string> // auth headers included
  body?: RequestBody // already encoded
  signal?: AbortSignal
  credentials?: RequestCredentials
  options?: NativeOptions // RequestInit plus Next.js's `next`
  stream?: boolean // the call streams the response, so do not buffer the body
  retry?: boolean // the client retries this call, so turn off the library's own retry
}

type TransportResult = { webResponse: Response; request: Request; response: Response }
```

Return a `TransportResult` to set the native `request` and `response` that results and errors carry. See [Results from a plain `Response`](#results-from-a-plain-response).

### Send with another library

For Ky with its retries and hooks, use [`@kubb/plugin-ky`](https://kubb.dev/extensions/kubb-labs/plugin-ky) instead. A library that returns a `Response`, such as [ky](https://github.com/sindresorhus/ky), needs only the send. `toRequestInit(request)` gives the `RequestInit` that `fetch` and ky take:

```typescript
import ky from 'ky'
import { client, toRequestInit } from './gen/.kubb/client'

client.setConfig({
  transport: (request) => ky(request.url, { ...toRequestInit(request), throwHttpErrors: false, retry: 0, timeout: false }),
})
```

### Wrap the default transport

`defaultTransport` is the `fetch` send the client uses when no transport is set. Wrap it to add tracing, timing, or headers:

```typescript
import { client, defaultTransport } from './gen/.kubb/client'

client.setConfig({
  transport: (request) => withSpan(request, () => defaultTransport(request)),
})
```

### Mock the network in tests

Return a fixed `Response` from a separate client, and pass it to the call or to a query plugin:

```typescript
import { createClient } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

const testClient = createClient({ transport: async () => Response.json({ id: 1, name: 'Fluffy' }) })

const { data } = await getPetById({ path: { petId: 1 }, client: testClient })
//      ^ { id: 1, name: 'Fluffy' }
```

### Where to set it

| Scope             | How                               |
| ----------------- | --------------------------------- |
| Every call        | `client.setConfig({ transport })` |
| A separate client | `createClient({ transport })`     |
| One call          | `transport` on the call           |

A client from `createClient()` copies the shared `transport` at creation, so a later `client.setConfig({ transport })` does not reach it. Without a `transport`, it sends with the global `fetch`.

### Less common cases

#### Results from a plain `Response`

When a transport returns a plain `Response`, results and errors carry it as `response`. Their `request` is a `Request` built from the resolved request without its body. When `Request` cannot parse the URL, such as a relative URL in Node.js, `request` is the resolved request itself. Return a `TransportResult` to set both.

#### Why ky needs these settings

When you [send with ky](#send-with-another-library), or another library that returns a `Response`:

- The client splits success from error itself, so the library must leave an error status alone.
- ky's `timeout` only waits for the response headers and never ends a started body or stream, so only a `signal` bounds the whole call.

## Notes

- In plugin-axios, the transport is an axios instance wrapped with `createAxiosTransport` (see axios-transport)
- Use [`@kubb/plugin-ky`](https://kubb.dev/extensions/kubb-labs/plugin-ky) for Ky (with retry and hooks). This skill has no `plugins/` page for plugin-ky (a newer plugin added upstream that this skill does not cover yet)
- Migration (5.x → 6.0): a transport now returns a web `Response`, or `{ webResponse, request, response }` to also set the native objects (built with `toRequestInit(request)`), instead of the former `TransportResult` with `data` / `status` / `statusText` / `headers`; `ResolvedRequest.responseType` is replaced by `stream`; the former `Transport` mock that returned `{ data, status, ... }` becomes `async () => Response.json({ id: 1 })` (6.0.0 CHANGELOG and migrate-to-v6)
- Docs change (6.0.1 → 6.8.4): `ResolvedRequest` gained `retry?: boolean` (the client retries the call, so turn off the library's own retry); the page now has a Where to set it table, a note that a client from `createClient()` copies the shared `transport` at creation, and a Less common cases section; the example mock no longer states that `int64` ids are `bigint` by default (the `integerType: 'number'` sentence was dropped upstream)
- `ResolvedRequest`, `TransportResult` and `Transport` match `@kubb/plugin-client@6.7.11` `templates/types.ts` (the real `TransportResult` is generic over `TRequest` / `TResponse`, defaulting to the native request and response; the page's `Request` / `Response` are the fetch client's defaults)
- Retrieved from the tag, not the live site: on 2026-12-10 the kubb.dev `.md` twin of this page still lacked `retry?: boolean` in `ResolvedRequest`, which the tag docs and `@kubb/plugin-client@6.7.11` `templates/types.ts` have
- 6.8.0 added `createFetch`, `createAxios` and `createKy` to the generated `.kubb/client.ts`: each returns a client that starts from `.kubb/config.ts` and takes nothing from the shared `client`, while `createClient` copies the shared config (6.8.0 CHANGELOG)
- Original NOTE: The library must not throw or retry on an error status, and must return the body unread. Turn off ky's `timeout` and bound the call with `signal: AbortSignal.timeout(ms)`. See [Why ky needs these settings](#why-ky-needs-these-settings).
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/transport (`@kubb/plugin-fetch@6.8.4`, kubb-labs/plugins tag `@kubb/plugin-fetch@6.8.4`, retrieved 2026-12-10)

## Related

- [fetch-interceptors](./fetch-interceptors.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [axios-transport](./axios-transport.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
