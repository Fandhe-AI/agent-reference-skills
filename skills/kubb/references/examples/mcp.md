# MCP Example

Example configuration that generates an MCP (Model Context Protocol) server from an OpenAPI spec. `pluginMcp` detects the registered Axios client, and the handlers call the generated `<op>` functions.

## kubb.config.ts

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { parserTs, parserTsx } from '@kubb/parser-ts'
import { pluginAxios } from '@kubb/plugin-axios'
import { pluginMcp } from '@kubb/plugin-mcp'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { defineConfig } from 'kubb/config'

export default defineConfig(() => {
  return {
    root: '.',
    input: './petStore.yaml',
    adapter: adapterOas({ unknownType: 'unknown', validate: false, integerType: 'number', enums: 'root' }),
    output: {
      path: './src/gen',
      postGenerate: ['npm run typecheck', 'oxfmt ./', 'oxlint --fix ./src'],
      clean: true,
      barrel: { type: 'all' },
      format: false,
      lint: false,
    },
    parsers: [parserTs(), parserTsx()],
    plugins: [
      pluginTs({
        output: { path: 'models/ts', mode: 'directory', barrel: { type: 'named' } },
      }),
      pluginZod({ output: { path: 'zod', mode: 'directory' } }),
      // A registered contract client. pluginMcp detects it and its handlers import and call its
      // generated `<op>` functions, which return the shared `RequestResult` shape.
      pluginAxios({
        output: { path: './clients', mode: 'directory', barrel: { type: 'named' } },
        baseURL: 'https://petstore.swagger.io/v2',
      }),
      pluginMcp({ output: { path: 'mcp', mode: 'directory' } }),
    ],
  }
})
```

## Dependencies

```json
{
  "dependencies": {
    "@kubb/adapter-oas": "catalog:",
    "@kubb/parser-ts": "catalog:",
    "@kubb/plugin-axios": "workspace:*",
    "@kubb/plugin-mcp": "workspace:*",
    "@kubb/plugin-ts": "workspace:*",
    "@kubb/plugin-zod": "workspace:*",
    "@modelcontextprotocol/server": "^2.4.0",
    "axios": "^1.22.0",
    "kubb": "catalog:",
    "zod": "^4.6.7"
  },
  "devDependencies": {
    "typescript": "catalog:"
  }
}
```

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.7.11/examples/mcp — `examples/mcp` of kubb-labs/plugins at tag `@kubb/plugin-client@6.7.11` (commit 6ad1803add9795c840067e4d0d995c2eaf177295, fetched 2026-12-10) (`kubb.config.ts`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` 5.40.0, `@kubb/adapter-oas` 5.40.0, `@kubb/plugin-ts` 6.0.12, `@kubb/plugin-axios` 6.8.4, `@kubb/plugin-mcp` 5.9.11, `@kubb/plugin-zod` 5.13.12 (the version at that tag; npm latest is 5.14.0); `@kubb/parser-ts` (no pinned version recorded) and `typescript`: use your project's version
- The example passes `parsers: [parserTs(), parserTsx()]` explicitly (a custom `parsers` array replaces the default set) and registers `pluginAxios` instead of the v4 `pluginClient({ client: 'fetch' })`. `baseURL` is set on the client plugin, not on `pluginMcp`
- The package declares `node >=22.22`

## Related

- [../plugins/plugin-mcp.md](../plugins/plugin-mcp.md)
- [axios.md](./axios.md)
