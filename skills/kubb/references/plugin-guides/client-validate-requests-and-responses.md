# plugin-client: Validate requests and responses

Pass Zod schemas from `@kubb/plugin-zod` to your client and run them there. For Valibot, add `pluginValibot()` from `@kubb/plugin-valibot` instead of `pluginZod()`, and write `'valibot'` where this guide writes `'zod'`.

## Signature / Usage

### Pass the schemas

Add `pluginZod()` and set [`validator`](https://kubb.dev/extensions/kubb-labs/plugin-client/options#validator). Without `pluginZod()`, generation stops with an error.

Adapted (not in the official docs): `importPath` is `'../../client'` instead of the official `'../../../client'`, which resolves to `src/client.ts` only with `group: { type: 'tag' }`

```typescript
// kubb.config.ts
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { pluginClient } from '@kubb/plugin-client'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginZod(),
    pluginClient({ importPath: '../../client', validator: 'zod' }),
  ],
})
```

| `validator`           | Keys on `config.validator`            |
| --------------------- | ------------------------------------- |
| `'zod'`               | `response`, `error`                   |
| `{ response: 'zod' }` | `response`, `error`                   |
| `{ request: 'zod' }`  | `request`                             |
| `{ params: 'zod' }`   | `path`, `query`, `headers`, `cookies` |

Each generated call now carries the schemas:

```typescript
apiClient<AddPetResponses, ThrowOnError>({
  method: 'POST',
  url: '/pet',
  ...config,
  validator: { response: addPetResponseSchema, error: { 405: addPetStatus405Schema }, ...config.validator },
})
```

A per-call `validator` merges per key: `{ request }` adds a request schema and keeps the generated response schema. A per-call `error` replaces the whole error map.

### Run them in your client

Add `validator` to your `RequestConfig` and run each schema with `~standard.validate`, the [Standard Schema](https://standardschema.dev) method Zod implements:

```typescript
// src/client.ts
type Result = { value: unknown; issues?: undefined } | { issues: ReadonlyArray<unknown> }
type Schema = { '~standard': { validate: (value: unknown) => Result | Promise<Result> } }

export type RequestConfig = {
  // ...
  validator?: { request?: Schema; response?: Schema; error?: Schema | Record<string, Schema> }
}

// inside client(), after reading the body
const result = await config.validator?.response?.['~standard'].validate(body)
if (result && 'issues' in result && result.issues) throw new Error('Response validation failed')
const validatedBody = result && 'value' in result ? result.value : body
```

Return `validatedBody` as `data`, so a transforming schema takes effect.

`error` is keyed by status, such as `{ 404: schema, '5xx': schema, default: schema }`. Try the exact status, then its range, then `default`, and skip validation when none matches.

### Validate params

With `validator: { params: 'zod' }`, each call also passes its path, query, header, and cookie schemas:

```typescript
validator: {
  path: putEventPathSchema,
  query: putEventQuerySchema,
  headers: toHeadersStandardSchema(putEventHeadersSchema, putEventHeadersSchema.shape),
  ...config.validator,
}
```

1. Add `path`, `query`, `headers`, and `cookies` to the `validator` field of `RequestConfig`.
2. Run each on `config.path`, `config.query`, `config.headers`, or `config.cookies` before you build the URL and headers.
3. Send the values they return. The path and query schemas strip keys the spec does not declare.
4. Export `toHeadersStandardSchema` from your `importPath` module. Copy it from `@kubb/plugin-client/templates/standardSchema.ts`.

> [!WARNING]
> A `toHeadersStandardSchema` that returns the schema unchanged strips undeclared headers, such as an `Authorization` header your client adds. The template keeps them and matches declared headers in any casing.

## Notes

- The generated call imports `toHeadersStandardSchema` from the `importPath` module, so that module must export it or the generated code does not compile. The 6.7.11 guide says to copy it from `@kubb/plugin-client/templates/standardSchema.ts` (the 6.0.1 guide said the `.kubb/standardSchema.ts` that `@kubb/plugin-fetch` generates); `templates/standardSchema.ts` exists in the `@kubb/plugin-client@6.7.11` tarball
- Migration (5.x → 6.0): the generated `validator` now carries `error` as a map keyed by status (`{ 405: addPetStatus405Schema }`) instead of a single schema, and is spread before `...config.validator` so a per-call `validator` merges per key; `validator: { params: 'zod' }` is new (6.0.0 CHANGELOG: "Check an error body against the schema of its own status with a `validator.error` map")
- `importPath` was changed from the upstream guide: the upstream snippet omits `group` but points one directory higher, which assumes `group: { type: 'tag' }` (output in `src/gen/clients/<tag>/`). Without `group`, files go to `src/gen/clients/`, so `../../client` resolves to `src/client.ts` (see plugins/plugin-client.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/validate-requests-and-responses (text of the `@kubb/plugin-client@6.7.11` tag, `packages/plugin-client/docs/guides/validate-requests-and-responses.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-calling-operations](./client-calling-operations.md)
- [fetch-serialization](./fetch-serialization.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)
