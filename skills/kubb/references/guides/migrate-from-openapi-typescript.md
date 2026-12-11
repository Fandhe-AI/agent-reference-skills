# Move from openapi-typescript to Kubb

Start with the types, then replace `openapi-fetch` and `openapi-react-query`. You can stop after any step. openapi-typescript gets no more updates (security fixes included), and `openapi-fetch` and `openapi-react-query` are in maintenance mode, per the official page. openapi-typescript 7.13.0 needs TypeScript 5 and fails on TypeScript 7, which Kubb supports.

## Signature / Usage

| openapi-typescript | Kubb |
| --- | --- |
| `components['schemas']['Pet']` | `Pet` |
| `paths['/pet/{petId}']['get']['parameters']['path']` | `GetPetByIdPath` |
| `paths['/pet/{petId}']['get']['responses'][200]['content']['application/json']` | `GetPetByIdStatus200Json` |
| `--enum` | `enum: { type: 'enum' }` on `pluginTs` |
| `client.GET('/pet/{petId}', { params: { path: { petId: 1 } } })` | `getPetById({ path: { petId: 1 } })` |
| `createClient({ baseUrl })` | `client.setConfig({ baseURL })` |
| `client.use({ onRequest })` | `client.interceptors.request.use()` |
| `$api.useQuery('get', '/pet/{petId}', ...)` | `useQuery(getPetByIdQueryOptions(...))` |
| `$api.useMutation('post', '/pet')` | `useMutation(addPetMutationOptions())` |

### Steps

1. Generate the types. `integerType: 'number'` keeps `int64` as `number` like openapi-typescript, instead of Kubb's default `bigint`. Every type goes into `src/gen/types.ts`, like the single `schema.d.ts`. Install with `kubb add adapter-oas` and `kubb add plugin-ts`. Change the `generate` script to `kubb generate`; keep `schema.d.ts` until the last step because `openapi-fetch` reads it (while paused, run both commands in the script).

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './openapi.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [pluginTs({ output: { path: 'types.ts' } })],
})
```

2. Replace the type lookups. Kubb exports each type by name, named after the schema or the `operationId`:

```typescript
import type { GetPetByIdPath, Pet } from './gen/types'
```

3. Replace `openapi-fetch`. Run `kubb add plugin-fetch` and set the options. `throwOnErrorDefault: false` keeps the `openapi-fetch` behavior: an error status resolves with `error` set instead of throwing.

```typescript
import { pluginFetch } from '@kubb/plugin-fetch'

// ...
plugins: [
  pluginTs({ output: { path: 'types.ts' } }),
  pluginFetch({ baseURL: 'https://petstore.swagger.io/v2', throwOnErrorDefault: false }),
],
```

```typescript
import { client } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

client.interceptors.request.use((request) => {
  request.headers['Authorization'] = `Bearer ${token}`
  return request
})

const { data, error, status } = await getPetById({ path: { petId: 1 } })
```

Like the middleware, the interceptor sends the header on every request. To send it only to operations that declare a security scheme, set `auth` instead. It gets each scheme, and its return value goes where the scheme says, such as the `api_key` header:

```typescript
client.setConfig({ auth: (scheme) => (scheme.type === 'apiKey' ? apiKey : token) })
```

4. Replace `openapi-react-query`. Add `@kubb/plugin-react-query` after `pluginFetch`.

```typescript
import { useMutation, useQuery } from '@tanstack/react-query'
import { addPetMutationOptions } from './gen/hooks/useAddPet'
import { getPetByIdQueryOptions } from './gen/hooks/useGetPetById'

const { data } = useQuery(getPetByIdQueryOptions({ path: { petId: 1 } }))
const { mutate } = useMutation(addPetMutationOptions())
mutate({ body: { name: 'Rex', photoUrls: [] } })
```

5. Remove openapi-typescript. Once nothing imports `schema.d.ts`, `openapi-fetch`, or `openapi-react-query`, delete `schema.d.ts` and uninstall `openapi-typescript`, `openapi-fetch`, and `openapi-react-query`.

## Notes

- Source: https://kubb.dev/docs/5.x/migrate/from-openapi-typescript (kubb@5.40.0 docs/5.x/migrate/from-openapi-typescript.md, retrieved 2026-12-10)
- Condensed from the official page: the package-manager tabs (pnpm / npm / yarn / bun) and the openapi-typescript / openapi-fetch / openapi-react-query "before" snippets are not reproduced; the Kubb-side snippets are verbatim.
- Migration (5.20 → 5.40): this page is new in the 5.40 docs (`docs/5.x/migrate/`). Version-to-version Kubb migration is in [migration-guide.md](./migration-guide.md).

## Related

- [migration-guide](./migration-guide.md)
- [migrate-from-hey-api](./migrate-from-hey-api.md)
- [migrate-from-orval](./migrate-from-orval.md)
