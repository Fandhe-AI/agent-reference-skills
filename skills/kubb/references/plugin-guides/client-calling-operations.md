# plugin-client: Calling operations

## Signature / Usage

Call a generated function with one grouped options object. It returns your client's promise, typed by your `RequestResult`.

### Call an operation

```typescript
import { addPet, getPetById } from './gen/clients'

const created = await addPet({ body: { name: 'Odie', photoUrls: [] } })
console.log(created.data, created.response.status)

const pet = await getPetById({ path: { petId: 1 } })
```

The examples set [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) on the adapter. Without it, `petId` is a `bigint` and takes `1n`.

| Key                                           | Holds                                                                                                                             |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `path`, `query`, `headers`, `cookies`, `body` | The request values, typed from the spec.                                                                                          |
| `throwOnError`                                | Overrides [`throwOnErrorDefault`](../plugins/plugin-client.md#throwonerrordefault) for this call. |
| `client`                                      | Another client function for this call, such as a signed or per-tenant client.                                                     |
| Any other key                                 | Passed to your client as is, such as `signal`.                                                                                    |

### Handle errors

Your client decides what `throwOnError` does. In the [client from scratch](./client-write-your-client.md), a non-2xx status throws, and `throwOnError: false` returns the error instead:

```typescript
const result = await getPetById({ path: { petId: 1 }, throwOnError: false })

if (result.error === undefined) console.log('pet', result.data)
else console.log('failed', result.response.status)
```

### Path parameter names

A path parameter in kebab or snake case, such as `{pet-id}`, keeps that name as its key: pass `path: { 'pet-id': 1 }`. Set [`pathParamsCasing: 'camelcase'`](../adapters/adapter-oas.md#pathparamscasing) on the adapter (`@kubb/adapter-oas` 5.20.0 or later) to pass `path: { petId: 1 }` instead. The HTTP request stays the same.

Next, [validate requests and responses](./client-validate-requests-and-responses.md).

## Notes

- Migration (5.x → 6.0): the 5.x guide called `getPetById({ path: { petId: 1n } })` with the default `integerType: 'bigint'`; the 6.0 guide sets `integerType: 'number'` on the adapter and calls it with `petId: 1`; `cookies` is now a grouped key next to `path` / `query` / `headers` / `body` (migrate-to-v6 and the 6.0 guide)
- `result.error === undefined` works as a success check only when the client always sets `error` on a failure, as the example client does; a custom client must do the same.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/calling-operations (`packages/plugin-client/docs/guides/calling-operations.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-authentication](./client-authentication.md)
- [client-validate-requests-and-responses](./client-validate-requests-and-responses.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
