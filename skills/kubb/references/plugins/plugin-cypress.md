# @kubb/plugin-cypress

## Signature / Usage

The Cypress plugin generates a typed `cy.request()` helper for each operation in your OpenAPI spec. A helper returns `Cypress.Chainable<{Operation}Response>` and takes grouped `path`, `query`, `headers`, `cookies`, and `body` parameters named after the spec.

### Setup

- Add `@kubb/plugin-ts` for the request and response types.
- Install `cypress` v15 or v16 in the project that runs the tests.
- Add `"types": ["cypress"]` to the tsconfig that covers the generated files. The helpers use the global `Cypress` namespace.

### Options worth knowing

| Option                                                                            | Default | What it does                                                                      |
| --------------------------------------------------------------------------------- | ------- | --------------------------------------------------------------------------------- |
| [`baseURL`](#baseurl) | None    | Prepends a host. Without it, Cypress resolves the path against its own `baseUrl`. |

The other options are the [shared plugin options](../reference/plugin-options.md).

### Example

This config writes the helpers to `src/gen/cypress`. `contentType` drops the XML responses the Petstore spec also declares, so bodies are not typed as `Pet | string`. `integerType: 'number'` types the `int64` `petId` as `number`.

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginCypress } from '@kubb/plugin-cypress'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ contentType: 'application/json', integerType: 'number' }),
  plugins: [
    pluginTs({ operations: 'export' }),
    pluginCypress({ output: { path: 'cypress', mode: 'directory' } }),
  ],
})
```

Adapted (not in the official docs): the config passes `operations: 'export'` to `pluginTs()` (the official config omits it); the generated helper imports its types from `../types/GetPetById`, which `@kubb/plugin-ts` does not write with the default `'inline'`.

```typescript [src/gen/cypress/getPetById.ts]
import type { GetPetByIdOptions, GetPetByIdResponse } from '../types/GetPetById'

export function getPetById({ path }: GetPetByIdOptions, options: Partial<Cypress.RequestOptions> = {}): Cypress.Chainable<GetPetByIdResponse> {
  return cy
    .request<GetPetByIdResponse>({
      method: 'GET',
      url: `/pet/${path.petId}`,
      ...options,
    })
    .then((res) => res.body) as Cypress.Chainable<GetPetByIdResponse>
}
```

```typescript [cypress/e2e/pet.cy.ts]
import { getPetById } from '../../src/gen/cypress/getPetById'

describe('Pet API', () => {
  it('returns the pet by id', () => {
    getPetById({ path: { petId: 1 } }).then((pet) => {
      expect(pet.name).to.be.a('string')
    })
  })
})
```

## Options / Props

Pass these options to `pluginCypress()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                    | Purpose                                                                                                                         | Default                                          |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| [`output`](../reference/plugin-options.md#output)     | Where files are written.                                                                                                        | `{ path: 'cypress', barrel: { type: 'named' } }` |
| [`baseURL`](#baseurl)                                                     | Base URL prepended to every request.                                                                                            | None                                             |
| [`resolver`](../reference/plugin-options.md#resolver) | Customize generated names and file paths. Takes one patch or an array of patches. `resolverCypress` adds no members of its own. | `resolverCypress`                                |

### Option details

#### baseURL

Base URL that Kubb writes into each helper's request URL, so it needs no runtime setup. The adapter's server URL is not used.

|          |          |
| -------- | -------- |
| Type     | `string` |
| Required | `false`  |

| Value                            | Helper URL                                              | Resolved by                        |
| -------------------------------- | ------------------------------------------------------- | ---------------------------------- |
| None (default)                   | `` `/pets/${path.petId}` ``                             | Cypress, against its own `baseUrl` |
| `'https://staging.petstore.dev'` | `` `https://staging.petstore.dev/pets/${path.petId}` `` | The helper                         |

## Notes

- Migration (5.3.1 → 5.5.12): in the 5.4 series `resolver` accepts an array of patches, `cypressGenerator` was removed, and the `cypressOperation` template is registered with `addTemplate` (the output is the same). Strings from the OpenAPI document (backticks, backslashes and `$` in paths, etc.) stay as text in the generated code. Generated code for real specs that failed to compile was fixed. Kubb `^5.27.1` is required (`@kubb/plugin-cypress` CHANGELOG.md)
- Migration (v4 → v5): a request helper takes the grouped `*Options` followed by an unchanged `Partial<Cypress.RequestOptions>`. `dataReturnType` was removed, and helpers return the body as a `Cypress.Chainable<T>`. HTTP methods are uppercase, and imports use the `*Options` / `*Response` names. The shapes of `baseURL` / `exclude` / `include` / `override` are unchanged. There is no validator option
- Migration (v4 → v5): `paramsType` / `pathParamsType` / `paramsCasing` / `contentType` / `generators` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (5.5.12 → 5.5.15): the CHANGELOG records no option change for this plugin (dependency and Kubb updates, docs).
- Carried over from the previous revision of this page (`@kubb/plugin-cypress@5.5.12`), not re-checked against the current docs: The Petstore spec declares both JSON and XML for most responses, so keep JSON with `contentType`. Without it, the response body is typed `Pet \| string`. An `int64` such as `petId` is `bigint` (for example `1n`) with the default adapter, but `number` with `integerType: 'number'`
- Carried over from the previous revision of this page (`@kubb/plugin-cypress@5.5.12`), not re-checked against the current docs: `baseURL` is the value Kubb writes into each helper's request URL, so no runtime configuration is needed. The adapter's server URL is not used (5.5.12 docs)
- Adapted (not in the official docs): the config passes `operations: 'export'` to `pluginTs()` (the official config omits it); the generated helper imports its types from `../types/GetPetById`, which `@kubb/plugin-ts` does not write with the default `'inline'`
- Source: https://kubb.dev/extensions/kubb-labs/plugin-cypress/overview (`packages/plugin-cypress/docs/overview.md` of `@kubb/plugin-cypress@5.5.15`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-cypress/options (`packages/plugin-cypress/docs/options.md` of `@kubb/plugin-cypress@5.5.15`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
