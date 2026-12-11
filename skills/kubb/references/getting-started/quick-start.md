# Quick Start

Generate TypeScript types and an Axios client from an OpenAPI specification (Kubb 5.20.0 / docs 5.x tutorials/quickstart).

## Prerequisites

- Node.js 22.22 or higher
- npm (or another package manager)
- A valid OpenAPI 2.0, 3.0, or 3.1 file (YAML or JSON)

## Steps

### 1. Create a project

```bash
mkdir kubb-first-client
cd kubb-first-client
npm init -y
npm pkg set type=module
npm install -D kubb typescript @kubb/plugin-ts @kubb/plugin-axios
npm install axios
```

The generated client calls `axios` at run time, so `axios` is a regular dependency.

### 2. Add the specification

Create `petStore.yaml` in the project root:

```yaml
openapi: 3.0.3
info:
  title: Petstore
  version: 1.0.0
servers:
  - url: https://petstore.swagger.io/v2
paths:
  /pet/{petId}:
    get:
      operationId: getPetById
      parameters:
        - name: petId
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: A pet
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Pet'
components:
  schemas:
    Pet:
      type: object
      required: [id, name]
      properties:
        id:
          type: integer
        name:
          type: string
```

### 3. Configure generation

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: true },
  plugins: [
    pluginTs({ output: { path: 'models' } }),
    pluginAxios({ output: { path: 'clients' } }),
  ],
})
```

Types are written to `src/gen/models` and the client to `src/gen/clients`. Keep `src/gen` dedicated to generated files because `clean: true` removes its contents before each run.

### 4. Generate

```bash
npx kubb generate
```

The tree contains `src/gen/clients/getPetById.ts`, `src/gen/models/GetPetById.ts`, `src/gen/models/Pet.ts`, and a `.kubb` directory that holds shared client and serialization helpers.

### 5. Regenerate after a change

Add a `tag` property to `Pet` in `petStore.yaml`, next to `id` and `name`:

```yaml
tag:
  type: string
```

Run `npx kubb generate` again. `Pet` in `src/gen/models/Pet.ts` now has an optional `tag` field, since `required` does not list it.

## Config variations

### Several specifications

Pass an array to `defineConfig` to generate from several specifications in one run, each with its own plugins and output directory. Set a `name` per entry so the CLI output tells them apart (docs: how-to/recipes).

```typescript
export default defineConfig([
  {
    name: 'petStore',
    input: './petStore.yaml',
    output: { path: './src/gen/petStore' },
    plugins: [pluginTs()],
  },
  {
    name: 'userApi',
    input: './userApi.yaml',
    output: { path: './src/gen/userApi' },
    plugins: [pluginTs()],
  },
])
```

### Programmatic usage

`createKubb` from `kubb` runs a build from your own code (docs: reference/kit/engine). It applies the same defaults as `defineConfig`.

```typescript
import { createKubb } from 'kubb'
import { pluginTs } from '@kubb/plugin-ts'

const kubb = createKubb({
  input: './petStore.yaml',
  output: { path: './gen' },
  plugins: [pluginTs()],
})

const { files, diagnostics } = await kubb.safeBuild()
```

## Notes

- Source: https://kubb.dev/docs/5.x/tutorials/quickstart (docs/5.x/tutorials/quickstart.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.11 → 5.20): the Node.js requirement is 22.22+ (was 22.12+; 5.13.0 changelog, #4426). The tutorial title is now "Your first TypeScript client from an API spec".
- Migration (5.20 → 5.40): the 5.40.0 tutorial spells out the full `petStore.yaml` and the `tag` change, and links its Node.js version to the installation page's Prerequisites. The changelog (5.21.0 to 5.34.0) records no behavior change in this tutorial's steps.
- `input` takes the path, URL, spec string, or parsed object directly. The v4 wrapper `input: { path }` fails with `KUBB_LEGACY_INPUT`
- `defineConfig` is imported from `kubb/config` (not `@kubb/core`)
- `pluginOas()` is no longer needed. `defineConfig` supplies `adapterOas()`, the parsers, and a barrel plugin
- Stable 5.x packages need no `@beta` tag
- `kubb generate --watch` regenerates on spec changes. Run `kubb validate` before generation in CI to fail on an invalid specification
- Import `createKubb` from `@kubb/core` for a bare engine without package defaults
- After `safeBuild()`, check `Diagnostics.hasError(diagnostics)` (from `kubb/kit`) before processing files; plugins can fail without `safeBuild()` throwing

## Related

- [installation.md](./installation.md)
- [troubleshooting.md](./troubleshooting.md)
