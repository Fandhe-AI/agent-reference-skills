# Plugins

| Name | Description | Path |
|------|-------------|------|
| @kubb/core | Kubb's core engine (plugin driver, file manager and build control layer), based on Kubb 5.40.0 | [core.md](./core.md) |
| Plugin overview | Kubb's extension model (adapter / plugin / macro / resolver / printer / parser / storage) and the plugin list | [overview.md](./overview.md) |
| @kubb/plugin-axios | Plugin that generates a type-safe Axios client from an OpenAPI specification, one async function per operation | [plugin-axios.md](./plugin-axios.md) |
| @kubb/plugin-barrel | Plugin that writes `index.ts` barrel files for generated code, bundled with Kubb (the `kubb` package) | [plugin-barrel.md](./plugin-barrel.md) |
| @kubb/plugin-client | Plugin that turns each operation into a typed function calling a client module you write, independent of Fetch / axios | [plugin-client.md](./plugin-client.md) |
| @kubb/plugin-cypress | Plugin that generates a typed `cy.request()` helper per operation (plugin-cypress 5.5.12) | [plugin-cypress.md](./plugin-cypress.md) |
| @kubb/plugin-faker | Plugin that generates Faker.js mock data factory functions per schema, with partial overrides | [plugin-faker.md](./plugin-faker.md) |
| @kubb/plugin-fetch | Plugin that generates a type-safe Fetch API client from an OpenAPI specification, one async function per operation | [plugin-fetch.md](./plugin-fetch.md) |
| @kubb/plugin-mcp | Plugin that generates an MCP (Model Context Protocol) server where each operation becomes a tool for AI assistants | [plugin-mcp.md](./plugin-mcp.md) |
| @kubb/plugin-msw | Plugin that generates typed MSW (Mock Service Worker) request handlers per operation (plugin-msw 6.4.4) | [plugin-msw.md](./plugin-msw.md) |
| @kubb/plugin-react-query | Plugin that generates React Query (TanStack Query) helpers: `queryOptions` / `mutationOptions` by default, hooks with `hooks: true` | [plugin-react-query.md](./plugin-react-query.md) |
| @kubb/plugin-redoc | Plugin that generates a single Redoc HTML page documenting an OpenAPI specification (plugin-redoc 5.2.19) | [plugin-redoc.md](./plugin-redoc.md) |
| @kubb/plugin-swr | Plugin that generates SWR hooks (`useSWR` per query, `useSWRMutation` per mutation) | [plugin-swr.md](./plugin-swr.md) |
| @kubb/plugin-ts | Plugin that generates TypeScript types and interfaces from OpenAPI schemas | [plugin-ts.md](./plugin-ts.md) |
| @kubb/plugin-vue-query | Plugin that generates Vue Query (TanStack Query) helpers: `queryOptions` by default, composables with `hooks: true` | [plugin-vue-query.md](./plugin-vue-query.md) |
| @kubb/plugin-zod | Plugin that generates Zod validation schemas from OpenAPI schemas, `zod@^4` only since v5 | [plugin-zod.md](./plugin-zod.md) |
