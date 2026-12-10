# plugin-axios: Calling operations

The generated client takes request options grouped per operation and returns a typed `RequestResult` by default.

## Signature / Usage

Pass parameters under `path` / `query` / `headers` / `cookies` / `body`, matching the OpenAPI operation.

```typescript
import { getPetById } from './gen/clients/getPetById'

const { data } = await getPetById({ path: { petId: 1 } })
//      ^ the parsed pet, typed from the 200 response
```

Each key appears only if the operation declares it. Path keys keep the spec's names (`{pet-id}` becomes `path: { 'pet-id': 1 }`). With [`pathParamsCasing: 'camelcase'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#pathparamscasing) on the adapter (`@kubb/adapter-oas` 5.20.0 or later), you can pass `petId`.

### Read the result

A resolved call returns a `RequestResult` discriminated by the numeric `status`:

```typescript
type RequestResult = {
  status: number
  data: TData // the parsed success body, undefined on an error result
  error: TError // the parsed error body, undefined on a success result
  contentType: string | undefined // the response media type, without parameters
  headers: Headers // the response headers
  request: AxiosRequestConfig // the native request config
  response: AxiosResponse // the native response
}
```

When `throwOnError` is `true` (the generated default), the call always resolves successfully, so you can read `data` directly:

```typescript
const result = await getPetById({ path: { petId: 1 } })

console.info(result.headers.get('x-ratelimit-remaining')) // suggests the declared header names
if (result.status === 200) console.info(result.data)
```

For an operation with several success statuses, narrow by `status`.

### Unwrap the success body

`.unwrap()` returns only the success body (awaiting directly returns the full result).

```typescript
const pet = await getPetById({ path: { petId: 1 } }).unwrap()
//    ^ the parsed pet
```

For a non-2xx response, `.unwrap()` throws the same `ResponseError` as a plain await when `throwOnError: true` (the default), and rejects with the parsed error body when it is `false`. To get only the body for every call, set [`returnType: 'data'`](https://kubb.dev/extensions/kubb-labs/plugin-axios/options#returntype) on the plugin.

### Set the content type

When an operation accepts / returns several media types, specify `contentType` on the call. A string, or `request` as `Content-Type` and `response` as `Accept`:

```typescript
await uploadAvatar({ path: { petId: 1 }, body: avatarBlob, contentType: 'image/png' })
```

```typescript
await getPet({ path: { petId: 1 }, contentType: { request: 'application/json', response: 'application/xml' } })
```

An operation that declares only one content type is built in, and a multipart upload needs only the body, as in `uploadFile({ path: { petId: '123' }, body: { file: pngBlob } })`.

### Pass native client options

Pass native axios settings (`timeout` / `proxy` / `maxRedirects` / `decompress` / `onUploadProgress`) in `options`:

```typescript
await getPetById({ path: { petId: 1 }, options: { timeout: 5_000 } })
```

Set shared defaults with `client.setConfig({ options })`. Per-call options take precedence. Kubb controls serialization and HTTP error handling.

### Build a URL without sending

`client.getUrl` builds the URL with the same base URL, path interpolation and query serialization as the request:

```typescript
import { client } from './gen/.kubb/client'

const url = client.getUrl({
  url: '/pets/{petId}',
  path: { petId: 1 },
  query: { fields: 'name' },
})
// https://api.example.com/v1/pets/1?fields=name
```

## Notes

- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids such as `petId` become `number`. The default is `bigint`, and calls then pass `1n`
- `headers` is the response `Headers` (the key after `contentType`). For an operation that declares headers, `get` completes those names, and values stay strings
- `request` is an `AxiosRequestConfig` and `response` is an `AxiosResponse` (the plugin-fetch version uses native `Request` / `Response`). Read headers with `result.headers.get('x-...')` (`response.headers['x-...']` also reads the native value)
- Migration (5.x → 6.0): every result and thrown `ResponseError` now carries the response's `Headers` as `headers`; a `responseType` on a call is replaced by `parseAs`; a call to an operation with its own `servers` goes to that server unless `baseURL` is passed on the call (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (6.0.1 → 6.8.4): the generated client's `.kubb/client.ts` exports `createAxios` (6.7.7 / 6.8.0). Path key casing can be changed with the adapter's `pathParamsCasing`. The result's `headers` completes declared header names (`@kubb/plugin-axios` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/calling-operations (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/calling-operations.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)

## Related

- [axios-error-handling](./axios-error-handling.md)
- [axios-transport](./axios-transport.md)
- [axios-serialization](./axios-serialization.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
