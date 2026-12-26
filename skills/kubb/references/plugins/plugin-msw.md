# @kubb/plugin-msw

## Signature / Usage

The MSW plugin generates a typed MSW request handler for each operation in your OpenAPI spec. Each handler returns the data you pass, the spec's response example, or Faker mock data.

### Setup

- Add `@kubb/plugin-ts` for the request and response types.
- Add `@kubb/plugin-faker` and install `@faker-js/faker` v10 when you set `parser: 'faker'`.
- Install `msw` v3 in the app that uses the generated code.

### Options worth knowing

| Option                                                                          | Default  | What it does                                                                            |
| ------------------------------------------------------------------------------- | -------- | --------------------------------------------------------------------------------------- |
| [`parser`](#parser)     | `'data'` | Returns the data you pass, or Faker data for operations with a success response schema. |
| [`handlers`](#handlers) | `false`  | Writes a `handlers.ts` that exports every handler and `createHandlers({ baseURL })`.    |
| [`baseURL`](#baseurl)   | None     | Prepends a host to the path each handler matches.                                       |

### Example

For `GET /pets/{petId}`, this config writes `src/gen/handlers/showPetByIdHandler.ts`, plus a `handlers.ts` that exports every handler:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginMsw } from '@kubb/plugin-msw'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginMsw({ output: { path: 'handlers', mode: 'directory' }, handlers: true })],
})
```

```typescript [src/gen/handlers/showPetByIdHandler.ts]
export function showPetByIdHandlerResponse200(data?: ShowPetByIdResponse) {
  return new HttpResponse<string>(JSON.stringify(data), { status: 200, headers: { 'Content-Type': 'application/json' } })
}

