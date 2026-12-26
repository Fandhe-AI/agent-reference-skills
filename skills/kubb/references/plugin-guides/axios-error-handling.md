# plugin-axios: Error handling

## Signature / Usage

Handle HTTP and network errors in the generated Axios client with `ResponseError`, or return errors as values with `throwOnError: false`.

### What a call does

| What happens                                    | Result                                                                                    |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Non-2xx response                                | Throws a `ResponseError`. With `throwOnError: false`, resolves with `error` and `status`. |
| A body fails its schema, or JSON does not parse | Throws a `ValidationError`.                                                               |
| Network failure, DNS failure, or timeout        | Rejects with the native `AxiosError`.                                                     |
| Aborted `signal`                                | Rejects with the signal's reason.                                                         |

Every rejection with an `Error` also reaches [`client.interceptors.error`](./axios-interceptors.md). An abort whose reason is not an `Error`, such as `abort('canceled')`, skips it.

### Catch a ResponseError

Narrow with `ResponseError.is(error)` instead of `instanceof`, because each generated package bundles its own `ResponseError` class:

```typescript
try {
  await getPetById({ path: { petId: 1 } })
} catch (error) {
  if (ResponseError.is(error)) console.error(error.status, error.data) // 404, the parsed error body
}
```

A `ResponseError` also has `statusText`, `contentType`, `headers`, and the axios `request` (`AxiosRequestConfig`) and `response` (`AxiosResponse`). Its `message` omits the query string, but `request` and `response` keep the full URL, so redact them before logging the error.

### Narrow a thrown error by status

`isResponseError<Responses>(error)` narrows a caught error to one operation's `ResponseError`, and a check on `status` then narrows `data`:

```typescript
if (isResponseError<GetPetByIdResponses>(error) && error.status === 404) console.error(error.data) // GetPetById404
```

Adapted (not in the official docs): `GetPetByIdResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it.

> [!WARNING]
> The type argument is not checked at runtime, so keep the `try` around one operation.

A range key such as `4xx` covers the statuses in its range that have no entry of their own, and `default` covers the rest. Import `isResponseError` and `ResponseError` from `./gen/.kubb/client`, or from `./gen/index.ts` when `output.barrel` is set.

### Return the error instead

With `throwOnError: false`, every status resolves, with `data` or `error` set:

```typescript
const result = await getPetById({ path: { petId: 1 }, throwOnError: false })

if (result.error !== undefined) console.error(result.status, result.error)
```

An empty error body gives `error: { status, statusText }`. When the operation declares a `default` response, `status` does not narrow `data` and `error`, so call `.unwrap()` to get the success body.

### Set the generated default

[`throwOnErrorDefault`](../plugins/plugin-axios.md#throwonerrordefault) on the plugin sets the `throwOnError` of a call that leaves it out. Each generated function passes it itself, so `client.setConfig({ throwOnError })` does not change it. It is also the default of the function's `ThrowOnError` type parameter.

### Validation failures

With [`validator`](../plugins/plugin-axios.md#validator) on, a value that fails its schema throws a `ValidationError` with `issues`. One from a response also carries `status`, `method`, `direction` (`'response'` or `'error'`), and `source`. [Validate requests and responses](./client-validate-requests-and-responses.md) in `@kubb/plugin-client` covers which schemas run and how an error body picks its schema.

```typescript
import { ValidationError } from './gen/.kubb/standardSchema'

