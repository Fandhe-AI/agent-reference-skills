# Kit API (`kubb/kit`)

## Signature / Usage

`kubb/kit` ships with `kubb` and holds the APIs for writing extensions and storage backends. Import `createKubb` from `kubb`, `jsxRenderer` from `kubb/jsx`, and everything else from `kubb/kit`.

### Parts of the kit

An adapter reads the spec into the AST, templates turn it into files, a resolver names them, parsers print them, and storage writes them.

| Part                                                     | Entry points                                                        |
| -------------------------------------------------------- | ------------------------------------------------------------------- |
| [Plugins](../kit/plugins.md)               | `defineExtension({ kind: 'plugin' })`, `addTemplate`, `setResolver` |
| [Adapters](../kit/adapters.md)             | `defineExtension({ kind: 'adapter' })`                              |
| [Parsers](../kit/parsers.md)               | `defineExtension({ kind: 'parser' })`                               |
| [Templates](../kit/templates.md)           | `defineTemplate`                                                    |
| [Resolvers](../kit/resolvers.md)           | `createResolver`, `Resolver`                                        |
| [AST](../kit/ast.md)                       | `ast`, `createPrinter`, `defineMacro`                               |
| [JSX renderer](./jsx.md)                  | `jsxRenderer`, `createRenderer`                                     |
| [Storage](../kit/storage.md)               | `createStorage`, `fsStorage`, `memoryStorage`                       |
| [Engine](../kit/engine.md)                 | `createKubb`, `Diagnostics`                                         |
| [Lifecycle hooks](../kit/hooks.md)         | `KubbHooks`, `Hookable`                                             |
| [Context](../kit/context.md)               | `withContext`, `useKubb`, composables                               |
| [Extension manifest](../kit/manifest.md)   | `kubb-extension.json`, `isExtensionManifest`                        |
| [Extension docs](../kit/extension-docs.md) | `docs/` folder                                                      |

### Casing

`casing` turns spec names into identifiers and file names. Every helper but `capitalize` takes `{ prefix, suffix }`, added before casing: `casing.camel('tag', { prefix: 'create' })` is `'createTag'`.

| Helper                  | Input             | Output          |
| ----------------------- | ----------------- | --------------- |
| `casing.camel`          | `'get pet-by id'` | `'getPetById'`  |
| `casing.pascal`         | `'get pet-by id'` | `'GetPetById'`  |
| `casing.snake`          | `'helloWorld'`    | `'hello_world'` |
| `casing.screamingSnake` | `'helloWorld'`    | `'HELLO_WORLD'` |
| `casing.capitalize`     | `'getPetById'`    | `'GetPetById'`  |

### Text

`text` escapes and formats strings, so a quote or line break in a spec name cannot break the output.

| Helper                        | Returns                                                               |
| ----------------------------- | --------------------------------------------------------------------- |
| `text.quote(value)`           | A single-quoted, escaped literal, or `''` for `null` and `undefined`. |
| `text.indent({ text, unit })` | Each non-empty line indented by `unit`, two spaces by default.        |
| `text.dedent(text)`           | `text` without common leading whitespace and surrounding blank lines. |
| `text.unquote(text)`          | `text` without one matching pair of `"`, `'`, or `` ` `` around it.   |

### Unique names

`createRenamer()` hands out names that do not clash in one scope, adding 2, 3, and so on to a taken name.

| Method                             | What it does                                                            |
| ---------------------------------- | ----------------------------------------------------------------------- |
| `reserve({ name })`                | Keeps `name` from being assigned, such as a global.                     |
| `bind({ name, owner })`            | Gives `name` to `owner` as it is, such as an import.                    |
| `assign({ name, owner?, emits? })` | The first free name from `name`. An `owner` may retake a name it holds. |

`emits` returns every name one candidate claims, such as an enum value and its type. All must be free.

```typescript [renamer.ts]
import { createRenamer } from 'kubb/kit'

const renamer = createRenamer()
renamer.reserve({ name: 'Response' })
renamer.assign({ name: 'Response' }) // 'Response2'
renamer.assign({ name: 'Status', emits: (name) => [name, `${name}Key`] })
```

## Notes

- Migration (5.20 → 5.40): `defineTemplate` / `addTemplate` replace `defineGenerator` / `addGenerator` and the `Generator` type (5.23.5, #4741). JSX is rendered with `jsxRenderer` when no `renderer` is set (5.23.5, #4736). Resolvers, generators and macros moved from `@kubb/core` to `@kubb/kit`; the old `@kubb/core` exports throw `KUBB_MOVED_TO_KIT` (5.23.2, #4698). `driver.inputNode` is deprecated in favor of `driver.input` and `runHook` in favor of `runCommand` (5.29.0, #4833, #4837). The kit page now also lists `createRenamer` (unique names), the Context page (`withContext`, `useKubb`) and `Hookable`; these entries come from the docs diff 5.20 → 5.40 and `createRenamer` is exported in `@kubb/kit` 5.40.0 (`dist/index.d.ts`). All deprecated v5 APIs: [deprecations](./deprecations.md)
- Migration (5.11 → 5.20): `casing` and `text` were added to `kubb/kit` in v5.18.6 (#4583), and `camelCase` / `pascalCase` from `kubb/kit` are deprecated in favor of `casing.camel` / `casing.pascal`. `kubb/kit/testing` was removed in v5.15.2 (#4510): copy the helpers you use from kubb-labs/plugins `configs/mocks.ts`. `macroRenameSchema` was removed from `kubb/kit` and `macroSimplifyUnion` was renamed `macroDedupeUnion` (v5.15.2, v5.16.0). `extractRefName`, `syncSchemaRef`, `isStringType` and `containsCircularRef` from `kubb/kit` are deprecated (v5.18.6).
- Source: https://kubb.dev/docs/5.x/reference/kit (`docs/5.x/reference/kit.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [diagnostics](./diagnostics.md)
- [deprecations](./deprecations.md)
- [jsx](./jsx.md)
- [@kubb/core](../plugins/core.md)
