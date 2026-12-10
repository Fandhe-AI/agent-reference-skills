# plugin-fetch: Interceptors

`client.interceptors.request` / `.response` / `.error` にハンドラーを登録し、呼び出し全体に挙動を適用する。ハンドラーは解決済みの request、デコード済みの result、または呼び出しが行き着いた error を受け取る。あわせて失敗した呼び出しの `retry` を扱う。

## Signature / Usage

### Add interceptors

`client.interceptors` has three stacks. Each handler gets the value the one before it returned:

| Stack      | Runs                                                                         | Gets              | Returns                                        |
| ---------- | ---------------------------------------------------------------------------- | ----------------- | ---------------------------------------------- |
| `request`  | After the URL, body, and auth are built, before the send.                    | `ResolvedRequest` | The request, or nothing to keep it.            |
| `response` | After the body is decoded, before the status check and validator.            | `DecodedResponse` | The result, or nothing to keep it.             |
| `error`    | When a call fails: `ResponseError`, network error, abort, `ValidationError`. | The error         | Another error to throw, or nothing to keep it. |

**request**

```typescript
client.interceptors.request.use((request) => {
  request.headers['X-Request-ID'] = crypto.randomUUID()
  return request
})
```

**response**

```typescript
client.interceptors.response.use((result) => {
  console.info(`${result.status} ${result.contentType}`)
  return result
})
```

**error**

```typescript
import { client, ResponseError } from './gen/.kubb/client'

class NotFoundError extends Error {}

client.interceptors.error.use((error) => {
  if (ResponseError.is(error) && error.status === 401) scheduleTokenRefresh()
  if (ResponseError.is(error) && error.status === 404) return new NotFoundError(error.message)
})
```

`ResolvedRequest` has `url`, `method`, `headers`, `body`, `signal`, `credentials`, `options`, and `stream`. `DecodedResponse` has `data`, `status`, `statusText`, `headers`, `contentType`, `request`, and `response`.

Handlers run in the order you register them. `use` returns an id for `eject` and `update`:

```typescript
const id = client.interceptors.request.use((request) => request)
client.interceptors.request.update(id, (request) => ({ ...request, headers: { ...request.headers, 'X-Trace': 'on' } }))
client.interceptors.request.eject(id)
```

> [!NOTE]
> With `throwOnError: false`, a non-2xx response resolves, so no error handler runs for it. An error thrown while the `for await` loop reads a stream also skips the error handlers, except a failed `retry` reopen that gets an error status or a body that is not a stream.

Next, [use a custom transport](./fetch-transport.md).

### Retry a failed call

Retries are off by default. Set `retry` on the client or on one call. A number is how many times a failed call is sent again:

```typescript
import { client } from './gen/.kubb/client'

client.setConfig({ retry: 2 })

await createOrder({ body, retry: { methods: ['POST'] } })
await chargeCard({ body, retry: false })
```

A call's `retry` merges per field over the client's, and `false` sends that call once. Pass an object for more control:

| Option        | What it does                                                                         | Default                                            |
| ------------- | ------------------------------------------------------------------------------------ | -------------------------------------------------- |
| `limit`       | How many times the call is sent again.                                               | `2`                                                |
| `methods`     | The methods that are safe to send twice.                                             | `GET`, `HEAD`, `OPTIONS`, `PUT`, `DELETE`, `TRACE` |
| `statusCodes` | The statuses that are retried.                                                       | `408`, `429`, `500`, `502`, `503`, `504`           |
| `delay`       | `(retryCount) => milliseconds` to wait. `retryCount` starts at 1.                    | Exponential from 300 ms with jitter, up to 30 s    |
| `shouldRetry` | `({ request, response, error, retryCount })` returns `true`, `false`, or `undefined` | The status and error check                         |
| `onRetry`     | Runs before each wait, with the same context plus `delay`.                           | None                                               |

```typescript
client.setConfig({
  retry: {
    limit: 3,
    delay: (retryCount) => 1000 * retryCount,
    shouldRetry: ({ response }) => (response?.headers.get('x-no-retry') === 'true' ? false : undefined),
    onRetry: ({ retryCount, delay }) => console.warn(`Retry ${retryCount} in ${delay} ms`),
  },
})
```

The client retries a status in `statusCodes` and any error the transport throws. These rules apply even when `shouldRetry` returns `true`:

- `POST` and `PATCH` are retried only when `methods` names them.
- A stream body is never retried, because it cannot be read twice.
- A `Retry-After` header sets the wait. When it asks for more than a minute, the call is not retried.
- An aborted `signal` stops the wait and the retries.
- The request interceptors and the `auth` resolver run once, so every retry sends the same headers.

A streaming call uses the same `retry`. See [Stop, abort, and resume](./fetch-server-sent-events.md).

## Notes

- 公式は旧 `interceptors` ガイドを `configure-requests` に統合した（kubb.dev の `/plugin-fetch/guides/interceptors` は `configure-requests#add-interceptors` へ 301 リダイレクトする）。本スキルは既存リンクを保つため、「Add interceptors」と「Retry a failed call」をこのページに置いている。`client.createClient` / `client.extend` の説明は [fetch-base-url](./fetch-base-url.md) の「Where settings apply」表にある
- `retry` は 6.3.0 で追加された opt-in 設定（`@kubb/plugin-fetch` 6.3.0 CHANGELOG）。既定は無効で、`POST` / `PATCH` は `retry.methods` が挙げた場合のみ再試行する
- 6.0.1 のガイドは error ハンドラーの例で `error.name === 'AbortError'` と `return error` を使っていた。6.8.4 のガイドは何も返さないハンドラーが error を保持すると書く
- 例は adapter に [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) を設定しており、`int64` の id は `number` になる。既定では `bigint`
- Migration (5.x → 6.0): response handlers now receive a `DecodedResponse` (the shape `TransportResult` had) after the body is decoded, and `ResolvedRequest` carries `stream` in place of `responseType`; `client.interceptors.error` handlers now also get network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`, and each handler gets the error the previous one returned (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/configure-requests#add-interceptors (text of the `@kubb/plugin-fetch@6.8.4` tag, `packages/plugin-fetch/docs/guides/configure-requests.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [fetch-transport](./fetch-transport.md)
- [fetch-error-handling](./fetch-error-handling.md)
- [fetch-server-sent-events](./fetch-server-sent-events.md)
- [axios-interceptors](./axios-interceptors.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
