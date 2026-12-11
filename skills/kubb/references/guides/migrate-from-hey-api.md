# Move from HeyAPI to Kubb

Start with the types, then replace one HeyAPI (`@hey-api/openapi-ts`) plugin at a time: the SDK and client, TanStack Query, and Zod. You can stop after any step. `@hey-api/openapi-ts` 0.99.0 fails on TypeScript 7, which Kubb supports.

## Signature / Usage

The examples move this HeyAPI config, which writes to `src/client`. The Kubb config is the result of every step below.

```typescript
import { defineConfig } from '@hey-api/openapi-ts'

export default defineConfig({
  input: './openapi.yaml',
  output: 'src/client',
  plugins: ['@hey-api/client-fetch', '@hey-api/typescript', '@hey-api/sdk', '@tanstack/react-query', 'zod'],
})
```

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginReactQuery } from '@kubb/plugin-react-query'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './openapi.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [
    pluginTs({ output: { path: 'types.ts' } }),
    // The Petstore URL is an example. Use your API's URL.
    pluginFetch({ baseURL: 'https://petstore3.swagger.io/api/v3', throwOnErrorDefault: false }),
    pluginReactQuery(),
    pluginZod(),
  ],
})
```

### Config options

| HeyAPI | Kubb |
| --- | --- |
| `input`, `output` | `input`, `output.path` |
| `@hey-api/typescript` | `pluginTs` |
| `@hey-api/client-fetch` with `@hey-api/sdk` | `pluginFetch` |
| `@hey-api/client-axios` with `@hey-api/sdk` | `pluginAxios` |
| `validator: true` on `@hey-api/sdk` | `validator` on `pluginFetch` |
| `@tanstack/react-query` | `pluginReactQuery` |
| `zod` | `pluginZod` |

### Generated code

| HeyAPI | Kubb |
| --- | --- |
| `GetPetByIdData` | `GetPetByIdOptions` |
| `GetPetByIdData['path']` | `GetPetByIdPath` |
| `GetPetByIdResponse` | `GetPetByIdStatus200Json` |
| `getPetById({ path: { petId: 1 } })` | Unchanged |
| `client.setConfig({ baseUrl, auth })` | `client.setConfig({ baseURL, auth })` |
| `client.interceptors.request.use()` | The same call. Set a header with `request.headers['X-Client'] = 'web'`, not `request.headers.set()` |
| `getPetByIdOptions(...)` | `getPetByIdQueryOptions(...)` |
| `addPetMutation()` | `addPetMutationOptions()` |
| `zPet`, `zGetPetByIdPath` | `petSchema`, `getPetByIdPathSchema` |

### Steps

1. Generate the types. Write every type into `src/gen/types.ts`, like HeyAPI's single `types.gen.ts`. `integerType: 'number'` keeps `int64` as `number` like HeyAPI, instead of Kubb's default `bigint`. Install the packages with `kubb add adapter-oas` and `kubb add plugin-ts` (`kubb add` needs the config file and leaves a plugin that is already in it unchanged), or with a package manager. Change the `generate` script to `kubb generate`, keep `src/client` until the last step (while paused, use `openapi-ts && kubb generate`), then replace the type imports:

```typescript
import type { GetPetByIdPath, GetPetByIdStatus200Json, Pet } from './gen/types'
```

2. Replace the SDK and client. Run `kubb add plugin-fetch` (or install `@kubb/plugin-fetch`) and set `baseURL` to your API's URL. `throwOnErrorDefault: false` keeps the HeyAPI behavior: an error status resolves with `error` set instead of throwing. Unlike HeyAPI, Kubb does not read the base URL from the spec's `servers`.

```typescript
import { client } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

client.setConfig({ auth: () => token })
client.interceptors.request.use((request) => {
  request.headers['X-Client'] = 'web'
  return request
})

const { data, error, status } = await getPetById({ path: { petId: 1 } })
```

3. Replace TanStack Query. Add `@kubb/plugin-react-query` after `pluginFetch`.

```typescript
import { useMutation, useQuery } from '@tanstack/react-query'
import { addPetMutationOptions } from './gen/hooks/useAddPet'
import { getPetByIdQueryOptions } from './gen/hooks/useGetPetById'

const { data } = useQuery(getPetByIdQueryOptions({ path: { petId: 1 } }))
const { mutate } = useMutation(addPetMutationOptions())
mutate({ body: { name: 'Rex', photoUrls: [] } })
```

4. Replace the Zod schemas. Add `@kubb/plugin-zod` (needs Zod 4). Kubb writes one file per schema and ends each name in `Schema`, where HeyAPI starts it with `z`.

```typescript
import { getPetByIdPathSchema } from './gen/zod/getPetByIdSchema'
import { petSchema } from './gen/zod/petSchema'

const pet = petSchema.parse(json)
const path = getPetByIdPathSchema.parse(params)
```

If `@hey-api/sdk` has `validator: true`, set `validator` on `pluginFetch` to check requests and responses against these schemas:

```typescript
pluginFetch({ validator: { request: 'zod', params: 'zod', response: 'zod' } }),
```

5. Remove HeyAPI. Once nothing imports from `src/client`, delete `src/client` and `openapi-ts.config.ts`, and uninstall `@hey-api/openapi-ts`.

## Notes

- Source: https://kubb.dev/docs/5.x/migrate/from-hey-api (docs/5.x/migrate/from-hey-api.md of kubb@5.40.0, retrieved 2026-12-10)
- Differences from HeyAPI (official text): the result also has `status`, and a check on it narrows `data` and `error`. With `throwOnError: true` on a call, HeyAPI throws the error body, while Kubb throws a `ResponseError` with the body in `error.data`. When an operation lists several security schemes, HeyAPI sends the token to each; Kubb sends the first one that `auth` returns a token for, so return the right credential per scheme: `client.setConfig({ auth: (scheme) => (scheme.type === 'apiKey' ? apiKey : token) })`.
- Condensed from the official page: the package-manager tabs (pnpm / npm / yarn / bun) and the HeyAPI "before" snippets are not reproduced; the Kubb-side snippets are verbatim.
- Migration (5.20 → 5.40): this page is new in the 5.40 docs (`docs/5.x/migrate/`). Version-to-version Kubb migration is in [migration-guide.md](./migration-guide.md).
- HeyAPI-specific names (`@hey-api/*`) belong to the other tool; Kubb's `plugin-fetch` / `plugin-axios` options are in the plugin pages.

## Related

- [migration-guide](./migration-guide.md)
- [migrate-from-orval](./migrate-from-orval.md)
- [migrate-from-openapi-typescript](./migrate-from-openapi-typescript.md)
- [recipes](./recipes.md)
