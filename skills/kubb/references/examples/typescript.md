# TypeScript Example

Example configuration that generates TypeScript types from an OpenAPI spec. An array config shows, one entry each, several enum styles, optional notations, and output layouts (single file / directory / tag group).

## kubb.config.ts

```typescript
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

const input = './petStore.yaml'

export default defineConfig([
  {
    root: '.',
    input,
    output: {
      path: './src/legacy',
      clean: true,
      format: false,
      lint: false,
    },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'models.ts',
          mode: 'file',
          barrel: false,
        },
        enum: { type: 'enum' },
        syntaxType: 'interface',
      }),
    ],
  },
  {
    root: '.',
    input,
    output: {
      path: './src/gen',
      clean: true,
      format: false,
      lint: false,
    },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'models.ts',
          mode: 'file',
          barrel: false,
        },
        enum: { type: 'asConst', keyCasing: 'screamingSnakeCase' },
        arrayType: 'generic',
        syntaxType: 'interface',
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen2', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'modelsConst.ts',
          mode: 'file',
          barrel: false,
        },
        enum: { type: 'asConst', typeSuffix: 'enumType' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen3', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'modelsPascalConst.ts',
          mode: 'file',
          barrel: false,
        },
        enum: { type: 'asConst', constCasing: 'pascalCase' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen4', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'modelsConstEnum.ts',
          mode: 'file',
          barrel: false,
        },
        enum: { type: 'constEnum' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen5', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'modelsLiteral.ts',
          mode: 'file',
          barrel: false,
        },
        enum: { type: 'literal' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen6', clean: true, format: false, lint: false, postGenerate: ['npm run typecheck'] },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: {
          path: 'ts/models',
          mode: 'directory',
        },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen7', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: { path: 'modelsInlineLiteral.ts', mode: 'file', barrel: false },
        enum: { type: 'inlineLiteral' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen8', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: { path: 'modelsOptionalUndefined.ts', mode: 'file', barrel: false },
        enum: { type: 'inlineLiteral' },
        optionalType: 'undefined',
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen9', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: { path: 'modelsOptionalBoth.ts', mode: 'file', barrel: false },
        enum: { type: 'inlineLiteral' },
        optionalType: 'questionTokenAndUndefined',
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen10', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: { path: 'models', mode: 'directory' },
        enum: { type: 'inlineLiteral' },
        group: { type: 'tag' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen11', clean: true, format: false, lint: false },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: { path: 'modelsPascalCaseKeys.ts', mode: 'file', barrel: false },
        enum: { type: 'asConst', keyCasing: 'pascalCase' },
      }),
    ],
  },
  {
    root: '.',
    input,
    output: { path: './src/gen12', clean: true, format: false, lint: false, postGenerate: ['npm run typecheck'] },
    adapter: adapterOas({ unknownType: 'unknown', validate: false, enums: 'root' }),
    plugins: [
      pluginTs({
        output: { path: 'modelsCamelCaseKeys.ts', mode: 'file', barrel: false },
        enum: { type: 'asConst', keyCasing: 'camelCase' },
      }),
    ],
  },
])
```

## Dependencies

```json
{
  "dependencies": {
    "@kubb/adapter-oas": "catalog:",
    "@kubb/plugin-ts": "workspace:*",
    "axios": "^1.22.0",
    "kubb": "catalog:"
  },
  "devDependencies": {
    "typescript": "catalog:"
  }
}
```

## Comparison of enum.type

| Setting | Output |
|------|------|
| `{ type: 'enum' }` | TypeScript `enum` (emits runtime code) |
| `{ type: 'asConst' }` (default) | `as const` object plus a union of its values (`*Key`) |
| `{ type: 'asConst', constCasing: 'pascalCase' }` | const name in PascalCase |
| `{ type: 'constEnum' }` | `const enum` (incompatible with `--isolatedModules`) |
| `{ type: 'literal' }` | named union type (no runtime value) |
| `{ type: 'inlineLiteral' }` | the same union as `literal`, inlined at each use site |

## Notes

- Source: https://github.com/kubb-labs/plugins/tree/@kubb/plugin-client@6.9.2/examples/typescript — `examples/typescript` of kubb-labs/plugins at tag `@kubb/plugin-client@6.9.2` (commit a20bfa6e7ab9381c104b94b9e57b500662dcd8a8, fetched 2026-12-26) (`kubb.config.ts`, `package.json`). `catalog:` / `workspace:*` are monorepo specifiers; replace with real versions outside the repo
- Versions outside the monorepo (the releases published with the pinned tags): `kubb` `^5.42.0` (catalog range at the tag), `@kubb/adapter-oas` `^5.42.0` (catalog range at the tag), `@kubb/plugin-ts` 6.0.15; `typescript`: use your project's version
- Replaces the v3/v4 shape (`enumType: 'asPascalConst'` etc., `barrelType`, `pluginOas`). `'asPascalConst'` is now `{ type: 'asConst', constCasing: 'pascalCase' }` (see [../plugins/plugin-ts.md](../plugins/plugin-ts.md))
- The package declares `node >=22.22`; its scripts also include `studio` (`KUBB_DISABLE_TELEMETRY=1 kubb studio`)

## Related

- [../plugins/plugin-ts.md](../plugins/plugin-ts.md)
- [../adapters/adapter-oas.md](../adapters/adapter-oas.md)
