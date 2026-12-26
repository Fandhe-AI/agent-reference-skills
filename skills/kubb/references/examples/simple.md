# Simple Example

Example configuration that generates basic code from an OpenAPI spec into single-file outputs. Combines Redoc documentation, types, a Fetch client, React Query, and Zod in one config.

## kubb.config.js

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { parserTs, parserTsx } from '@kubb/parser-ts'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginReactQuery } from '@kubb/plugin-react-query'
import { pluginRedoc } from '@kubb/plugin-redoc'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { defineConfig } from 'kubb/config'

export default defineConfig([
  {
    name: 'petStore',
    root: '.',
    input: './petStore.yaml',
    output: {
      path: './src/gen',
      clean: true,
      barrel: { type: 'named' },
      lint: false,
      format: 'auto',
      postGenerate: ['npm run typecheck'],
    },
    adapter: adapterOas({ unknownType: 'unknown', enums: 'root' }),
    parsers: [parserTs({ extension: { '.ts': '' } }), parserTsx()],
    plugins: [
      pluginRedoc({
        output: {
          path: './docs/index.html',
        },
      }),
      pluginTs({
        output: { path: 'models.ts', mode: 'file' },
      }),
      pluginFetch({
        output: { path: './clients', mode: 'directory', barrel: { type: 'named' } },
      }),
      pluginReactQuery({
        output: {
          path: './hooks.ts',
          mode: 'file',
        },
      }),
      pluginZod({
        output: {
          path: './zod.ts',
          mode: 'file',
        },
      }),
    ],
  },
])
```

## Dependencies

```json
{
  "dependencies": {
    "@kubb/adapter-oas": "catalog:",
    "@kubb/parser-ts": "catalog:",
    "@kubb/plugin-fetch": "workspace:*",
    "@kubb/plugin-react-query": "workspace:*",
    "@kubb/plugin-redoc": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "@kubb/plugin-zod": "workspace:*",
    "@tanstack/react-query": "^5.108.7",
    "axios": "^1.22.0",
    "kubb": "catalog:",
    "react": "^19.3.1",
    "typescript": "catalog:",
    "zod": "^4.6.7"
  }
}
```

## Run

```bash
npx kubb generate --config kubb.config.js
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/simple-single — `examples/simple-single` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.js`, `package.json`). The official example is named `simple-single`. `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-fetch` 6.10.1, `@kubb/plugin-react-query` 5.14.14, `@kubb/plugin-redoc` 5.2.22, `@kubb/plugin-zod` 5.14.4; `@kubb/parser-ts` `^5.42.0` (catalog range at the tag); `typescript`: use your project's version
- Replaces the earlier minimal v3/v4 shape (`@kubb/core`, `pluginOas()`, `input: { path }`)
- Single-file outputs (`mode: 'file'`) get no barrel of their own; the root barrel re-exports the file directly. The explicit `parsers` array replaces the default set

## Related

- [typescript.md](./typescript.md)
- [advanced.md](./advanced.md)
