# SDK (class-based client) Example

Example configuration that generates a per-tag SDK class (`petStoreSDK`) from an OpenAPI spec with the `sdk` option of `@kubb/plugin-fetch`.

## kubb.config.ts

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

export default defineConfig({
  root: '.',
  input: './petStore.yaml',
  output: {
    path: './src/gen',
    postGenerate: ['npm run typecheck'],
    clean: true,
    format: false,
    lint: false,
  },
  adapter: adapterOas({ unknownType: 'unknown', enums: 'root' }),
  plugins: [
    pluginTs({
      output: { path: 'models', mode: 'directory' },
      group: { type: 'tag' },
    }),
    pluginFetch({
      output: {
        path: './sdk',
        mode: 'directory',
        barrel: { type: 'all', nested: true },
      },
      group: { type: 'tag' },
      sdk: { name: 'petStoreSDK' },
    }),
  ],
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
  "scripts": {
    "generate": "KUBB_DISABLE_TELEMETRY=1 kubb generate --config kubb.config.ts",
    "typecheck": "tsc"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/sdk — `examples/sdk` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (kubb.config.ts, package.json). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo.
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-fetch` 6.10.1
- The package.json description reads "SDK PetStore example using clientType: 'class'", but kubb.config.ts in this tag enables the class-style SDK through `sdk: { name: 'petStoreSDK' }` on `pluginFetch`; no `clientType` option appears in the config.
- `barrel: { type: 'all', nested: true }` is set on the SDK output; `adapterOas` uses `enums: 'root'`.

## Related

- [fetch.md](./fetch.md)
- [axios.md](./axios.md)
