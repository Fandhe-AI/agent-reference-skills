# Deprecations

The v5 APIs that Kubb v6 removes. Most of them still work in v5 and warn only; the helpers that moved from `@kubb/core` to `kubb/kit` (resolver, generator and macro helpers such as `addGenerator`, `setResolver`, `setMacros`, `addMacro`, `createResolver`, `defineResolver`, `defineGenerator`, `toFilePath`, `Resolver`, `assertPluginOption`) already fail with `KUBB_MOVED_TO_KIT` when called from `@kubb/core`, so migrate those now. Migrate the rest to the replacements before upgrading to v6.

## Signature / Usage

```typescript
import { casing } from 'kubb/kit'

casing.camel('tag', { prefix: 'create' }) // 'createTag'
```

An example of `casing.camel` / `casing.pascal`, the replacements for `camelCase` / `pascalCase` (`kubb/kit`).

## Options / Props

The tables follow the official page (the Deprecated column is the deprecated API, the Use instead column is its replacement).

### @kubb/core

| Deprecated | Use instead |
|------------|-------------|
| `definePlugin` | `defineExtension` with `kind: 'plugin'` |
| `defineParser` | `defineExtension` with `kind: 'parser'` |
| `createAdapter` | `defineExtension` with `kind: 'adapter'` |
| `BuildOutput.driver` | `files`, `input` and `storage` on the same result, and `kubb.config` for the plugins |
| `ctx.driver` in plugin hooks | `schemas`, `getPlugin` and `memo` |
| `Parser.inline` as an `InlineLanguage` object | `Parser.inline` as a function, `(files) => InlineResult` |
| `driver.getResolver(pluginName)` | `ctx.getResolver(pluginName)` in a template, or `getResolver(pluginName)` from `kubb/kit` |
| `addGenerator`, `setResolver`, `setMacros`, `addMacro`, `createResolver`, `defineResolver`, `defineGenerator`, `toFilePath`, `Resolver` from `@kubb/core` | The same names from `kubb/kit` |
| `adapter.document` and `adapter.sources`, which follow the last `parse()` | `document` and `sources` on the result of `adapter.parse()`, which belong to that one call |
| `assertPluginOption` from `@kubb/core` | `assertPluginOption` from `kubb/kit` |
| `driver.inputNode` | `driver.input.node`, next to the `sources` that parse read |
| `KubbDriver` | `Driver` |
| `CreateKubbOptions` type, also re-exported from `kubb` | `KubbOptions` |
| `Exclude` and `Include` types | `Filter` |
| `runHook`, `HookResult`, `RunHookOptions` | `runCommand`, `CommandResult`, `RunCommandOptions` |
| `KubbHookStartContext`, `KubbHookLineContext`, `KubbHookEndContext` types | `KubbCommandStartContext`, `KubbCommandLineContext`, `KubbCommandEndContext` |

### @kubb/kit

| Deprecated | Use instead |
|------------|-------------|
| `definePlugin` | `defineExtension` with `kind: 'plugin'` |
| `defineGenerator` | `defineTemplate` |
| `addGenerator` | `defineTemplate` and `addTemplate` |
| `setMacros` | `addMacro(...macros)` |
| `Generator` type | `Template` with `defineTemplate` and `addTemplate` |
| `GeneratorContext` type | `TemplateContext` |
| `camelCase` | `casing.camel` |
| `pascalCase` | `casing.pascal` |
| `extractRefName` | `ast.ref.getName` |
| `syncSchemaRef` | `ast.ref.mergeSchema` |
| `isStringType` | `ast.schema.is(node, 'string')` |
| `macroSimplifyUnion` | `macroDedupeUnion` |

In Kubb v6, a template's `ctx.printer` is typed as possibly `undefined`, as it already is at runtime when the plugin registers no printer. Check it first, for example with `if (!ctx.printer) return null`.

### @kubb/ast

