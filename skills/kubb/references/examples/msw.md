# MSW Example

Example configuration that generates MSW (Mock Service Worker) handlers and Faker mocks from an OpenAPI spec.

## kubb.config.js

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFaker } from '@kubb/plugin-faker'
import { pluginMsw } from '@kubb/plugin-msw'
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

export default defineConfig(() => {
  return {
    root: '.',
    input: './petStore.yaml',
    output: {
      path: './src/gen',
      clean: true,
      lint: false,
      format: false,
      postGenerate: ['npm run typecheck'],
    },
    adapter: adapterOas({ unknownType: 'unknown', enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'models',
          mode: 'directory',
        },
      }),
      pluginFaker({
        output: {
          path: './mocks',
          mode: 'directory',
        },
        group: {
          type: 'tag',
          name({ group }) {
            return `${group}Mocks`
          },
        },
        seed: [220],
      }),
      pluginMsw({
        output: {
          path: './msw',
          mode: 'directory',
        },
        handlers: true,
        group: {
          type: 'tag',
          name({ group }) {
            return `${group}/Handlers`
          },
        },
        baseURL: 'http://localhost:3000',
      }),
    ],
  }
})
```

## Dependencies

```json
{
  "dependencies": {
    "@faker-js/faker": "^10.6.0",
    "@kubb/adapter-oas": "catalog:",
    "@kubb/plugin-faker": "workspace:*",
    "@kubb/plugin-msw": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "@msw/serve": "^0.11.0",
    "kubb": "catalog:",
    "msw": "^3.0.11"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/msw — `examples/msw` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.js`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15, `@kubb/plugin-faker` 5.6.16, `@kubb/plugin-msw` 6.4.7
- This config does not set `parser: 'faker'`, so handlers use the default `data` parser (see [../plugins/plugin-msw.md](../plugins/plugin-msw.md)). The package script `start:server` runs `bun ./src/server.ts` and declares `node >=22.22`
- Migration (5.11 → 5.20): `@kubb/plugin-msw` 6.0.0 generates handlers for MSW 3 and needs `msw@^3.0.0` (imports `http` / `HttpResponse` / `HttpResponseResolver` from `msw/http`). The example's dev server package changed from `@mswjs/http-middleware` to `@msw/serve` and `@types/express` was dropped
- Replaces the v3/v4 shape (`@kubb/core`, `pluginOas`, `input: { path }`)

## Related

- [../plugins/plugin-msw.md](../plugins/plugin-msw.md)
- [faker.md](./faker.md)
