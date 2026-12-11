# plugin-client: Calling operations

Call a generated function with one grouped options object. It returns your client's promise, typed by your `RequestResult`.

## Signature / Usage

```typescript
import { addPet, getPetById } from './gen/clients'

const created = await addPet({ body: { name: 'Odie', photoUrls: [] } })
console.log(created.data, created.response.status)

const pet = await getPetById({ path: { petId: 1 } })
```

The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter. Without it, `petId` is a `bigint` and takes `1n`.

| Key                                           | Holds                                                                                                                             |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `path`, `query`, `headers`, `cookies`, `body` | The request values, typed from the spec.                                                                                          |
| `throwOnError`                                | Overrides [`throwOnErrorDefault`](https://kubb.dev/extensions/kubb-labs/plugin-client/options#throwonerrordefault) for this call. |
| `client`                                      | Another client function for this call, such as a signed or per-tenant client.                                                     |
| Any other key                                 | Passed to your client as is, such as `signal`.                                                                                    |

Path keys keep their spec names unless you set `pathParamsCasing`. See [Path parameter names](#path-parameter-names).

### Handle errors

Your client decides what `throwOnError` does. In the [client from scratch](./client-write-your-client.md), a non-2xx status throws, and `throwOnError: false` returns the error instead:

```typescript
const result = await getPetById({ path: { petId: 1 }, throwOnError: false })

if (result.error === undefined) console.log('pet', result.data)
else console.log('failed', result.response.status)
```

Next, [validate requests and responses](./client-validate-requests-and-responses.md).

### Less common cases

#### Path parameter names

A path parameter in kebab or snake case, such as `{pet-id}`, keeps that name as its key: pass `path: { 'pet-id': 1 }`.

Set [`pathParamsCasing: 'camelcase'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#pathparamscasing) on the adapter (`@kubb/adapter-oas` 5.20.0 or later) to pass `path: { petId: 1 }` instead. The HTTP request stays the same.

## Notes

- Migration (5.x → 6.0): the 5.x guide called `getPetById({ path: { petId: 1n } })` with the default `integerType: 'bigint'`; the 6.0 guide sets `integerType: 'number'` on the adapter and calls it with `petId: 1`; `cookies` is now a grouped key next to `path` / `query` / `headers` / `body` (migrate-to-v6 and the 6.0 guide)
- The 6.7.11 guide folds the 6.0.1 section "Use a different client for one call" into the `client` row of the key table (its `client: tenantClient` snippet is gone) and adds the "Path parameter names" case
- `result.error === undefined` as a success check relies on the example client always setting `error` on a failure (`error: body ?? { status: response.status }`); a custom client must do the same
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/calling-operations (text of the `@kubb/plugin-client@6.7.11` tag, `packages/plugin-client/docs/guides/calling-operations.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-authentication](./client-authentication.md)
- [client-validate-requests-and-responses](./client-validate-requests-and-responses.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
