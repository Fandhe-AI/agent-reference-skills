# Cypress Example

Example configuration that generates Cypress request definitions from an OpenAPI spec. The first config writes types to a single `models.ts` file and Cypress helpers to per-tag folders; the second writes to a separate directory without grouping.

## kubb.config.js

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { pluginCypress } from '@kubb/plugin-cypress'
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

const input = './petStore.yaml'
export default defineConfig([
  {
    root: '.',
    input,
    adapter: adapterOas({ unknownType: 'unknown' }),
    output: {
      path: './src/gen',
      clean: true,
      lint: false,
      format: false,
      barrel: { type: 'named' },
    },
    plugins: [
      pluginTs({
        output: {
          path: 'models.ts',
          mode: 'file',
        },
      }),
      pluginCypress({
        output: {
          path: 'cypress',
          mode: 'directory',
        },
        group: {
          type: 'tag',
          name({ group }) {
            return `${group}Requests`
          },
        },
        baseURL: 'http://localhost:3000',
      }),
    ],
  },
  {
    root: '.',
    input,
    adapter: adapterOas({ unknownType: 'unknown' }),
    output: { path: './src/gen-v4', clean: true },
    plugins: [
      pluginTs({
        output: { path: 'models.ts', mode: 'file' },
      }),
      pluginCypress({
        output: { path: 'cypress', mode: 'directory' },
        baseURL: 'http://localhost:3000',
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
    "@kubb/plugin-cypress": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "kubb": "catalog:",
    "react": "^19.3.1"
  },
  "devDependencies": {
    "cypress": "^16.6.0",
    "typescript": "catalog:"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/cypress — `examples/cypress` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.js`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-cypress` 5.5.15; `typescript`: use your project's version
- The package declares `node >=22.22`. `generate` runs `KUBB_DISABLE_TELEMETRY=1 kubb generate`
- Replaces the v3/v4 shape (`@kubb/core`, `pluginOas`, `input: { path }`)

## Related

- [../plugins/plugin-cypress.md](../plugins/plugin-cypress.md)
