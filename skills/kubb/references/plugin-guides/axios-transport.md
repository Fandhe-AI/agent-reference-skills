# plugin-axios: Transport

## Signature / Usage

Replace the network send of the generated Axios client with your own axios instance or function. The client still builds the request, runs the interceptors, and decodes the result.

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
  options?: NativeOptions // AxiosRequestConfig
  stream?: boolean // do not buffer the body
  retry?: boolean // the client retries, so turn off the library's retry
}

type TransportResult = { webResponse: Response; request: AxiosRequestConfig; response: AxiosResponse }
```

A `TransportResult` sets the native `request` and `response` that results and errors carry. For a plain `Response`, `request` is the resolved request, rebuilt as a `Request` without its body when the URL parses.

### Send through your own axios instance

`createAxiosTransport(instance)` sends through an axios instance, with its defaults, adapter, and interceptors:

```typescript
import axios from 'axios'
import { client, createAxiosTransport } from './gen/.kubb/client'

const instance = axios.create({ timeout: 10_000 })
instance.interceptors.request.use((config) => config)

client.setConfig({ transport: createAxiosTransport(instance) })
```

> [!IMPORTANT]
> Kubb sets `url`, `method`, `headers`, `data`, `transformRequest`, `transformResponse`, `responseType`, and `validateStatus`, so leave those alone. For one call, pass `options` such as `{ timeout }` instead of a new instance.

### Wrap the default transport

`defaultTransport` sends through `getAxiosInstance()`. Configure that instance, such as `getAxiosInstance().defaults.timeout = 10_000`, or wrap the transport:

```typescript
client.setConfig({ transport: (request) => withSpan(request, () => defaultTransport(request)) })
```

### Mock the network in tests

Pass a client that returns a fixed `Response` to the call or a query plugin:

```typescript
const testClient = createClient({ transport: async () => Response.json({ id: 1, name: 'Fluffy' }) })

const { data } = await getPetById({ path: { petId: 1 }, client: testClient })
```

### Where to set it

| Scope             | How                               |
| ----------------- | --------------------------------- |
| Every call        | `client.setConfig({ transport })` |
| A separate client | `createClient({ transport })`     |
| One call          | `transport` on the call           |

`createClient()` copies the shared `transport` at creation, so a later `setConfig` does not reach it.

## Notes

- Migration (5.x → 6.0): `transport` no longer takes an `AxiosInstance` directly — wrap it with `createAxiosTransport(instance)`, and set defaults on `getAxiosInstance()` in place of `defaultTransport.defaults` (`defaultTransport` is now a function that sends through `getAxiosInstance()`); `validateStatus`, `AxiosTransport`, `InterceptorFn`, and `InterceptorChannel` are removed; a child from `createClient()` now inherits the `transport` of `client` (it used to get its own `axios.create()`); native interceptors for a custom transport go on the instance passed to `createAxiosTransport` (6.0.0 CHANGELOG and migrate-to-v6)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Kubb sets `url` / `method` / `headers` / `data` / `transformRequest` / `transformResponse` / `responseType` / `validateStatus` for its own serialization and status handling. Do not touch these fields. Configure timeout, retry and interceptors on the instance. For a single call, pass `options` (`{ timeout }` or `{ onUploadProgress }`) instead of creating a new instance
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Where to set it: `client.setConfig({ transport })` for shared, `createClient({ transport })` for an independent instance, and pass `transport` to an operation to override a single call
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: In plugin-fetch the transport is a `(request: ResolvedRequest) => Promise<Response | TransportResult>` function (see the other page)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/transport (`packages/plugin-axios/docs/guides/transport.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-interceptors](./axios-interceptors.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-transport](./fetch-transport.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
