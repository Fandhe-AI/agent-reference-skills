# plugin-fetch: Calling operations

Call a generated function with grouped request options, read the typed result, and pass content types or native fetch settings for one call.

## Signature / Usage

### Call an operation

Pass each request part under its own key: `path`, `query`, `headers`, `cookies`, or `body`. A key exists only when the operation declares that part:

```typescript
import { getPetById } from './gen/clients/getPetById'
import { updatePet } from './gen/clients/updatePet'

const { data } = await getPetById({ path: { petId: 1 } })
//      ^ the parsed pet, typed from the 200 response

await updatePet({ path: { petId: 1 }, headers: { 'X-Request-ID': 'r-1' }, body: { name: 'Rex', status: 'sold' } })

await getStatus() // no required parameters, no argument
```

Path keys keep the spec's names, so `{pet-id}` takes `path: { 'pet-id': 1 }`. Set [`pathParamsCasing: 'camelcase'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#pathparamscasing) on the adapter (`@kubb/adapter-oas` 5.20.0 or later) to pass `petId` instead.

> [!NOTE]
> The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype). With the default `bigint`, an `int64` id takes `1n`.

### Read the result

A call resolves to a `RequestResult`, a union narrowed by the numeric `status`:

```typescript
type RequestResult = {
  status: number
  data: TData // the parsed success body, undefined on an error result
  error: TError // the parsed error body, undefined on a success result
  contentType: string | undefined // the response media type, without parameters
  headers: Headers // the response headers
  request: Request // the native request
  response: Response // the native response
}
```

With the default `throwOnError: true`, a resolved call is always a success. When an operation has several success statuses, narrow on `status`:

```typescript
const result = await getPetById({ path: { petId: 1 } })

console.info(result.headers.get('x-ratelimit-remaining')) // suggests the declared header names
if (result.status === 200) console.info(result.data)
```

### Unwrap the success body

Call `.unwrap()` to get only the success body:

```typescript
const pet = await getPetById({ path: { petId: 1 } }).unwrap()
//    ^ the parsed pet
```

| `throwOnError`   | A non-2xx response makes `.unwrap()`              |
| ---------------- | ------------------------------------------------- |
| `true` (default) | throw a `ResponseError`, as a plain `await` does. |
| `false`          | reject with the parsed error body.                |

To get the body from every call, set [`returnType: 'data'`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#returntype) on the plugin.

### Set the content type

When an operation accepts or returns several content types, set `contentType` on the call. A string or `request` sets `Content-Type`, and `response` sets `Accept`:

**Request only**

```typescript
await uploadAvatar({ path: { petId: 1 }, body: avatarBlob, contentType: 'image/png' })
```

**Request and Accept**

```typescript
await getPet({ path: { petId: 1 }, contentType: { request: 'application/json', response: 'application/xml' } })
```

### Pass native fetch options

Pass `options` for `fetch` settings such as `cache`, `mode`, `redirect`, `keepalive`, or Next.js's `next`:

```typescript
await getPetById({ path: { petId: 1 }, options: { cache: 'no-store' } })
```

`client.setConfig({ options })` sets shared defaults, and per-call options win. Kubb sets the method, headers, body, and signal over them, and handles the status itself. For a `trace` operation, see [TRACE operations](#trace-operations).

### Build a URL without sending

`client.getUrl` builds the URL a request would use, with the same base URL and serialization:

```typescript
import { client } from './gen/.kubb/client'

const url = client.getUrl({ url: '/pets/{petId}', path: { petId: 1 }, query: { fields: 'name' } })
// https://petstore.swagger.io/v2/pets/1?fields=name
```

Next, [handle errors](./fetch-error-handling.md), including `throwOnError: false`.

### Less common cases

#### Path parameter casing

[`pathParamsCasing`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#pathparamscasing) leaves the HTTP request unchanged, except that an operation with a `matrix` path parameter keeps its spec names.

#### TRACE operations

Kubb generates a call for a `trace` operation, but `fetch` rejects the `TRACE` method. Use `@kubb/plugin-axios` or a [custom transport](./fetch-transport.md) for it.

## Notes

- 例は adapter に [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) を設定しており、`petId` のような `int64` の id は `number` になる。既定では `bigint` で、呼び出しには `1n` を渡す
- `headers` はレスポンスの `Headers`（`contentType` の次のキー）。ヘッダーを宣言した operation では、`status` を絞り込んだ後 `get` がその名前を補完し、値は文字列のまま
- `request` / `response` は native の `Request` / `Response`（plugin-axios 版は `AxiosRequestConfig` / `AxiosResponse`）
- `result.contentType` は parameters を除いた media type（例: `'text/html'`）。6.0.1 のガイドは "the negotiated response media type" と書いていた
- Migration (5.x → 6.0): every result and thrown `ResponseError` now carries the response's `Headers` as `headers`; a `responseType` on a call is replaced by `parseAs`; a call to an operation with its own `servers` goes to that server unless `baseURL` is passed on the call (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/calling-operations (text of the `@kubb/plugin-fetch@6.8.4` tag, `packages/plugin-fetch/docs/guides/calling-operations.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [fetch-error-handling](./fetch-error-handling.md)
- [fetch-transport](./fetch-transport.md)
- [fetch-serialization](./fetch-serialization.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
