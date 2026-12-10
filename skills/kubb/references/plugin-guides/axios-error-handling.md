# plugin-axios: Error handling

Handle failures from the generated client: catch `ResponseError`, switch to returning error results with `throwOnError`, and tell network failures apart from 4xx / 5xx.

## Signature / Usage

### What a call does

Only non-2xx responses depend on `throwOnError`:

| Situation | Result |
| --- | --- |
| 2xx response | Resolves with `data` |
| Non-2xx response | Throws `ResponseError`. With `throwOnError: false`, resolves with `error` and `status` |
| Body does not match the schema (`validator` enabled) | Throws `ValidationError` |
| Invalid JSON for a JSON media type | Throws `ValidationError` |
| Network failure, DNS failure, timeout | Rejects with the native `AxiosError` |
| `signal` abort | Rejects with the signal's reason |

Every failure that rejects with an `Error` also reaches [`client.interceptors.error`](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/configure-requests#add-interceptors). An abort whose reason is not an `Error` (such as `abort('canceled')`) does not.

### Catch a ResponseError

Narrow with `ResponseError.is(error)` instead of `instanceof` (each generated package ships its own `ResponseError` class):

```typescript
import { getPetById } from './gen/clients/getPetById'
import { ResponseError } from './gen/.kubb/client'

try {
  const { data } = await getPetById({ path: { petId: 1 } })
} catch (error) {
  if (ResponseError.is(error)) console.error(error.status, error.data) // 404, the parsed error body
}
```

```typescript
class ResponseError extends Error {
  data: TError // the parsed error body
  status: number
  statusText: string
  contentType: string | undefined
  headers: Headers // such as error.headers.get('Retry-After')
  request: AxiosRequestConfig
  response: AxiosResponse
}
```

### Narrow a thrown error by status

`isResponseError<Responses>(error)` narrows a caught error to the `ResponseError` of one operation. Checking `status` afterwards narrows `data` to the body declared for that status. A range key such as `4xx` covers statuses without their own entry, and `default` covers the rest. The type argument is not checked at runtime, so keep each `try` to a single operation:

Adapted (not in the official docs): `GetPetByIdResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it.

```typescript
import { isResponseError } from './gen/.kubb/client'
import type { GetPetByIdResponses } from './gen/types/GetPetById'

try {
  await getPetById({ path: { petId: 7 } })
} catch (error) {
  if (isResponseError<GetPetByIdResponses>(error) && error.status === 404) {
    console.error(error.data) // GetPetById404
  }
}
```

When `defineConfig` sets `output.barrel`, `isResponseError` and `ResponseError` can also be imported from the generated `./gen/index.ts`.

### Return the error instead

Passing `throwOnError: false` resolves for every documented status. The result is a discriminated union (`data` on success, `error` on failure). A failed call without a body sets `error` to `{ status, statusText }`.

Checking `status` narrows both `data` and `error`. It does not narrow when the operation declares a `default` response (whose status can be any number).

```typescript
const result = await getPetById({ path: { petId: 1 }, throwOnError: false })

if (result.error !== undefined) console.error(result.status, result.error)
else console.info(result.data)
```

### Set the generated default

The plugin's [`throwOnErrorDefault`](https://kubb.dev/extensions/kubb-labs/plugin-axios/options#throwonerrordefault) decides the behavior when a call omits `throwOnError`. `client.setConfig({ throwOnError })` does not change it:

```typescript
pluginAxios({ throwOnErrorDefault: false })

const list = await searchPets({ query: { status: 'available' } }) // resolves with an error result
const pet = await getPetById({ path: { petId: 1 }, throwOnError: true }) // throws
```

### Validation failures

With [`validator`](https://kubb.dev/extensions/kubb-labs/plugin-axios/options#validator) enabled, a body that does not match the schema throws `ValidationError` (which keeps the schema's `issues`):

```typescript
import { ValidationError } from './gen/.kubb/standardSchema'

try {
  await getPetById({ path: { petId: 1 } })
} catch (error) {
  if (error instanceof ValidationError) console.error(error.issues) // [{ message, path }]
}
```

`ValidationError` replaces `ParseError` (`ParseError` is still exported as a deprecated alias, so `instanceof ParseError` also works). `error.name` is `'ValidationError'`.

A `ValidationError` from a response body also carries `status` / `method` / `direction` (`'response'` or `'error'`) / `source`. The status stays even when a non-2xx body does not match the error schema:

```typescript
if (error instanceof ValidationError && error.status === 404) return null
```

To recover from a schema failure, pass `onValidationError` on the call or the client. Returning `{ value }` uses that value, and returning nothing throws the `ValidationError`:

```typescript
client.setConfig({
  onValidationError: (error, { direction, source, value }) => {
    console.warn(direction, source, error.issues)
    return { value }
  },
})
```

Invalid JSON never reaches the handler. For an error body, the returned value becomes the `data` of the `ResponseError` (or `error` with `throwOnError: false`). `null` / `undefined` / `''` resolve with `{ status, statusText }`, like an empty error body. For the schemas that inspect error bodies, see [Error body validation](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/serialization#error-body-validation).

### Turn validation off at runtime

`validator` decides at generation time which schema each call carries. `validate` skips validation at runtime (in production, or with partial fixtures in tests):

```typescript
client.setConfig({ validate: import.meta.env.DEV })
client.setConfig({ validate: { response: false } }) // skip one direction
```

The default is `true`. The object form skips only the directions set to `false`: `request` (body), `params`, `response`, `error`. A per-call `validate` overrides the client setting.

### Less common cases

- Status ranges: a range key such as `4xx` covers statuses without their own entry, and `default` covers the rest
- Empty error bodies and default responses: a failed call without a body has `error` set to `{ status, statusText }`. For an operation that declares a `default` response, checking `status` does not narrow `data` / `error`. With `returnType: 'full'` (the default), use `.unwrap()` to get only the success body (it turns `error` into a rejection); with `returnType: 'data'`, a plain promise is returned without `.unwrap()`
- Where the `throwOnError` default comes from: generated calls ignore `client.setConfig({ throwOnError })`. Each function passes the call's `throwOnError`, or `throwOnErrorDefault` if absent. This value is also the default of the function's `ThrowOnError` type parameter
- Read headers with `returnType: 'data'`: only the success body is returned, so to read `ETag` and similar, pass `throwOnError: false` and use `result.headers.get('etag')`

## Notes

- `request` is an `AxiosRequestConfig` and `response` is an `AxiosResponse` (the plugin-fetch version uses native `Request` / `Response`)
- `message` contains the HTTP method and the URL without the query string (for example `GET https://api.example.com/pets/1 failed with status 404 Not Found`). `request` and `response` keep the full URL, so redact them before logging the whole error
- Each generated package ships its own `ResponseError` class, so narrow with `ResponseError.is(error)` (which checks the error name) instead of `instanceof`
- `client.setConfig({ throwOnError })` does not change the default (each operation passes its own value). Set it on the plugin
- `throwOnError` applies only when the server responded. Connection drops, DNS failures and aborts always reject. `ResponseError` means a non-2xx response, `ValidationError` (formerly `ParseError`) means a body failed validation or is invalid JSON, and anything else usually means the request did not complete. All of these reach `client.interceptors.error`
- The error body of a non-2xx response is checked against the schema for that status, then a range such as `5xx`, then `default`. An error body that does not match the schema throws `ValidationError` instead of `ResponseError` (even with `throwOnError: false`). A body for an undocumented status (such as a gateway `502`) stays unchecked
- `.unwrap()` on a `throwOnError: false` call rejects with the same `error`, so `try`/`catch` can handle it
- A network error reaches `client.interceptors.error` handlers as the native `AxiosError`
- Migration (5.x → 6.0): `client.interceptors.error` handlers now also receive network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`; an aborted call rejects with the signal's reason; a failed call without a body reports `{ status, statusText }` as `error`; invalid JSON under a JSON media type throws a `ParseError`; `ResponseError.data` holds the validated body; every result and thrown `ResponseError` carries `headers` (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (6.0.1 → 6.8.4): `ParseError` was renamed to `ValidationError` in 6.3.0 (the old name is a deprecated alias; `onValidationError` has existed since 5.4.0). In 6.6.0, an invalid JSON Lines record is a `ValidationError` instead of a `SyntaxError`. The 6.7.5 CHANGELOG shows an example that changes the `isResponseError` import from `./gen/.kubb/client` to `./gen` (the barrel), while the 6.8.4 docs show both (Source inconsistency) (`@kubb/plugin-axios` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/error-handling (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/error-handling.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)

## Related

- [axios-calling-operations](./axios-calling-operations.md)
- [axios-serialization](./axios-serialization.md)
- [axios-interceptors](./axios-interceptors.md)
- [fetch-error-handling](./fetch-error-handling.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
