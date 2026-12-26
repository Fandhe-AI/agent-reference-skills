# React Query Example

Example configuration that generates React Query (TanStack Query) helpers from an OpenAPI spec. `pluginReactQuery` detects the Fetch client (`@kubb/plugin-fetch`) automatically and calls the generated functions.

## kubb.config.ts

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginReactQuery } from '@kubb/plugin-react-query'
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
      }),
      // The slim client. pluginReactQuery auto-detects it (no `client` option needed) and the hooks
      // call its generated functions, surfacing `ResponseError` from the bundled `.kubb/client.ts`.
      pluginFetch({
        output: { path: './clients', mode: 'directory', barrel: { type: 'named' } },
        group: { type: 'tag' },
      }),
      pluginReactQuery({
        output: { path: './hooks', mode: 'directory', barrel: { type: 'named' } },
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
    "@kubb/plugin-react-query": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "@tanstack/react-query": "^5.108.7",
    "kubb": "catalog:",
    "react": "^19.3.1"
  },
  "devDependencies": {
    "@types/react": "catalog:",
    "typescript": "catalog:"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/react-query — `examples/react-query` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.ts`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-fetch` 6.10.1, `@kubb/plugin-react-query` 5.14.14; `@types/react` and `typescript`: use your project's version
- This config does not set `hooks: true`, so only the `queryOptions` / `mutationOptions` factories and keys are generated (the v5 default `hooks: false`). Set `hooks: true` to also get `use*` hooks (see [../plugins/plugin-react-query.md](../plugins/plugin-react-query.md))
- Replaces the v3/v4 shape (`client: { bundle: true }`, `paramsType`, `transformers.name`, `QueryKey.getTransformer`). The package declares `node >=22.22`

## Related

- [../plugins/plugin-react-query.md](../plugins/plugin-react-query.md)
- [fetch.md](./fetch.md)
