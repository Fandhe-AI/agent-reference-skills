# Introduction

## Signature / Usage

Kubb is an MIT-licensed generator that turns an API spec into types, clients, query hooks, validators, and mocks. Plugins in one `kubb.config.ts` pick the outputs, and rerunning Kubb keeps the code in step with the spec.

### What Kubb generates

- TypeScript types: [`plugin-ts`](../plugins/plugin-ts.md)
- HTTP clients: [`plugin-axios`](../plugins/plugin-axios.md), [`plugin-fetch`](../plugins/plugin-fetch.md)
- Query hooks: [`plugin-react-query`](../plugins/plugin-react-query.md), [`plugin-vue-query`](../plugins/plugin-vue-query.md), [`plugin-swr`](../plugins/plugin-swr.md)
- Validation schemas: [`plugin-zod`](../plugins/plugin-zod.md)
- Mocks, request handlers, and tests: [`plugin-faker`](../plugins/plugin-faker.md), [`plugin-msw`](../plugins/plugin-msw.md), [`plugin-cypress`](../plugins/plugin-cypress.md)
- An MCP server for your API: [`plugin-mcp`](../plugins/plugin-mcp.md)
- API documentation: [`plugin-redoc`](../plugins/plugin-redoc.md)

The default [OpenAPI adapter](../adapters/adapter-oas.md) reads OpenAPI 2.0, 3.0, 3.1, and 3.2.

### See it work

This config generates types and Zod schemas:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginZod()],
})
```

### Start here

- New to Kubb: [Generate your first client](./quick-start.md) or [Installation](./installation.md).
- Pick a stack: [Configure generation](../guides/recipes.md).
- Change names or generated code: [resolvers](../guides/resolver-customization.md), [macros](../guides/macros.md), and [printers](../guides/printers.md).
- Generate elsewhere: [build tools](../helpers/unplugin.md), [CI](https://kubb.studio/docs/builds/publish-from-ci), [Studio](https://kubb.studio/docs/runners/connect-a-project), and [AI assistants](../ai/overview.md).
- Build a plugin: [Create a plugin](../guides/creating-plugins.md).
- Reference: [Configuration](../reference/configuration.md), [commands](../helpers/cli.md), and [Kit API](../reference/kit-api.md).
- Understand or compare: [Architecture](../guides/architecture.md), [Comparison](https://kubb.dev/docs/5.x/introduction/comparison).
- Migrate from [orval](../guides/migrate-from-orval.md), [HeyAPI](../guides/migrate-from-hey-api.md), [openapi-typescript](../guides/migrate-from-openapi-typescript.md), or [v4](../guides/migration-guide.md).
- Get help: [Discord](https://discord.gg/shfBFeczrm), [GitHub issues](https://github.com/kubb-labs/kubb/issues), or the [FAQ](https://kubb.dev/docs/5.x/community/faq).

## Notes

- Migration (5.20 → 5.40): The 5.40.0 introduction lists plugins in a table with links to `/extensions/kubb-labs/<plugin>`, and has a "Start here" table (Installation / Configure generation / Build tools and CI / Studio and AI assistants / Create a plugin / Configuration, commands, Kit API / Architecture / Comparison / Migration from orval, HeyAPI, and openapi-typescript / Migration from v4). `@kubb/mcp` (`kubb mcp`) was removed in 5.32.0 (#4895).
- Migration (5.11 → 5.20): the OpenAPI adapter reads OpenAPI 3.2 in addition to 2.0 / 3.0 / 3.1 and does not validate a 3.2 document yet; the changelog records 3.2 `query` operations (#4285), 3.2 streamed-response fields (#4541) and 3.0 / 3.1 / 3.2 fields previously skipped (#4561). The Node.js requirement is 22.22+ (5.13.0, #4426).
- Source: https://kubb.dev/docs/5.x/introduction (`docs/5.x/introduction.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [installation.md](./installation.md)
- [quick-start.md](./quick-start.md)
