# Fetch Client Example

Example configuration that generates a Fetch-based client from an OpenAPI spec with `@kubb/plugin-fetch`.

## kubb.config.ts

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

export default defineConfig(() => {
  return {
    root: '.',
    input: './petStore.yaml',
    output: {
      path: './src/gen',
      postGenerate: ['npm run typecheck'],
      clean: true,
      barrel: { type: 'named' },
      format: false,
      lint: false,
    },
    adapter: adapterOas({ unknownType: 'unknown', server: { index: 0 } }),
    plugins: [
      pluginTs({
        output: { path: 'models', mode: 'directory', barrel: { type: 'named' } },
        group: { type: 'tag' },
        // `src/index.ts` passes `GetPetByIdResponses` to `isResponseError`, which needs the named operation types.
        operations: 'export',
        // deletePet's path/header params cover issue #875 (interface params reaching the
        // client's RequestConfig). Everything else keeps the default `type` alias.
        override: [{ type: 'operationId', pattern: 'deletePet', options: { syntaxType: 'interface' } }],
      }),
      pluginFetch({
        output: { path: './clients', mode: 'directory', barrel: { type: 'named' } },
        group: { type: 'tag' },
      }),
    ],
  }
})
```

## Dependencies

```json
{
  "dependencies": {
    "@kubb/adapter-oas": "catalog:",
    "@kubb/plugin-fetch": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "kubb": "catalog:"
  },
  "devDependencies": {
    "@kubb/build": "catalog:",
    "typescript": "catalog:"
  },
  "scripts": {
    "generate": "KUBB_DISABLE_TELEMETRY=1 kubb generate --config kubb.config.ts",
    "typecheck": "tsc && tsc -p tsconfig.strict.json"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/fetch — `examples/fetch` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.ts`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-fetch` 6.10.1; `typescript`: use your project's version
- The generated code calls the global `fetch`, so no HTTP client package is needed. The package declares `node >=22.22`. Its `typecheck` script also runs `tsc -p tsconfig.strict.json`, a strict tsconfig (`exactOptionalPropertyTypes`, `noUncheckedIndexedAccess`, `isolatedDeclarations`, ...) that includes `./src/gen/.kubb/**/*` to check the generated client runtime
- Replaces the v3/v4 shape (`@kubb/core`, `pluginOas`, `pluginClient({ client: 'fetch' })`, `hooks.done`)
- Migration (6.0.1 → 6.9.2 tag): the config now sets `operations: 'export'` on `pluginTs`, because `@kubb/plugin-ts` 6 defaults to `'inline'` and `src/index.ts` passes `GetPetByIdResponses` to `isResponseError` (see plugin-guides `ts-migrate-to-v6`); `package.json` gained the `@kubb/build` devDependency (`catalog:`). The example's `src/index.ts` now imports `isResponseError` and `ResponseError` from `./gen/index.ts`, which is not part of this page

## Related

- [axios.md](./axios.md)
- [client.md](./client.md)
- [../plugins/plugin-fetch.md](../plugins/plugin-fetch.md)
