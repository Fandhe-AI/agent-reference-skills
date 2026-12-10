# plugin-axios: Transport

Set a transport at runtime to replace the network send. The client still builds the URL, serializes parameters, resolves authentication and handles results. A transport is a function that receives the resolved request and returns a web `Response` carrying the native axios config / response (the same as in `@kubb/plugin-fetch`). The default is `defaultTransport`, which sends through `getAxiosInstance()`. `createAxiosTransport(instance)` turns any axios instance into a transport. Use interceptors for request headers and response logging.

## Signature / Usage

A transport is a function that receives the resolved request and returns a web `Response` with an unread body:

```typescript
type Transport = (request: ResolvedRequest) => Promise<Response | TransportResult>

type ResolvedRequest = {
  url: string // built, with the query
  method: string
  headers: Record<string, string> // auth headers included
  body?: RequestBody // already encoded
  signal?: AbortSignal
  credentials?: RequestCredentials
  options?: NativeOptions // AxiosRequestConfig
  stream?: boolean // the call streams the response, so do not buffer the body
  retry?: boolean // the client retries this call, so turn off the library's own retry
}

type TransportResult = { webResponse: Response; request: AxiosRequestConfig; response: AxiosResponse }
```

Returning a `TransportResult` lets you set the native `request` / `response` that results and errors carry. If you return a plain `Response`, results and errors hold it as `response`, and `request` is a `Request` built from the resolved request without the body (or the resolved request itself when `Request` cannot interpret the URL, such as a relative URL in Node.js).

### Send through a pre-configured instance

`createAxiosTransport(instance)` turns any axios instance into a transport, along with its defaults, adapter and interceptors. Wrap an instance that has a timeout, default headers and a logging interceptor:

```typescript
import axios from 'axios'
import { client, createAxiosTransport } from './gen/.kubb/client'

const instance = axios.create({
  timeout: 10_000,
  headers: { 'X-Client': 'kubb' },
})

instance.interceptors.response.use((response) => {
  console.info(`${response.config.method?.toUpperCase()} ${response.config.url} -> ${response.status}`)
  return response
})

client.setConfig({ transport: createAxiosTransport(instance) })
```

From then on, every generated function sends through this instance, and the timeout, headers and axios interceptors apply to each call. Handlers registered through `client.interceptors` keep working regardless of the transport.

### Wrap the default transport

`defaultTransport` sends with the instance returned by `getAxiosInstance()`. Configure that instance, or wrap the transport to add tracing or metrics:

```typescript
import { client, defaultTransport, getAxiosInstance } from './gen/.kubb/client'

getAxiosInstance().defaults.timeout = 10_000

client.setConfig({
  transport: (request) => withSpan(request, () => defaultTransport(request)),
})
```

### Mock the network in tests

Return a fixed `Response` from another client and pass it to the call or the query plugin:

```typescript
import { createClient } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

const testClient = createClient({ transport: async () => Response.json({ id: 1, name: 'Fluffy' }) })

const { data } = await getPetById({ path: { petId: 1 }, client: testClient })
//      ^ { id: 1, name: 'Fluffy' }
```

An instance from `createClient()` copies the `transport` of `client` at creation unless you pass its own `transport`. A later `client.setConfig({ transport })` does not reach it. If neither has a `transport`, it sends through `getAxiosInstance()`.

## Notes

- Kubb sets `url` / `method` / `headers` / `data` / `transformRequest` / `transformResponse` / `responseType` / `validateStatus` for its own serialization and status handling. Do not touch these fields. Configure timeout, retry and interceptors on the instance. For a single call, pass `options` (`{ timeout }` or `{ onUploadProgress }`) instead of creating a new instance
- Where to set it: `client.setConfig({ transport })` for shared, `createClient({ transport })` for an independent instance, and pass `transport` to an operation to override a single call
- In plugin-fetch the transport is a `(request: ResolvedRequest) => Promise<Response | TransportResult>` function (see the other page)
- Migration (5.x → 6.0): `transport` no longer takes an `AxiosInstance` directly — wrap it with `createAxiosTransport(instance)`, and set defaults on `getAxiosInstance()` in place of `defaultTransport.defaults` (`defaultTransport` is now a function that sends through `getAxiosInstance()`); `validateStatus`, `AxiosTransport`, `InterceptorFn`, and `InterceptorChannel` are removed; a child from `createClient()` now inherits the `transport` of `client` (it used to get its own `axios.create()`); native interceptors for a custom transport go on the instance passed to `createAxiosTransport` (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/transport (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/transport.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10). `stream` / `retry` of `ResolvedRequest` were added in 6.x. `createAxios()` (a client that does not inherit the shared `client`) is from 6.8.0

## Related

- [axios-interceptors](./axios-interceptors.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-transport](./fetch-transport.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
