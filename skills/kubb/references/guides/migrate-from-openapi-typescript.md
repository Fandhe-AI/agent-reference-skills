# Move from openapi-typescript to Kubb

## Signature / Usage

Replace [openapi-typescript](https://openapi-ts.dev) ([GitHub](https://github.com/openapi-ts/openapi-typescript)), `openapi-fetch`, and `openapi-react-query` one at a time, and stop after any step.

### Who this is for

Projects that generate a `schema.d.ts` with openapi-typescript. It gets [no more updates, security fixes included](https://github.com/openapi-ts/openapi-typescript/issues/2874), and `openapi-fetch` and `openapi-react-query` are in [maintenance mode](https://github.com/openapi-ts/openapi-typescript/discussions/2559). Version 7.13.0 needs TypeScript 5 and fails on TypeScript 7, which Kubb supports.

### Generate the types

Create this config, which writes every type into `src/gen/types.ts`. `integerType: 'number'` keeps `int64` as `number` instead of Kubb's default `bigint`.

```typescript [kubb.config.ts]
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

Install the packages it imports. `kubb add` needs the config file, adds the plugin to `plugins`, and leaves one already there unchanged. With a package manager, add each import and plugin call yourself. Later steps add plugins the same way, such as `kubb add plugin-fetch`.

```shell [kubb]
npm install -D kubb
npx kubb add adapter-oas
npx kubb add plugin-ts
```

```shell [pnpm]
pnpm add -D kubb @kubb/adapter-oas @kubb/plugin-ts
```

```shell [npm]
npm install -D kubb @kubb/adapter-oas @kubb/plugin-ts
```

```shell [yarn]
yarn add -D kubb @kubb/adapter-oas @kubb/plugin-ts
```

```shell [bun]
bun add -d kubb @kubb/adapter-oas @kubb/plugin-ts
```

Change the `generate` script to `kubb generate` and run it. Keep `schema.d.ts` until the last step, since `openapi-fetch` reads it, and keep running openapi-typescript before `kubb generate` while you pause. Replace each type lookup with its [named type](#what-changes-in-generated-code) and run your type check.

### Replace openapi-fetch

Add `@kubb/plugin-fetch`, which writes a function per operation:

```typescript [kubb.config.ts]
pluginFetch({ baseURL: 'https://petstore.swagger.io/v2', throwOnErrorDefault: false }),
```

`throwOnErrorDefault: false` keeps the `openapi-fetch` behavior: an error status resolves with `error` set instead of throwing. Run `kubb generate` and replace each call:

```typescript [openapi-fetch]
const client = createClient<paths>({ baseUrl: 'https://petstore.swagger.io/v2' })
client.use({
  onRequest({ request }) {
    request.headers.set('Authorization', `Bearer ${token}`)
    return request
  },
})
const { data, error } = await client.GET('/pet/{petId}', { params: { path: { petId: 1 } } })
```

```typescript [Kubb]
import { client } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

client.interceptors.request.use((request) => {
  request.headers['Authorization'] = `Bearer ${token}`
  return request
})
const { data, error, status } = await getPetById({ path: { petId: 1 } })
```

Like the middleware, the interceptor sends the header on every request. To send a credential only to operations that declare a security scheme, set `auth: (scheme) => (scheme.type === 'apiKey' ? apiKey : token)` with `client.setConfig()`. [Configure requests](../plugin-guides/fetch-base-url.md) covers both.

### Replace openapi-react-query

Add [`@kubb/plugin-react-query`](../plugins/plugin-react-query.md) after `pluginFetch`. Run `kubb generate` and replace each call:

```typescript [openapi-react-query]
const { data } = $api.useQuery('get', '/pet/{petId}', { params: { path: { petId: 1 } } })
const { mutate } = $api.useMutation('post', '/pet')
```

```typescript [Kubb]
import { useMutation, useQuery } from '@tanstack/react-query'
import { addPetMutationOptions } from './gen/hooks/useAddPet'
import { getPetByIdQueryOptions } from './gen/hooks/useGetPetById'

const { data } = useQuery(getPetByIdQueryOptions({ path: { petId: 1 } }))
const { mutate } = useMutation(addPetMutationOptions())
```

### Remove openapi-typescript

Once nothing imports `schema.d.ts`, `openapi-fetch`, or `openapi-react-query`, delete `schema.d.ts` and uninstall all three packages.

### Option mapping

| openapi-typescript          | Kubb                                                                                       |
| --------------------------- | ------------------------------------------------------------------------------------------ |
| The CLI with `-o`           | [`pluginTs`](../plugins/plugin-ts.md) with `output: { path: 'types.ts' }`          |
| `--enum`                    | [`enum: { type: 'enum' }`](../plugins/plugin-ts.md) on `pluginTs` |
| `openapi-fetch`             | [`pluginFetch`](../plugins/plugin-fetch.md)                                        |
| `createClient({ baseUrl })` | `client.setConfig({ baseURL })`                                                            |
| `client.use({ onRequest })` | `client.interceptors.request.use()`                                                        |
| `openapi-react-query`       | [`pluginReactQuery`](../plugins/plugin-react-query.md)                             |

### What changes in generated code

A response type is named after its status, such as `GetPetByIdStatus200`. When the response has more than one media type, as `getPetById` has JSON and XML in the Petstore spec, each gets a suffix, such as `GetPetByIdStatus200Json`.

| openapi-typescript                                                              | Kubb                      |
| ------------------------------------------------------------------------------- | ------------------------- |
| `components['schemas']['Pet']`                                                  | `Pet`                     |
| `paths['/pet/{petId}']['get']['parameters']['path']`                            | `GetPetByIdPath`          |
| `paths['/pet/{petId}']['get']['responses'][200]['content']['application/json']` | `GetPetByIdStatus200Json` |

### Known gaps

Kubb writes no `paths` or `components` type to index by URL, method, or schema name. Code that builds types from those lookups needs the named type of each operation instead.

## Notes

- Migration (5.20 → 5.40): this page is new in the 5.40 docs (`docs/5.x/migrate/`). Version-to-version Kubb migration is in [migration-guide.md](./migration-guide.md).
- Adapted (not in the official docs): the `kubb` install example runs the locally installed CLI as `npx kubb add`; a dev dependency is not on the shell `PATH`.
- Source: https://kubb.dev/docs/5.x/migrate/from-openapi-typescript (`docs/5.x/migrate/from-openapi-typescript.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [migration-guide](./migration-guide.md)
- [migrate-from-hey-api](./migrate-from-hey-api.md)
- [migrate-from-orval](./migrate-from-orval.md)