export function showPetByIdHandler(
  data?: ShowPetByIdResponse | ((info: Parameters<Parameters<typeof http.get>[1]>[0]) => Response | Promise<Response>),
  options?: { baseURL?: string },
) {
  return http.get(`${options?.baseURL ?? ''}/pets/:petId`, function handler(info) {
    if (typeof data === 'function') return data(info)

    return showPetByIdHandlerResponse200(data)
  })
}
```

Next, [register the handlers](../plugin-guides/msw-mock-api.md) in tests or the browser.

## Options / Props

Pass these options to `pluginMsw()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                    | Purpose                                                                              | Default                                           |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------- |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                                                             | `{ path: 'handlers', barrel: { type: 'named' } }` |
| [`baseURL`](#baseurl)                                                     | Base URL prepended to every handler's path.                                          | None                                              |
| [`handlers`](#handlers)                                                   | Write a `handlers.ts` that exports every handler.                                    | `false`                                           |
| [`parser`](#parser)                                                       | Source of the response body each handler returns.                                    | `'data'`                                          |
| [`resolver`](../reference/plugin-options.md#resolver) | Customize generated names and file paths. See [resolver members](#resolver-members). | `resolverMsw`                                     |

### Option details

#### baseURL

Base URL prepended to the path each handler matches. Leave off the trailing slash, because operation paths start with `/`.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |

| Value                      | Handler matches                                    |
| -------------------------- | -------------------------------------------------- |
| None (default)             | `/pets/:petId`                                     |
| `'https://petstore.dev'`   | `https://petstore.dev/pets/:petId`                 |
| `'${process.env.API_URL}'` | The value of `API_URL` when the handler is created |

To set it at runtime, pass `{ baseURL }` as a handler's second argument or to [`createHandlers`](#handlers).

#### handlers

Writes a `handlers.ts` with every handler in operation order. It exports `handlers`, every handler with the configured `baseURL`, for `setupServer(...handlers)` or `setupWorker(...handlers)`. It also exports `createHandlers(options?)`, which builds the same list with a runtime `baseURL`, such as `createHandlers({ baseURL })`.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `false`   |

#### parser

Source of the response body each handler returns.

|          |                     |
| -------- | ------------------- |
| Type     | `'data' \| 'faker'` |
| Required | `false`             |
| Default  | `'data'`            |

Value `'data'`:

Returns the data you pass, typed with the `@kubb/plugin-ts` types. Without `data`, the handler sends the success response's first [example](../plugin-guides/msw-mock-api.md#examples-from-the-spec), if the spec has one. Pass `null` to send a `null` body.

Value `'faker'`:

Falls back to a `@kubb/plugin-faker` value when `data` is `undefined` or `null` and the success response has a schema. Other falsy values, such as `0`, are sent as the body. Register `pluginFaker()` next to this plugin.

Each handler file also exports a response helper per documented status code except `default` and `1xx`. Return one to mock that status: `getPetHandler(() => getPetHandlerResponse404())`.

### Resolver members

`resolver` takes one patch or an array of patches, merged over `resolverMsw` from left to right. Next to the shared `name`, `file`, and `imports` [members](../reference/plugin-options.md#resolver), `resolverMsw` has these:

```typescript [Partial override]
type ResolverMswPatch = {
  handler?: {
    name?(node: OperationNode): string                                // → 'getPetHandler'
    responseName?(node: OperationNode, statusCode: StatusCode): string // → 'getPetHandlerResponse200'
    listName?(): string                                               // → 'handlers'
  }
}
```

## Notes

- Migration (5 → 6): `@kubb/plugin-msw@6.0.0` generates handlers for MSW 3 and needs `msw@^3.0.0`; it imports `http`, `HttpResponse`, and `HttpResponseResolver` from `msw/http` instead of `msw` (MSW 2 has no `msw/http` entry) and returns `HttpResponse` instead of the plain Fetch `Response`. To upgrade, install MSW 3 (`npm install msw@^3.0.0`) and regenerate the handlers. A project pinning an older Kubb keeps one `@kubb/core` with npm and Bun; with pnpm or Yarn, pin `@kubb/kit` and `@kubb/renderer-jsx` to the Kubb version in `overrides` / `resolutions`
- Migration (6.2.0): a status range such as `2XX` is a success response and is written in lower case (`ListPetsStatus2XX` becomes `ListPetsStatus2xx`, key `'2XX'` becomes `'2xx'`); rename imports of the `…Status2XX` names after regeneration (needs Kubb 5.18.4 or later). With `group: { type: 'tag' }`, a tag with an OpenAPI 3.2 `parent` is nested in the parent's folder (`payment` under `store` writes to `store/payment/`); pass `group.name` to keep one folder per tag
- Migration (6.2.1 → 6.4.4): in 6.3.0, `resolver` accepts an array of patches. In 6.3.3, write with a kit template instead of `mswGenerator` (the output is the same). In 6.4.0, `handler.responseName(node, statusCode)` was added to `resolverMsw`, so a patch can change the response helper name (the default is the same). The `MswBody` that handlers import is read from the shared `.kubb/mswBody.ts` (6.2.8). Generated handlers require MSW 3 (`msw/http` does not exist in MSW 2 and gives `TS2307`; stated in the README in 6.3.2). A helper is generated per documented status except `default` and `1xx` (`@kubb/plugin-msw` CHANGELOG.md, docs)
- Migration (v4 → v5): `parser` / `handlers` / `baseURL` behave as in v4. Generated handlers use an `HttpResponseResolver` typed for the request body and headers. Apply the migration of the common resolver, adapter `contentType` and generator options
- Migration (v4 → v5): `contentType` / `generators` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (6.4.4 → 6.4.7): the CHANGELOG records no option change for this plugin (dependency and Kubb updates, docs).
- Carried over from the previous revision of this page (`@kubb/plugin-msw@6.4.4`), not re-checked against the current docs: With `parser: 'faker'`, only operations that have a success response schema get mock data (the official docs describe using the spec's examples in [Examples from the spec](https://kubb.dev/extensions/kubb-labs/plugin-msw/guides/mock-api#examples-from-the-spec); this skill covers guides/mock-api as [msw-mock-api](../plugin-guides/msw-mock-api.md)). Register `pluginFaker()` as well
- Carried over from the previous revision of this page (`@kubb/plugin-msw@6.4.4`), not re-checked against the current docs: A handler takes the operation's `{ baseURL }` as its second argument, which overrides the configured `baseURL` for that handler only (passing `undefined` as the first argument keeps the default response). Each handler file also exports a response helper per status code in the spec, such as `getPetHandlerResponse200(data)` / `getPetHandlerResponse404(data)`, which you can return from a callback to mock another status (`getPetHandler(() => getPetHandlerResponse404())`)
- Carried over from the previous revision of this page (`@kubb/plugin-msw@6.4.4`), not re-checked against the current docs: An `int64` (`bigint`) field is sent as a JSON number. A value outside the safe integer range throws instead of losing precision
- Carried over from the previous revision of this page (`@kubb/plugin-msw@6.4.4`), not re-checked against the current docs: For details, see [msw-mock-api](../plugin-guides/msw-mock-api.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-msw/overview (`packages/plugin-msw/docs/overview.md` of `@kubb/plugin-msw@6.4.7`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-msw/options (`packages/plugin-msw/docs/options.md` of `@kubb/plugin-msw@6.4.7`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-faker](./plugin-faker.md)
- [@kubb/plugin-ts](./plugin-ts.md)
