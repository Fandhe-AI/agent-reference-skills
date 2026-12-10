# Deprecations

Kubb v6 で削除される v5 の API 一覧。いずれも v5 では動作する。v6 へ上げる前に置き換え先へ移行する。

## Signature / Usage

```typescript
import { casing } from 'kubb/kit'

casing.camel('tag', { prefix: 'create' }) // 'createTag'
```

`camelCase` / `pascalCase`（`kubb/kit`）の移行先 `casing.camel` / `casing.pascal` の例。

## Options / Props

表は公式ページのとおり（Deprecated 列 = 非推奨の API、Use instead 列 = 置き換え先）。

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
| `kubb:hooks:start`, `kubb:hook:start`, `kubb:hook:line`, `kubb:hook:end`, `kubb:hooks:end` events, which still fire | `kubb:commands:start`, `kubb:command:start`, `kubb:command:line`, `kubb:command:end`, `kubb:commands:end` |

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

- Source: https://kubb.dev/docs/5.x/reference/deprecations （kubb@5.40.0 の docs/5.x/reference/deprecations.md、取得日 2026-12-10）
- Snippet taken from https://kubb.dev/docs/5.x/reference/kit (kubb@5.40.0, docs/5.x/reference/kit.md): the `casing.camel` example above
- Migration (5.20 → 5.40): このページは 5.20.0 の docs には無く新設。項目の導入はおおむね次のとおり。`defineTemplate` / `addTemplate` と `defineGenerator` / `addGenerator` の非推奨（5.23.5, #4741）、resolver / generator / macro の `@kubb/core` → `@kubb/kit` 移動（5.23.2, #4698）、`File.Source` の非推奨と `Code` / `Raw` / `Origin` の追加（5.23.3, #4725）、`driver.inputNode` と `runHook` の非推奨（5.29.0, #4833, #4837）、`ast.ref` / `ast.graph` / `ast.schema` 等の追加（#4583）。表の他の行は docs diff 5.20 → 5.40 による
- `@kubb/core` から移した helper を旧名で呼ぶと `KUBB_MOVED_TO_KIT` で失敗する（[diagnostics](./diagnostics.md)）。`@kubb/renderer-jsx` の `File.Source` は 5.40.0 のソースで `@deprecated ... Removed in Kubb v6.` と確認済み（`packages/renderer-jsx/src/components/File.tsx`）
- `kubb/kit` 側の v5 の使い方は [kit-api](./kit-api.md)、JSX の置き換え先は [jsx](./jsx.md)

## Related

- [kit-api](./kit-api.md)
- [jsx](./jsx.md)
- [diagnostics](./diagnostics.md)
