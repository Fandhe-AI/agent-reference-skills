# Creating a plugin

## Signature / Usage

The plugin writes each operation's method and path to a file. You need npm, a Node.js version from [Prerequisites](../getting-started/installation.md#prerequisites), and some TypeScript.

### Create a project

```shell [Terminal]
mkdir kubb-first-plugin && cd kubb-first-plugin
npm init -y
npm pkg set type=module
npm install -D kubb typescript @types/node vitest
mkdir src
```

### Add the spec

Create `petStore.yaml`:

```yaml [petStore.yaml]
openapi: 3.0.3
info:
  title: Pets
  version: 1.0.0
paths:
  /pets:
    get:
      operationId: listPets
      responses:
        '200':
          description: OK
```

### Create the plugin

In `setup`, register a resolver and a template with the [composables](../kit/plugins.md#setup-context) `setResolver` and `addTemplate`, then return the options:

```typescript [src/plugin.ts]
import { addTemplate, ast, createResolver, defineExtension, defineTemplate, setResolver } from 'kubb/kit'

const resolver = createResolver({ pluginName: 'plugin-example' })

const operationComment = defineTemplate({
  kind: 'Operation',
  render(node, ctx) {
    const name = ctx.resolver.name(node.operationId)
    return [
      ast.factory.createFile({
        baseName: `${name}.ts`,
        path: `${ctx.root}/${name}.ts`,
        sources: [
          ast.factory.createSource({
            nodes: [ast.factory.createText(`// ${node.method} ${node.path}\n`)],
          }),
        ],
      }),
    ]
  },
})

export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: 'plugin-example', version: '1.0.0' },
  setup(options) {
    setResolver(resolver)
    addTemplate(operationComment)
    return options
  },
})
```

Kubb calls `render` once per operation. The resolver turns the `operationId` into the file name.

### Generate

Register the plugin:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginExample } from './src/plugin'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginExample()],
})
```

```shell [Terminal]
npx kubb generate
```

`src/gen/listPets.ts` now holds `// GET /pets`.

### Test the output

`createKubb` runs the build in memory with the defaults of `defineConfig`:

```typescript [src/plugin.test.ts]
import { expect, it } from 'vitest'
import { createKubb } from 'kubb'
import { memoryStorage } from 'kubb/kit'
import { pluginExample } from './plugin'

it('emits an operation comment', async () => {
  const { files, storage } = await createKubb({
    input: './petStore.yaml',
    output: { path: './gen' },
    storage: memoryStorage(),
    plugins: [pluginExample()],
  }).build()

  const file = files.find((file) => file.baseName === 'listPets.ts')
  expect(await storage.readItem(file!.path)).toContain('/pets')
})
```

```shell [Terminal]
npx vitest run src/plugin.test.ts
```

Vitest reports one passing test, and no file touches the disk.

### Continue

- [Template reference](../kit/templates.md)
- [Publish a plugin](./publish-a-plugin.md)

## Notes

- Migration (5.20 → 5.40): the tutorial now registers a template with `defineTemplate({ kind: 'Operation', render })` and `addTemplate` instead of `defineGenerator({ name, operation })` and `addGenerator` (v5.23.5, #4741; `defineGenerator` / `addGenerator` are deprecated and removed in Kubb v6, `reference/deprecations.md`). The Node.js requirement now links to the installation prerequisites instead of naming a version; the 5.20 text "22.22 or higher" is not repeated in the 5.40 tutorial (check `introduction/installation`). The page's "Continue" links go to How plugins work (`introduction/architecture#plugins`), the Template reference, and Publish a plugin.
- Migration (5.11 → 5.20): the tutorial requires Node.js 22.22 or higher (was 22.12) and no longer adds a configurable prefix; it ends with testing the output in memory with `createKubb` and Vitest (docs diff 5.11 → 5.20)
- Source: https://kubb.dev/docs/5.x/tutorials/creating-plugins (`docs/5.x/tutorials/creating-plugins.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [concepts-plugins](./concepts-plugins.md)
- [kit/templates](../kit/templates.md)
- [generators](./generators.md)
- [resolvers](./resolvers.md)
- [resolver-customization](./resolver-customization.md)
- [publish-a-plugin](./publish-a-plugin.md)
- [submit-to-the-registry](./submit-to-the-registry.md)
