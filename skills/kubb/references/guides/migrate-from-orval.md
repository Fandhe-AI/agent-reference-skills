# Move from orval to Kubb

Start with the types, then replace one orval output at a time: the client, the query hooks, the Zod schemas, and the mocks. You can stop after any step.

## Signature / Usage

The examples move this orval config, which writes to `src/api`. The Kubb config is the result of every step below.

```typescript
import { defineConfig } from 'orval'

export default defineConfig({
  petstore: {
    input: './openapi.yaml',
    output: {
      mode: 'tags-split',
      target: './src/api',
      schemas: './src/api/model',
      client: 'react-query',
      httpClient: 'fetch',
      mock: true,
    },
  },
  petstoreZod: {
    input: './openapi.yaml',
    output: {
      mode: 'tags-split',
      target: './src/api',
      client: 'zod',
      fileExtension: '.zod.ts',
    },
  },
})
```

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFaker } from '@kubb/plugin-faker'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginMsw } from '@kubb/plugin-msw'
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
    pluginReactQuery({ hooks: true }),
    pluginZod(),
    pluginFaker(),
    pluginMsw({ baseURL: 'https://petstore3.swagger.io/api/v3', parser: 'faker', handlers: true }),
  ],
})
```

### Config options

| orval | Kubb |
| --- | --- |
| `output.schemas` | `pluginTs` |
| `httpClient: 'fetch'` | `pluginFetch` |
| `httpClient: 'axios'` | `pluginAxios` |
| `output.baseUrl` | `baseURL` on `pluginFetch` |
| `mode: 'tags-split'` | `group: { type: 'tag' }` on each plugin. It needs directory output, so remove the `output` option from `pluginTs` first |
| A custom `mutator` | `client.setConfig()` and `client.interceptors` |
| `client: 'react-query'` | `pluginReactQuery({ hooks: true })` |
| `client: 'zod'` | `pluginZod` |
| `mock: true` | `pluginMsw` and `pluginFaker` |

### Generated code

| orval | Kubb |
| --- | --- |
| `Pet` from `./api/model` | `Pet` from `./gen/types` |
| `PetStatus` | `petStatusEnum` and `PetStatusEnumKey` |
| `getPetById(1)` | `getPetById({ path: { petId: 1 } })` |
| `useGetPetById(1)` | `useGetPetById({ path: { petId: 1 } })` |
| `mutate({ data: pet })` | `mutate({ body: pet })` |
| `GetPetByIdResponse` (Zod) | `petSchema` |
| `getGetPetByIdMockHandler()` | `getPetByIdHandler()` |
| `getPetMock()` | `handlers` |
| `getGetPetByIdResponseMock()` | `createPet()` |

### Steps

1. Generate the types. `integerType: 'number'` keeps `int64` as `number` like orval, instead of Kubb's default `bigint`. Install with `kubb add adapter-oas` and `kubb add plugin-ts` (`kubb add` needs the config file). Change the `generate` script to `kubb generate`; keep `src/api` until the last step (while paused, use `orval && kubb generate`). Then replace the model imports:

```typescript
import type { Pet, PetStatusEnumKey } from './gen/types'
import { petStatusEnum } from './gen/types'

const status: PetStatusEnumKey = petStatusEnum.available
```

2. Replace the client. Run `kubb add plugin-fetch` and set `baseURL` to your API's URL. `throwOnErrorDefault: false` keeps the behavior of orval's fetch client: an error status resolves instead of throwing. Kubb puts the error body in `error`, not `data`, and leaves `data` undefined.

```typescript
import { client } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

client.interceptors.request.use((request) => {
  request.headers['Authorization'] = `Bearer ${token}`
  return request
})

const { data, error, status } = await getPetById({ path: { petId: 1 } })
```

The interceptor sends the header on every request, like a custom `mutator`. To send a credential only to operations that declare a security scheme, set `auth` instead:

```typescript
client.setConfig({ auth: (scheme) => (scheme.type === 'apiKey' ? apiKey : token) })
```

3. Replace the query hooks. Add `@kubb/plugin-react-query` after `pluginFetch`, and set `hooks: true` to get hooks such as `useGetPetById`. Without it, the plugin writes only the query and mutation options and keys. Unlike hooks on orval's fetch client, a hook's `data` holds the response body (not `{ data, status, headers }`), and an error status goes to the hook's `error` and `onError`, whatever `throwOnErrorDefault` says.

```typescript
import { useAddPet } from './gen/hooks/useAddPet'
import { useGetPetById } from './gen/hooks/useGetPetById'

const { data: pet } = useGetPetById({ path: { petId: 1 } })

const { mutate } = useAddPet()
mutate({ body: { name: 'Rex', photoUrls: [] } })
```

4. Replace the Zod schemas. Add `@kubb/plugin-zod` (needs Zod 4). orval inlines the model in each operation schema. Kubb writes one schema per model, such as `petSchema`, and the operation schemas refer to it.

```typescript
import { getPetByIdPathSchema } from './gen/zod/getPetByIdSchema'
import { petSchema } from './gen/zod/petSchema'

const pet = petSchema.parse(json)
const path = getPetByIdPathSchema.parse(params)
```

5. Replace the mocks. Add `@kubb/plugin-faker` and `@kubb/plugin-msw` (the generated code needs MSW 3 and `@faker-js/faker` 10). `parser: 'faker'` makes a handler return generated data like orval's mocks, and `handlers: true` exports every handler as one list.

```typescript
import { setupServer } from 'msw/node'
import { getPetByIdHandler } from './gen/handlers/getPetByIdHandler'
import { handlers } from './gen/handlers/handlers'
import { createPet } from './gen/mocks/createPet'

export const server = setupServer(getPetByIdHandler({ name: 'Rex', photoUrls: [] }), ...handlers)

const pet = createPet({ name: 'Rex' })
```

`handlers` holds every operation, where orval has one list per tag.

6. Remove orval. Once nothing imports from `src/api`, delete `src/api` and `orval.config.ts`, and uninstall `orval`.

## Notes

- Source: https://kubb.dev/docs/5.x/migrate/from-orval (docs/5.x/migrate/from-orval.md of kubb@5.40.0, retrieved 2026-12-10)
- Condensed from the official page: the package-manager tabs (pnpm / npm / yarn / bun) and the orval "before" snippets are not reproduced; the Kubb-side snippets are verbatim.
- Migration (5.20 → 5.40): this page is new in the 5.40 docs (`docs/5.x/migrate/`). Version-to-version Kubb migration is in [migration-guide.md](./migration-guide.md).

## Related

- [migration-guide](./migration-guide.md)
- [migrate-from-hey-api](./migrate-from-hey-api.md)
- [migrate-from-openapi-typescript](./migrate-from-openapi-typescript.md)
