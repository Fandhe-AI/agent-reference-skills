# Basic tutorial

## Signature / Usage

You need npm and the Node.js version in [Prerequisites](../getting-started/installation.md#prerequisites).

### Create a project

```shell [Terminal]
mkdir kubb-first-client
cd kubb-first-client
npm init -y
npm pkg set type=module
npm install -D kubb typescript @kubb/plugin-ts @kubb/plugin-axios
npm install axios
```

### Add the spec

Create `petStore.yaml`:

```yaml [petStore.yaml]
openapi: 3.0.3
info:
  title: Petstore
  version: 1.0.0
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

### Configure generation

Create `kubb.config.ts`:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: true },
  plugins: [pluginTs({ output: { path: 'models' } }), pluginAxios({ output: { path: 'clients' } })],
})
```

> [!WARNING]
> `clean: true` empties `src/gen` before each run.

### Generate the client

```shell [Terminal]
npx kubb generate
```

Kubb writes this tree:

```tree
src/
└── gen/
    ├── .kubb/
    ├── clients/
    │   └── getPetById.ts
    └── models/
        └── Pet.ts
```

### Change the spec

Add a `tag` property to `Pet`, next to `id` and `name`:

```yaml [petStore.yaml]
tag:
  type: string
```

Run `npx kubb generate` again. `Pet` now has an optional `tag`.

### Continue

- [Call generated operations](../plugin-guides/axios-calling-operations.md): [Set the base URL](../plugin-guides/axios-base-url.md) of your API.

## Notes

- Migration (5.20 → 5.40): the steps and code are unchanged. The Node.js requirement is no longer written in the tutorial; it links to `introduction/installation#prerequisites`, which still says 22.22 or later. The "Continue" links now go to `plugin-axios` "Call generated operations" and "Set the base URL", [recipes.md](./recipes.md) (`how-to/recipes`), and the configuration reference.
- Migration (5.11 → 5.20): the Node.js requirement is 22.22+ (was 22.12+; 5.13.0 changelog, #4426)
- Source: https://kubb.dev/docs/5.x/tutorials/quickstart (`docs/5.x/tutorials/quickstart.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [quick-start](../getting-started/quick-start.md)
- [recipes](./recipes.md)
- [migration-guide](./migration-guide.md)
