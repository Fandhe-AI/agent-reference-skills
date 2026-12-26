# Move from HeyAPI to Kubb

## Signature / Usage

Replace one [HeyAPI](https://heyapi.dev) ([GitHub](https://github.com/hey-api/openapi-ts)) plugin at a time, and stop after any step.

### Who this is for

Projects that generate code into `src/client` with `@hey-api/openapi-ts` and its `typescript`, `sdk`, `client-fetch`, `@tanstack/react-query`, and `zod` plugins. Version 0.99.0 fails on TypeScript 7, which Kubb supports.

### Generate the types

Create this config, which writes every type into `src/gen/types.ts`, like HeyAPI's `types.gen.ts`. `integerType: 'number'` keeps `int64` as `number` instead of Kubb's default `bigint`.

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
kubb add adapter-oas
kubb add plugin-ts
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

Change the `generate` script from `openapi-ts` to `kubb generate` and run it. Keep `src/client` until the last step, or run `openapi-ts && kubb generate` while you pause. Replace the type imports with the names in [What changes in generated code](#what-changes-in-generated-code), then run your type check.

### Replace the SDK and client

Add `@kubb/plugin-fetch`, which writes one function per operation and needs no client package. Unlike HeyAPI, Kubb does not read the base URL from the spec's `servers`, so set `baseURL`:

```typescript [kubb.config.ts]
pluginFetch({ baseURL: 'https://petstore3.swagger.io/api/v3', throwOnErrorDefault: false }),
```

`throwOnErrorDefault: false` keeps the HeyAPI behavior: an error status resolves with `error` set instead of throwing. Run `kubb generate` and replace each import. Calls keep their shape, and the result also has `status`, which narrows `data` and `error`:

```typescript [HeyAPI]
import { getPetById } from './client'
import { client } from './client/client.gen'

client.interceptors.request.use((request) => {
  request.headers.set('X-Client', 'web')
  return request
})
const { data, error } = await getPetById({ path: { petId: 1 } })
```

```typescript [Kubb]
import { client } from './gen/.kubb/client'
import { getPetById } from './gen/clients/getPetById'

client.interceptors.request.use((request) => {
  request.headers['X-Client'] = 'web'
  return request
})
const { data, error, status } = await getPetById({ path: { petId: 1 } })
```

[Configure requests](../plugin-guides/fetch-base-url.md) covers `auth` and interceptors.

### Replace TanStack Query

Add [`@kubb/plugin-react-query`](../plugins/plugin-react-query.md) after `pluginFetch`. Run `kubb generate` and rename the options imports from `./client/@tanstack/react-query.gen`, such as `getPetByIdOptions` to `getPetByIdQueryOptions` from `./gen/hooks/useGetPetById`.

### Replace the Zod schemas

Upgrade `zod` to v4 if the app is on Zod 3, then add [`@kubb/plugin-zod`](../plugins/plugin-zod.md). Kubb writes one file per schema, such as `petSchema` in `./gen/zod/petSchema`. If `@hey-api/sdk` has `validator: true`, set `validator: { request: 'zod', params: 'zod', response: 'zod' }` on `pluginFetch`.

### Remove HeyAPI

Once nothing imports from `src/client`, delete it and `openapi-ts.config.ts`, and uninstall `@hey-api/openapi-ts`.

### Option mapping

| HeyAPI                                      | Kubb                                                                                 |
| ------------------------------------------- | ------------------------------------------------------------------------------------ |
| `input`, `output`                           | `input`, `output.path`                                                               |
| `@hey-api/typescript`                       | [`pluginTs`](../plugins/plugin-ts.md)                                        |
| `@hey-api/client-fetch` with `@hey-api/sdk` | [`pluginFetch`](../plugins/plugin-fetch.md)                                  |
| `@hey-api/client-axios` with `@hey-api/sdk` | [`pluginAxios`](../plugins/plugin-axios.md)                                  |
| `validator: true` on `@hey-api/sdk`         | [`validator`](../plugins/plugin-fetch.md#validator) on `pluginFetch` |
| `@tanstack/react-query`                     | [`pluginReactQuery`](../plugins/plugin-react-query.md)                       |
| `zod`                                       | [`pluginZod`](../plugins/plugin-zod.md)                                      |

### What changes in generated code

A response type is named after its status. When a response has more than one media type, as `getPetById` has JSON and XML in the Petstore spec, each type gets a suffix such as `Json`, and `GetPetByIdStatus200` is their union. Schema types keep their names.

| HeyAPI                                | Kubb                                  |
| ------------------------------------- | ------------------------------------- |
| `GetPetByIdData`                      | `GetPetByIdOptions`                   |
| `GetPetByIdData['path']`              | `GetPetByIdPath`                      |
| `GetPetByIdResponse`                  | `GetPetByIdStatus200Json`             |
| `client.setConfig({ baseUrl, auth })` | `client.setConfig({ baseURL, auth })` |
| `request.headers.set()`               | `request.headers['X-Client'] = 'web'` |
| `getPetByIdOptions(...)`              | `getPetByIdQueryOptions(...)`         |
| `addPetMutation()`                    | `addPetMutationOptions()`             |
| `zPet`, `zGetPetByIdPath`             | `petSchema`, `getPetByIdPathSchema`   |

### Known gaps

- With `throwOnError: true` on a call, HeyAPI throws the error body. Kubb throws a `ResponseError` with the body in `error.data`. See [Handle errors](../plugin-guides/fetch-error-handling.md).
- When an operation lists several security schemes, HeyAPI sends the token to each. Kubb sends the first security requirement whose schemes all get a token from `auth`, so return the right credential per scheme: `auth: (scheme) => (scheme.type === 'apiKey' ? apiKey : token)`.

## Notes

- Migration (5.20 → 5.40): this page is new in the 5.40 docs (`docs/5.x/migrate/`). Version-to-version Kubb migration is in [migration-guide.md](./migration-guide.md).
- Source: https://kubb.dev/docs/5.x/migrate/from-hey-api (`docs/5.x/migrate/from-hey-api.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [migration-guide](./migration-guide.md)
- [migrate-from-orval](./migrate-from-orval.md)
- [migrate-from-openapi-typescript](./migrate-from-openapi-typescript.md)
- [recipes](./recipes.md)