if (error instanceof ValidationError) console.error(error.status, error.issues) // [{ message, path }]
```

`ValidationError` replaces `ParseError`, which stays as a deprecated alias, so `instanceof ParseError` still works. `error.name` is now `'ValidationError'`. An error body that fails its schema throws a `ValidationError` instead of the `ResponseError`, also with `throwOnError: false`.

To recover, pass `onValidationError` on the call or the client. Return `{ value }` to use that value, or nothing to throw:

```typescript
client.setConfig({ onValidationError: (error, { direction, source, value }) => ({ value }) })
```

Invalid JSON does not reach the handler. For an error body, the value becomes `data` on the `ResponseError`, or `error` with `throwOnError: false`, and `null`, `undefined`, or `''` resolves as `{ status, statusText }`.

When `validator` checks `params`, the call sends what the schemas return: a codec value such as a `Date` goes out in its wire form, and undeclared path and query keys are stripped. Undeclared headers pass through, and declared ones match in any casing. Client-level `headers` are checked too, and `auth` values are not. Pair codecs with [`pluginZod({ inferred: 'codec' })`](../plugins/plugin-zod.md#inferred).

### Turn validation off at runtime

`validate` skips the generated schemas at runtime, such as in production or in tests with partial fixtures. It defaults to `true` and can be set on the client or one call:

```typescript
client.setConfig({ validate: import.meta.env.DEV })
client.setConfig({ validate: { response: false } }) // or request, params, error
```

### Less common cases

#### Read headers with `returnType: 'data'`

With [`returnType: 'data'`](../plugins/plugin-axios.md#returntype), a call resolves to the body alone and has no `.unwrap()`. To read a header such as `ETag`, pass `throwOnError: false` and call `result.headers.get('etag')`. For a stream, see [Event IDs when you resume](./axios-server-sent-events.md#event-ids-when-you-resume).

## Notes

- Migration (5.x → 6.0): `client.interceptors.error` handlers now also receive network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`; an aborted call rejects with the signal's reason; a failed call without a body reports `{ status, statusText }` as `error`; invalid JSON under a JSON media type throws a `ParseError`; `ResponseError.data` holds the validated body; every result and thrown `ResponseError` carries `headers` (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (6.0.1 → 6.8.4): `ParseError` was renamed to `ValidationError` in 6.3.0 (the old name is a deprecated alias; `onValidationError` has existed since 5.4.0). In 6.6.0, an invalid JSON Lines record is a `ValidationError` instead of a `SyntaxError`. The 6.7.5 CHANGELOG shows an example that changes the `isResponseError` import from `./gen/.kubb/client` to `./gen` (the barrel), while the 6.8.4 docs show both (Source inconsistency) (`@kubb/plugin-axios` CHANGELOG.md)
- Adapted (not in the official docs): `GetPetByIdResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `request` is an `AxiosRequestConfig` and `response` is an `AxiosResponse` (the plugin-fetch version uses native `Request` / `Response`)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `message` contains the HTTP method and the URL without the query string (for example `GET https://api.example.com/pets/1 failed with status 404 Not Found`). `request` and `response` keep the full URL, so redact them before logging the whole error
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Each generated package ships its own `ResponseError` class, so narrow with `ResponseError.is(error)` (which checks the error name) instead of `instanceof`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `client.setConfig({ throwOnError })` does not change the default (each operation passes its own value). Set it on the plugin
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `throwOnError` applies only when the server responded. Connection drops, DNS failures and aborts always reject. `ResponseError` means a non-2xx response, `ValidationError` (formerly `ParseError`) means a body failed validation or is invalid JSON, and anything else usually means the request did not complete. All of these reach `client.interceptors.error`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: The error body of a non-2xx response is checked against the schema for that status, then a range such as `5xx`, then `default`. An error body that does not match the schema throws `ValidationError` instead of `ResponseError` (even with `throwOnError: false`). A body for an undocumented status (such as a gateway `502`) stays unchecked
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `.unwrap()` on a `throwOnError: false` call rejects with the same `error`, so `try`/`catch` can handle it
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: A network error reaches `client.interceptors.error` handlers as the native `AxiosError`
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/error-handling (`packages/plugin-axios/docs/guides/error-handling.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-calling-operations](./axios-calling-operations.md)
- [axios-serialization](./axios-serialization.md)
- [axios-interceptors](./axios-interceptors.md)
- [fetch-error-handling](./fetch-error-handling.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)
