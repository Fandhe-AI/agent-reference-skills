# plugin-axios: Interceptors

Register handlers on `client.interceptors.request` / `.response` / `.error` to apply behavior across calls. A handler receives the resolved request, the decoded result, or the error the call ended up with.

## Signature / Usage

### Run before the send

Request handlers run after URL construction, serialization and authentication. Return the modified request:

```typescript
import { client } from './gen/.kubb/client'

client.interceptors.request.use((request) => {
  request.headers['X-Request-ID'] = crypto.randomUUID()
  return request
})
```

The handler receives a `ResolvedRequest` (`url` / `method` / `headers` / `body` / `signal` / `credentials` / `options` / `stream`).

### Run after the send

Response handlers run after the body is decoded and before the status check and the validator, so a JSON body is already parsed. For `client.stream` calls, `data` is the raw body stream. The handler receives a `DecodedResponse` (`data` / `status` / `statusText` / `headers` / `contentType` / `request` / `response`):

```typescript
client.interceptors.response.use((result) => {
  console.info(`${result.status} ${result.contentType}`)
  return result
})
```

### React to an error

Error handlers receive every failure: a `ResponseError` for a non-2xx status, network errors, aborts and `ValidationError`. Narrow with `ResponseError.is`:

```typescript
import { client, ResponseError } from './gen/.kubb/client'

client.interceptors.error.use((error) => {
  if (ResponseError.is(error) && error.status === 401) scheduleTokenRefresh()
})
```

If a handler returns a different error (such as a domain error), the call throws that instead. Each handler receives the error returned by the previous one. A handler that returns nothing keeps the error:

```typescript
class NotFoundError extends Error {}

client.interceptors.error.use((error) => {
  if (ResponseError.is(error) && error.status === 404) return new NotFoundError(error.message)
})
```

### Add, replace, and remove handlers

`use` registers a handler and returns an id. `eject` removes it and `update` replaces the function.

```typescript
const id = client.interceptors.request.use((request) => request)

client.interceptors.request.update(id, (request) => {
  request.headers['X-Trace'] = 'on'
  return request
})

client.interceptors.request.eject(id)
```

### Where to set them

Handlers registered on the shared `client` apply to all operations. `client.createClient(config)` returns an instance with the same config and no handlers. `client.extend(config)` returns an instance that runs the parent's handlers (including ones added later) before its own:

```typescript
import { client } from './gen/.kubb/client'

const admin = client.extend({ headers: { 'X-Role': 'admin' } })
admin.interceptors.request.use((request) => request) // runs after the handlers on client
await getPetById({ path: { petId: 1 }, client: admin })
```

### Native axios interceptors

If you need the native `InternalAxiosRequestConfig` / `AxiosResponse` / `AxiosError`, register axios interceptors on `getAxiosInstance()`:

```typescript
import { getAxiosInstance } from './gen/.kubb/client'

getAxiosInstance().interceptors.request.use((config) => {
  config.headers.set('traceparent', currentTraceparent())
  return config
})
```

## Notes

- With `throwOnError: false`, a documented non-2xx response resolves and the error handler does not run, so check `error` on the returned result. An error inside a stream loop is thrown from the loop, and the error handler is skipped
- An abort whose reason is not an `Error` (such as `abort('canceled')`) does not reach the error handler
- Handlers run in registration order (in v5, axios request handlers ran in reverse order)
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids become `number`. The default is `bigint`, and calls then pass `1n`
- Native axios interceptors run after the `client.interceptors` request handlers, in reverse order of registration, and response interceptors see the raw bytes. An instance wrapped with `createAxiosTransport` keeps its own interceptors (see the axios-transport page for custom transports)
- Migration (5.x → 6.0): `client.interceptors` handlers now receive the core objects (`ResolvedRequest`, `DecodedResponse`, and the error a call ends with) instead of native axios objects; move native handlers to `getAxiosInstance().interceptors` or rewrite them for the resolved request; request handlers now run in registration order (axios ran them in reverse); a network error arrives as the native `AxiosError` (migrate-to-v6). Also: response handlers now receive a `DecodedResponse` (the shape `TransportResult` had) after the body is decoded, and `ResolvedRequest` carries `stream` in place of `responseType`; `client.interceptors.error` handlers now also get network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`, and each handler gets the error the previous one returned (6.0.0 CHANGELOG and migrate-to-v6)
- Retry: `retry` is off by default. Set it on the client or on a single call; a number is the number of resends. An object takes `limit` (default 2) / `methods` (`GET` / `HEAD` / `OPTIONS` / `PUT` / `DELETE` / `TRACE`) / `statusCodes` (408 / 429 / 500 / 502 / 503 / 504) / `delay` (exponential from 300 ms with jitter, capped at 30 seconds) / `shouldRetry` / `onRetry`. `POST` / `PATCH` are retried only when included in `methods`, stream bodies are not resent, a `Retry-After` above 1 minute is not retried, and request interceptors and the `auth` resolver run only once. `false` sends the call once (added in 6.3.0; see Retry a failed call in the official configure-requests page for details)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#add-interceptors (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/configure-requests.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10). The official pages `authentication` / `base-url` / `interceptors` were merged into `configure-requests` in 6.0.4 (`@kubb/plugin-axios` CHANGELOG.md); this page corresponds to the relevant sections (Add interceptors / Native axios interceptors / Interceptor order)

## Related

- [axios-transport](./axios-transport.md)
- [axios-error-handling](./axios-error-handling.md)
- [fetch-interceptors](./fetch-interceptors.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
