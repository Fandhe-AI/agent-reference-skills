# @kubb/plugin-cypress

A plugin that generates a typed `cy.request()` helper per operation from an OpenAPI specification (based on the plugin-cypress 5.5.12 docs).

Each helper takes grouped `path` / `query` / `headers` / `body` with the spec's names and returns the response body as a `Cypress.Chainable<{Operation}Response>`.

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-cypress
```

`@kubb/plugin-ts` is required. Install `cypress` v15 or v16 in the project that runs the tests. The helpers use the global `Cypress` namespace, so add `"types": ["cypress"]` to the tsconfig that includes the generated files.

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginCypress } from '@kubb/plugin-cypress'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ contentType: 'application/json', integerType: 'number' }),
  plugins: [
    pluginTs(),
    pluginCypress({ output: { path: 'cypress', mode: 'directory' } }),
  ],
})
```

```typescript
import { getPetById } from '../../src/gen/cypress/getPetById'

getPetById({ path: { petId: 1 } }).then((pet) => {
  expect(pet.name).to.be.a('string')
})
```

## Options / Props

`paramsType` / `pathParamsType` / `paramsCasing` / `contentType` / `generators` were removed, and `transformers.name` was replaced by `resolver`.

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'cypress', barrel: { type: 'named' } }` | Output location (`path` / `mode` / `barrel` / `banner` / `footer`) |
| `group` | `Group` | None | Split into folders by tag / path (requires `output.mode: 'directory'`) |
| `baseURL` | `string` | None | Base URL added to each request. When omitted, no host is added and the spec's relative paths are used, resolved against Cypress's own `baseUrl`. The host is embedded in each helper's URL |
| `include` | `Array<Include>` | None | Narrow the targets |
| `exclude` | `Array<Exclude>` | `[]` | Exclude targets |
| `override` | `Array<Override>` | `[]` | Override options per pattern |
| `resolver` | `ResolverInput<ResolverCypress>` | `resolverCypress` | Customize generated names and file paths. It has no namespace of its own, only the common `name` / `file` / `imports` |
| `macros` | `Array<Macro>` | `[]` | Rewrite AST nodes before output |

## Notes

- The Petstore spec declares both JSON and XML for most responses, so keep JSON with `contentType`. Without it, the response body is typed `Pet \| string`. An `int64` such as `petId` is `bigint` (for example `1n`) with the default adapter, but `number` with `integerType: 'number'`
- `baseURL` is the value Kubb writes into each helper's request URL, so no runtime configuration is needed. The adapter's server URL is not used (5.5.12 docs)
- Migration (5.3.1 → 5.5.12): in the 5.4 series `resolver` accepts an array of patches, `cypressGenerator` was removed, and the `cypressOperation` template is registered with `addTemplate` (the output is the same). Strings from the OpenAPI document (backticks, backslashes and `$` in paths, etc.) stay as text in the generated code. Generated code for real specs that failed to compile was fixed. Kubb `^5.27.1` is required (`@kubb/plugin-cypress` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-cypress/overview and https://kubb.dev/extensions/kubb-labs/plugin-cypress/options (`@kubb/plugin-cypress@5.5.12`, `packages/plugin-cypress/docs/{overview,options}.md` and `.d.ts` at tag `@kubb/plugin-cypress@5.5.12` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)
- Migration (v4 → v5): a request helper takes the grouped `*Options` followed by an unchanged `Partial<Cypress.RequestOptions>`. `dataReturnType` was removed, and helpers return the body as a `Cypress.Chainable<T>`. HTTP methods are uppercase, and imports use the `*Options` / `*Response` names. The shapes of `baseURL` / `exclude` / `include` / `override` are unchanged. There is no validator option

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
