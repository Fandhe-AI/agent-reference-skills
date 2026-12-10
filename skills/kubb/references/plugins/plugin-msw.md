# @kubb/plugin-msw

A plugin that generates typed MSW (Mock Service Worker) request handlers per operation from an OpenAPI specification (based on the plugin-msw 6.4.4 docs).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-msw
npm install msw
```

`@kubb/plugin-ts` is required. When you use `parser: 'faker'`, `@kubb/plugin-faker` and `@faker-js/faker` v10 are also required (not needed for the default `data` parser). Install `msw` v3 in the consuming app (plugin-msw 6 requires `msw@^3.0.0`).

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginMsw } from '@kubb/plugin-msw'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginMsw({ output: { path: 'handlers', mode: 'directory' }, handlers: true }),
  ],
})
```

## Options / Props

`contentType` / `generators` were removed, and `transformers.name` was replaced by `resolver`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'handlers', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path (requires `output.mode: 'directory'`) |
| `baseURL` | `string` | None | Base URL added to each handler's request. When omitted, no host is added and the handler matches the spec's relative paths. Do not add a trailing slash (operation paths start with `/`). A template expression such as `'${process.env.API_URL}'` is evaluated when the handler is generated. To decide at runtime, pass `{ baseURL }` to the handler or to `createHandlers` |
| `handlers` | `boolean` | `false` | Generate `handlers.ts` containing all handlers in operation order. It exports `handlers` (a collection with the configured `baseURL`, to spread into `setupServer` / `setupWorker`) and `createHandlers(options?)` (builds the same collection with a runtime `baseURL`) |
| `parser` | `'data' \| 'faker'` | `'data'` | Where the response body comes from. `'data'` returns the data you pass (`new HttpResponse(JSON.stringify(data), ...)`; when `data` is omitted, it sends the `value` of the first example of the success response if the spec has one, otherwise its `serializedValue`. A JSON response is parsed, and a text response is sent as is. Passing `null` gives a `null` body). `'faker'` falls back to the `@kubb/plugin-faker` value when `data` is `undefined` / `null` (`0` / `false` / `''` are returned as is) |
| `include` | `Array<Include>` | None | Narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverMsw>` | `resolverMsw` | Customize generated names and file paths. One patch or an array of patches (merged into `resolverMsw` from left to right). `handler.name` (`'getPetHandler'`) / `handler.responseName(node, statusCode)` (`'getPetHandlerResponse200'`, added in 6.4.0) / `handler.listName()` (`'handlers'`) |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |

## Notes

- With `parser: 'faker'`, only operations that have a success response schema get mock data (the official docs describe using the spec's examples in [Examples from the spec](https://kubb.dev/extensions/kubb-labs/plugin-msw/guides/mock-api#examples-from-the-spec); this skill covers guides/mock-api as [msw-mock-api](../plugin-guides/msw-mock-api.md)). Register `pluginFaker()` as well
- A handler takes the operation's `{ baseURL }` as its second argument, which overrides the configured `baseURL` for that handler only (passing `undefined` as the first argument keeps the default response). Each handler file also exports a response helper per status code in the spec, such as `getPetHandlerResponse200(data)` / `getPetHandlerResponse404(data)`, which you can return from a callback to mock another status (`getPetHandler(() => getPetHandlerResponse404())`)
- An `int64` (`bigint`) field is sent as a JSON number. A value outside the safe integer range throws instead of losing precision
- Migration (5 → 6): `@kubb/plugin-msw@6.0.0` generates handlers for MSW 3 and needs `msw@^3.0.0`; it imports `http`, `HttpResponse`, and `HttpResponseResolver` from `msw/http` instead of `msw` (MSW 2 has no `msw/http` entry) and returns `HttpResponse` instead of the plain Fetch `Response`. To upgrade, install MSW 3 (`npm install msw@^3.0.0`) and regenerate the handlers. A project pinning an older Kubb keeps one `@kubb/core` with npm and Bun; with pnpm or Yarn, pin `@kubb/kit` and `@kubb/renderer-jsx` to the Kubb version in `overrides` / `resolutions`
- Migration (6.2.0): a status range such as `2XX` is a success response and is written in lower case (`ListPetsStatus2XX` becomes `ListPetsStatus2xx`, key `'2XX'` becomes `'2xx'`); rename imports of the `…Status2XX` names after regeneration (needs Kubb 5.18.4 or later). With `group: { type: 'tag' }`, a tag with an OpenAPI 3.2 `parent` is nested in the parent's folder (`payment` under `store` writes to `store/payment/`); pass `group.name` to keep one folder per tag
- Migration (6.2.1 → 6.4.4): in 6.3.0, `resolver` accepts an array of patches. In 6.3.3, write with a kit template instead of `mswGenerator` (the output is the same). In 6.4.0, `handler.responseName(node, statusCode)` was added to `resolverMsw`, so a patch can change the response helper name (the default is the same). The `MswBody` that handlers import is read from the shared `.kubb/mswBody.ts` (6.2.8). Generated handlers require MSW 3 (`msw/http` does not exist in MSW 2 and gives `TS2307`; stated in the README in 6.3.2). A helper is generated per documented status except `default` and `1xx` (`@kubb/plugin-msw` CHANGELOG.md, docs)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-msw/options and https://kubb.dev/extensions/kubb-labs/plugin-msw/overview (`@kubb/plugin-msw@6.4.4`, `packages/plugin-msw/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-msw@6.4.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10). The migration notes are based on the 6.0.0 / 6.2.0 / 6.2.1 and later entries of the same CHANGELOG.md
- Migration (v4 → v5): `parser` / `handlers` / `baseURL` behave as in v4. Generated handlers use an `HttpResponseResolver` typed for the request body and headers. Apply the migration of the common resolver, adapter `contentType` and generator options
- For details, see [msw-mock-api](../plugin-guides/msw-mock-api.md)

## Related

- [@kubb/plugin-faker](./plugin-faker.md)
- [@kubb/plugin-ts](./plugin-ts.md)
