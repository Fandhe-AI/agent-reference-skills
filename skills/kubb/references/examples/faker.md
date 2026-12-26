# Faker Example

Example configuration that generates Faker.js mock-data factories from an OpenAPI spec (CommonJS `kubb.config.cjs`, two generations defined as an array).

## kubb.config.cjs

```javascript
const { defineConfig } = require('kubb')

const { adapterOas } = require('@kubb/adapter-oas')
const { pluginFaker } = require('@kubb/plugin-faker')
const { pluginTs } = require('@kubb/plugin-ts')

module.exports = defineConfig(() => {
  return [
    {
      root: '.',
      input: './petStore.yaml',
      output: {
        path: './src/gen',
        lint: false,
        format: false,
        clean: true,
        postGenerate: ['npm run typecheck'],
      },
      adapter: adapterOas({ unknownType: 'unknown' }),
      plugins: [
        pluginTs({
          output: {
            path: 'models',
            mode: 'directory',
          },
        }),
        pluginFaker({
          output: {
            path: './tag',
            mode: 'directory',
          },
          include: [
            {
              type: 'tag',
              pattern: 'store',
            },
          ],
          typeMode: 'schema',
        }),
      ],
    },
    {
      root: '.',
      input: './petStore.yaml',
      output: {
        path: './src/gen',
        lint: false,
        format: false,
        postGenerate: ['npm run typecheck'],
      },
      adapter: adapterOas({ unknownType: 'unknown', dateType: 'string' }),
      plugins: [
        pluginTs({
          output: {
            path: 'models',
            mode: 'directory',
          },
        }),
        pluginFaker({
          output: {
            path: './faker',
            mode: 'directory',
          },
          include: [
            {
              type: 'operationId',
              pattern: 'updatePet',
            },
          ],
          exclude: [
            {
              type: 'tag',
              pattern: 'store',
            },
          ],
          override: [
            {
              type: 'schemaName',
              pattern: /Order/i,
              options: {
                dateParser: 'dayjs',
              },
            },
          ],
        }),
      ],
    },
  ]
})
```

## Dependencies

```json
{
  "dependencies": {
    "@faker-js/faker": "^10.6.0",
    "@kubb/adapter-oas": "catalog:",
    "@kubb/plugin-faker": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "dayjs": "^1.11.23",
    "kubb": "catalog:",
    "react": "^19.3.1"
  },
  "devDependencies": {
    "typescript": "catalog:"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/faker — `examples/faker` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.cjs`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-faker` 5.6.16; `typescript`: use your project's version
- The package is `"type": "commonjs"` and declares `node >=22.22`. The config shows `typeMode: 'schema'`, a per-schema `override` of `dateParser: 'dayjs'`, and `include` / `exclude` filters
- This example uses `resolverFaker` only in the advanced example; the v5 plugin no longer accepts `paramsCasing` / `mapper` (see [../plugins/plugin-faker.md](../plugins/plugin-faker.md))

## Related

- [../plugins/plugin-faker.md](../plugins/plugin-faker.md)
- [msw.md](./msw.md)