| Deprecated | Use instead |
|------------|-------------|
| `isBareRef` | `ast.ref.isAlias` |
| `mergeRefWithSchema` | `ast.ref.mergeSchema` |
| `refName`, `resolveRefName` | `ast.ref.getName` |
| `resolveRef` | `ast.ref.getSchema` |
| `collectImportedRefNames` | `ast.graph.getImportedNames` |
| `collectSchemaRefs` | `ast.graph.getRefNames` |
| `collectUsedSchemaNames` | `ast.graph.getUsedNames` |
| `findCircularSchemas` | `ast.graph.getCircularNames` |
| `getSchemaLiteralValues` | `ast.schema.getLiterals` |
| `inferDiscriminatorPropertyName` | `ast.schema.inferDiscriminator` |
| `resolveSchemaProperties` | `ast.schema.findProperties` |
| `isHttpOperationNode` | `ast.http.isOperation` |
| `collect`, `collectSync` | `ast.node.collect` |
| `optionality` | `ast.schema.applyOptionality` |
| `extractStringsFromNodes` | `ast.node.getText` |
| `compareEnforce` | `ast.macro.compareOrder` |
| `applyMacros` | `ast.macro.apply` |
| `createPrinter` | `createPrinter` from `@kubb/kit` |
| `defineMacro` | `defineMacro` from `@kubb/kit` |
| `nodeKinds` | `ast.node.kinds` |
| `schemaTypes` | `ast.schema.types` |
| `findSchema` | `ast.schema.find` |
| `narrowSchema` | `ast.schema.narrow` |
| `transform` | `ast.node.transform` |
| `inlineFiles` | `ast.file.inline` |
| `ast.file.inline`, `InlineLanguage` | The `Parser.inline(files)` hook, as in `parserTs` |
| `ast.schema.isString` | `ast.schema.is(node, 'string')` |
| `followRefs` option of `findSchema` | `follow: ['ref']` |
| `ImportNode` `name` | `names` |
| `ImportNode` and `ExportNode` `isTypeOnly` | `space: 'type'` on each name |
| `ImportNode` `isNameSpace`, `ExportNode` `asAlias` | `{ name: '*', alias }` in `names` |
| `ExportNode` `name` | `names` |
| `SourceNode` `isTypeOnly` | `space: 'type'` |
| `SourceNode` `isExportable`, `isIndexable` | `export` |
| `SourceNode` `inline` | `inline` on the file |
| `ObjectSchemaNode` `minProperties`, `maxProperties` | `min`, `max` |
| `NumberSchemaNode` `exclusiveMinimum`, `exclusiveMaximum` | `exclusive.min`, `exclusive.max` |

### @kubb/renderer-jsx

| Deprecated | Use instead |
|------------|-------------|
| `File.Source` | `Code` or `Raw`, or `Const`, `Type` or `Function` directly in `File` |
| `inline` prop on `Const`, `Type` and `Function` | `inline` on the `File` |

### @kubb/parser-ts

| Deprecated | Use instead |
|------------|-------------|
| `TsNode` (compiler nodes passed to `print`) | Printed strings |

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. The `kubb:hooks:*` / `kubb:hook:*` event row was removed from the table because 5.42.0 removed those events (#5041); use `kubb:commands:*` / `kubb:command:*`.
- Source: https://kubb.dev/docs/5.x/reference/deprecations (kubb@5.40.0, docs/5.x/reference/deprecations.md, retrieved 2026-12-10)
- Snippet taken from https://kubb.dev/docs/5.x/reference/kit (kubb@5.40.0, docs/5.x/reference/kit.md): the `casing.camel` example above
- Migration (5.20 → 5.40): this page is new; it is not in the 5.20.0 docs. The items were introduced roughly as follows: `defineTemplate` / `addTemplate` and the deprecation of `defineGenerator` / `addGenerator` (5.23.5, #4741), the move of resolver / generator / macro helpers from `@kubb/core` to `@kubb/kit` (5.23.2, #4698), the deprecation of `File.Source` and the addition of `Code` / `Raw` / `Origin` (5.23.3, #4725), the deprecation of `driver.inputNode` and `runHook` (5.29.0, #4833, #4837), and the addition of `ast.ref` / `ast.graph` / `ast.schema` and others (#4583). The other rows of the tables come from the docs diff 5.20 → 5.40
- Calling a helper that moved out of `@kubb/core` by its old name fails with `KUBB_MOVED_TO_KIT` ([diagnostics](./diagnostics.md)). `File.Source` in `@kubb/renderer-jsx` is confirmed in the 5.40.0 source as `@deprecated ... Removed in Kubb v6.` (`packages/renderer-jsx/src/components/File.tsx`)
- For the v5 usage of `kubb/kit`, see [kit-api](./kit-api.md); for the JSX replacements, see [jsx](./jsx.md)

## Related

- [kit-api](./kit-api.md)
- [jsx](./jsx.md)
- [diagnostics](./diagnostics.md)
