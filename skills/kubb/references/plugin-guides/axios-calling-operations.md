# plugin-axios: Calling operations

## Signature / Usage

Call a generated function, read its typed result, and set per-call options.

### Call an operation

Pass each request part the operation declares under its own key: `path`, `query`, `headers`, `cookies`, or `body`. An operation without required parameters takes no argument:

```typescript
const { data } = await getPetById({ path: { petId: 1 } }) // the parsed pet

await updatePet({ path: { petId: 1 }, headers: { 'X-Request-ID': 'r-1' }, body: { name: 'Rex' } })
await getStatus()
```

The examples set [`integerType: 'number'`](../adapters/adapter-oas.md#integertype). With the default `bigint`, an `int64` id takes `1n`. For the shared keys and `pathParamsCasing`, see [Call operations](./client-calling-operations.md) in `@kubb/plugin-client`. A `matrix` path parameter keeps its spec name.

### Read the result

A call resolves to a `RequestResult`, a union narrowed by `status`:

```typescript
type RequestResult = {
  status: number
  data: TData // success body, undefined on an error
  error: TError // error body, undefined on a success
  contentType: string | undefined // without parameters
  headers: Headers // `get` suggests the declared names
  request: AxiosRequestConfig // native
  response: AxiosResponse // native
}
```

With the default `throwOnError: true`, a resolved call is a success. With several success statuses, check `result.status === 200` before reading `data`.

### Unwrap the success body

`.unwrap()` resolves to the success body. On a non-2xx response it throws a `ResponseError`, or with `throwOnError: false` rejects with the error body:

```typescript
const pet = await getPetById({ path: { petId: 1 } }).unwrap()
```

For the body from every call, set [`returnType: 'data'`](../plugins/plugin-axios.md#returntype) on the plugin.

### Set the content type

For an operation with several content types, a `contentType` string or `request` sets `Content-Type`, and `response` sets `Accept`:

```typescript
await uploadAvatar({ path: { petId: 1 }, body: avatarBlob, contentType: 'image/png' })
await getPet({ path: { petId: 1 }, contentType: { request: 'application/json', response: 'application/xml' } })
```

### Pass native axios options

Pass `options` for axios settings such as `timeout`, `proxy`, `maxRedirects`, `decompress`, or `onUploadProgress`, for example `options: { timeout: 5_000 }`. `client.setConfig({ options })` sets defaults, and per-call options win. Kubb keeps control of the URL, method, headers, body, and status handling, as [Use a custom transport](./axios-transport.md#send-through-your-own-axios-instance) lists.

### Build a URL without sending

`client.getUrl` builds the URL a request would use, with the same base URL and serialization:

```typescript
const url = client.getUrl({ url: '/pets/{petId}', path: { petId: 1 }, query: { fields: 'name' } })
// https://petstore.swagger.io/v2/pets/1?fields=name
```

## Notes

- Migration (5.x → 6.0): every result and thrown `ResponseError` now carries the response's `Headers` as `headers`; a `responseType` on a call is replaced by `parseAs`; a call to an operation with its own `servers` goes to that server unless `baseURL` is passed on the call (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (6.0.1 → 6.8.4): the generated client's `.kubb/client.ts` exports `createAxios` (6.7.7 / 6.8.0). Path key casing can be changed with the adapter's `pathParamsCasing`. The result's `headers` completes declared header names (`@kubb/plugin-axios` CHANGELOG.md)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `headers` is the response `Headers` (the key after `contentType`). For an operation that declares headers, `get` completes those names, and values stay strings
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `request` is an `AxiosRequestConfig` and `response` is an `AxiosResponse` (the plugin-fetch version uses native `Request` / `Response`). Read headers with `result.headers.get('x-...')` (`response.headers['x-...']` also reads the native value)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/calling-operations (`packages/plugin-axios/docs/guides/calling-operations.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-error-handling](./axios-error-handling.md)
- [axios-transport](./axios-transport.md)
- [axios-serialization](./axios-serialization.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
