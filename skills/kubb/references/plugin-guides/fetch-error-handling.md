# plugin-fetch: Error handling

Handle HTTP and network errors in the generated Fetch client with `ResponseError`, or return errors as values with `throwOnError: false`.

## Signature / Usage

### What a call does

Only a non-2xx response depends on `throwOnError`:

| What happens                             | Result                                                                                    |
| ---------------------------------------- | ----------------------------------------------------------------------------------------- |
| 2xx response                             | Resolves with `data`.                                                                     |
| Non-2xx response                         | Throws a `ResponseError`. With `throwOnError: false`, resolves with `error` and `status`. |
| A body fails its schema (`validator` on) | Throws a `ValidationError`.                                                               |
| Invalid JSON under a JSON media type     | Throws a `ValidationError`.                                                               |
| Network or DNS failure                   | Rejects with the `TypeError` from `fetch`.                                                |
| Aborted `signal`                         | Rejects with the signal's reason.                                                         |

Every failure that rejects with an `Error` also reaches [`client.interceptors.error`](./fetch-interceptors.md#add-interceptors). An abort whose reason is not an `Error`, such as `abort('canceled')`, skips it.

### Catch a ResponseError

Narrow with `ResponseError.is(error)` instead of `instanceof`, because each generated package bundles its own `ResponseError` class:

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
  request: Request
  response: Response
}
```

The `message` leaves out the query string: `GET https://api.example.com/pets/1 failed with status 404 Not Found`. `request` and `response` keep the full URL, so redact them before you log the whole error.

> [!NOTE]
> The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype). With the default `bigint`, an `int64` id takes `1n`.

### Narrow a thrown error by status

`isResponseError<Responses>(error)` narrows a caught error to one operation's `ResponseError`, and a check on `status` then narrows `data`. For range keys such as `4xx`, see [Status ranges](#status-ranges):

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

When `defineConfig` sets `output.barrel`, `isResponseError` and `ResponseError` also import from the generated `./gen/index.ts`.

> [!WARNING]
> The type argument is not checked at runtime, so keep the `try` around one operation.

### Return the error instead

With `throwOnError: false`, the call resolves for every status. `data` is set on success and `error` on failure, and a check on `status` narrows both:

```typescript
const result = await getPetById({ path: { petId: 1 }, throwOnError: false })

if (result.error !== undefined) console.error(result.status, result.error)
else console.info(result.data)
```

See also [Empty error bodies and default responses](#empty-error-bodies-and-default-responses).

### Set the generated default

[`throwOnErrorDefault`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#throwonerrordefault) on the plugin sets what a call does when it leaves `throwOnError` out. `client.setConfig({ throwOnError })` does not change it:

```typescript
pluginFetch({ throwOnErrorDefault: false })

const list = await searchPets({ query: { status: 'available' } }) // resolves with an error result
const pet = await getPetById({ path: { petId: 1 }, throwOnError: true }) // throws
```

### Validation failures

With [`validator`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#validator) on, a body that does not match its schema throws a `ValidationError` with the schema's `issues`:

```typescript
import { ValidationError } from './gen/.kubb/standardSchema'

try {
  await getPetById({ path: { petId: 1 } })
} catch (error) {
  if (error instanceof ValidationError) console.error(error.issues) // [{ message, path }]
}
```

`ValidationError` replaces `ParseError`, which is still exported as a deprecated alias, so `instanceof ParseError` keeps working. `error.name` is now `'ValidationError'`.

A `ValidationError` from a response body also carries `status`, `method`, `direction` (`'response'` or `'error'`), and `source`. So a non-2xx body that fails its error schema keeps its status:

```typescript
if (error instanceof ValidationError && error.status === 404) return null
```

To recover from a schema failure, pass `onValidationError` on the call or the client. Return `{ value }` to use that value, or nothing to throw the `ValidationError`:

```typescript
client.setConfig({
  onValidationError: (error, { direction, source, value }) => {
    console.warn(direction, source, error.issues)
    return { value }
  },
})
```

Invalid JSON does not reach the handler. For an error body, the returned value becomes `data` on the `ResponseError`, or `error` with `throwOnError: false`. A `null`, `undefined`, or `''` value resolves as `{ status, statusText }`, like an [empty error body](#empty-error-bodies-and-default-responses).

For which schema checks an error body, see [Error body validation](./fetch-serialization.md#error-body-validation).

### Turn validation off at runtime

`validator` decides at generation time which schemas a call carries. `validate` skips them at runtime, such as in production or in tests with partial fixtures:

```typescript
client.setConfig({ validate: import.meta.env.DEV })
client.setConfig({ validate: { response: false } }) // skip one direction
```

The default is `true`. The object form skips each direction set to `false`: `request` (the body), `params`, `response`, or `error`. A per-call `validate` overrides the client.

### Less common cases

#### Status ranges

When an operation declares a range key such as `4xx`, the range covers its statuses that have no entry of their own, and `default` covers the rest.

#### Empty error bodies and default responses

When a failed call has an empty body, `error` is `{ status, statusText }`.

When the operation declares a `default` response, a check on `status` does not narrow `data` and `error`, because a `default` status can be any number. To get the success body with the default `returnType: 'full'`, call `.unwrap()`, which turns `error` into a rejection. With `returnType: 'data'`, the call returns a plain promise without `.unwrap()`.

#### Where the `throwOnError` default comes from

Generated calls ignore `client.setConfig({ throwOnError })`, because each generated function passes its own value: the call's `throwOnError`, or else [`throwOnErrorDefault`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#throwonerrordefault). That value is also the default of the function's `ThrowOnError` type parameter.

#### Read headers with `returnType: 'data'`

When the plugin sets [`returnType: 'data'`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#returntype), a call resolves to the success body alone. To read a header such as `ETag`, pass `throwOnError: false` and call `result.headers.get('etag')`. For a stream call, see [Event IDs when you resume](./fetch-server-sent-events.md).

## Notes

- Adapted (not in the official docs): `GetPetByIdResponses` is only generated with `pluginTs({ operations: 'export' })`; the `@kubb/plugin-ts` 6 default `'inline'` does not emit it
- Each generated package ships its own `ResponseError` class, so narrow with `ResponseError.is(error)` (which checks the error name) instead of `instanceof`
- `ParseError` was renamed to `ValidationError` in 6.3.0 (verified that `templates/standardSchema.ts` in `@kubb/plugin-client@6.7.11` keeps `ParseError` as a deprecated alias). A check on `error.name === 'ParseError'` needs updating
- Calling `.unwrap()` on a `throwOnError: false` call rejects with the same `error`, so it can be handled with `try`/`catch`
- Migration (5.x → 6.0): `client.interceptors.error` handlers now also receive network errors, aborts, and validation errors, so narrow with `ResponseError.is` before reading `status`; an aborted call rejects with the signal's reason; a failed call without a body reports `{ status, statusText }` as `error`; invalid JSON under a JSON media type throws a validation error (`ParseError` in 6.0, `ValidationError` since 6.3.0); `ResponseError.data` holds the validated body; every result and thrown `ResponseError` carries `headers` (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (6.0 → 6.3): `ParseError` is renamed `ValidationError`, which carries `status` / `method` / `direction` / `source` (`@kubb/plugin-fetch` 6.3.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/error-handling (text of the `@kubb/plugin-fetch@6.8.4` tag, `packages/plugin-fetch/docs/guides/error-handling.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [fetch-calling-operations](./fetch-calling-operations.md)
- [fetch-serialization](./fetch-serialization.md)
- [fetch-interceptors](./fetch-interceptors.md)
- [axios-error-handling](./axios-error-handling.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
