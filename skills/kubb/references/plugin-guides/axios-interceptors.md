# plugin-axios: Interceptors

## Signature / Usage

`client.interceptors` has three stacks. Each handler gets the previous handler's value and returns the next, or nothing to keep it:

| Stack      | Runs                                                      | Gets and returns                                                                                                         |
| ---------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `request`  | Before the send.                                          | The [`ResolvedRequest`](./axios-transport.md#write-a-transport-function). |
| `response` | After decoding, before the status check and validator.    | A `DecodedResponse`: `data`, `status`, `statusText`, `headers`, `contentType`, `request`, and `response`.                |
| `error`    | On any failure, including aborts and a `ValidationError`. | The error, or another error to throw.                                                                                    |

```typescript
client.interceptors.request.use((request) => {
  request.headers['X-Request-ID'] = crypto.randomUUID()
  return request
})

client.interceptors.error.use((error) => {
  if (ResponseError.is(error) && error.status === 404) return new NotFoundError(error.message)
})
```

Handlers run in registration order, and `use` returns an id for `eject(id)` and `update(id, handler)`.

With `throwOnError: false`, a non-2xx response resolves, so no error handler runs for it.

### Native axios interceptors

For the native `InternalAxiosRequestConfig`, `AxiosResponse`, or `AxiosError`, register on `getAxiosInstance()`:

```typescript
getAxiosInstance().interceptors.request.use((config) => {
  config.headers.set('traceparent', currentTraceparent())
  return config
})
```

Native request interceptors run after the `client.interceptors.request` handlers, in reverse order of registration, as axios runs them. Native response interceptors see the raw bytes, before Kubb decodes them. An instance you pass to `createAxiosTransport` keeps its own interceptors.

Retries are off by default. Set `retry` on the client or a call, where it merges per field. A number sets `limit`, and `false` sends the call once:

```typescript
client.setConfig({ retry: { limit: 3, delay: (retryCount) => 1000 * retryCount } })

await createOrder({ body, retry: { methods: ['POST'] } })
await chargeCard({ body, retry: false })
```

| Option        | What it does                                                                                                | Default                                            |
| ------------- | ----------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| `limit`       | How many times the call is sent again.                                                                      | `2`                                                |
| `methods`     | The methods that are safe to send twice.                                                                    | `GET`, `HEAD`, `OPTIONS`, `PUT`, `DELETE`, `TRACE` |
| `statusCodes` | The statuses that are retried.                                                                              | `408`, `429`, `500`, `502`, `503`, `504`           |
| `delay`       | `(retryCount) => milliseconds` to wait. `retryCount` starts at 1.                                           | Exponential from 300 ms with jitter, up to 30 s    |
| `shouldRetry` | `({ request, response, error, retryCount })` returns `true`, `false`, or `undefined` for the default check. | The status and error check                         |
| `onRetry`     | Runs before each wait, with the same context plus `delay`.                                                  | None                                               |

The client retries a status in `statusCodes` and any transport error, including its `timeout`. These rules hold even when `shouldRetry` returns `true`:

- `POST` and `PATCH` are retried only when `methods` names them.
- A stream request body is never retried.
- A `Retry-After` header sets the wait. When it asks for more than a minute, the call is not retried.
- An aborted `signal` stops the wait and the retries.
- Request interceptors and `auth` run once, so every retry sends the same headers.

A stream call uses `retry` to [reopen the stream](./axios-server-sent-events.md#stop-abort-and-resume).

## Notes

- Migration (5.x → 6.0): `client.interceptors` handlers now receive the core objects (`ResolvedRequest`, `DecodedResponse`, and the error a call ends with) instead of native axios objects; move native handlers to `getAxiosInstance().interceptors` or rewrite them for the resolved request; request handlers now run in registration order (axios ran them in reverse); a network error arrives as the native `AxiosError` (migrate-to-v6). Also: response handlers now receive a `DecodedResponse` (the shape `TransportResult` had) after the body is decoded, and `ResolvedRequest` carries `stream` in place of `responseType`; `client.interceptors.error` handlers now also get network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`, and each handler gets the error the previous one returned (6.0.0 CHANGELOG and migrate-to-v6)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: An abort whose reason is not an `Error` (such as `abort('canceled')`) does not reach the error handler
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#add-interceptors (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#retry-a-failed-call (`packages/plugin-axios/docs/guides/configure-requests.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-transport](./axios-transport.md)
- [axios-error-handling](./axios-error-handling.md)
- [fetch-interceptors](./fetch-interceptors.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
