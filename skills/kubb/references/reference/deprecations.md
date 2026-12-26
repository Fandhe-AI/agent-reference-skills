# Deprecations

## Signature / Usage

Kubb v6 removes these APIs, which still work in v5.

Snippet taken from https://kubb.dev/docs/5.x/reference/kit/plugins#plugin-definition:

```typescript [plugin-example.ts]
import { addTemplate, createResolver, defineExtension, defineTemplate, type PluginType, setResolver } from 'kubb/kit'

type PluginExample = PluginType<'plugin-example', { prefix?: string }, { prefix: string }>
const resolver = createResolver({ pluginName: 'plugin-example' })
const template = defineTemplate({ kind: 'Operation', render: () => [] })

export const pluginExample = defineExtension<PluginExample>({
  kind: 'plugin',
  meta: { name: 'plugin-example', version: '1.0.0' },
  setup(options) {
    setResolver(resolver)
    addTemplate(template)
    return { prefix: options.prefix ?? '' }
  },
})
```

## Options / Props

### @kubb/core

| Deprecated                                                                                                                                                    | Use instead                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `definePlugin`, `defineParser`, `createAdapter`                                                                                                               | `defineExtension` with `kind` `'plugin'`, `'parser'`, or `'adapter'`         |
| `addGenerator`, `setResolver`, `setMacros`, `addMacro`, `createResolver`, `defineResolver`, `defineGenerator`, `toFilePath`, `Resolver`, `assertPluginOption` | The `kubb/kit` exports                                                       |
| `BuildOutput.driver`                                                                                                                                          | `files`, `input`, `storage`, `kubb.config`                                   |
| `ctx.driver`                                                                                                                                                  | `schemas`, `getPlugin`, `memo`                                               |
| `driver.getResolver(name)`                                                                                                                                    | `ctx.getResolver(name)`, or `getResolver` from `kubb/kit`                    |
| `driver.inputNode`                                                                                                                                            | `driver.input.node`                                                          |
| `adapter.document`, `adapter.sources` (last `parse()`)                                                                                                        | `document`, `sources` on each `adapter.parse()` result                       |
| `Parser.inline` as an `InlineLanguage` object                                                                                                                 | `Parser.inline` as `(files) => InlineResult`                                 |
| `KubbDriver`                                                                                                                                                  | `Driver`                                                                     |
| `CreateKubbOptions`, also from `kubb`                                                                                                                         | `KubbOptions`                                                                |
| `Exclude`, `Include`                                                                                                                                          | `Filter`                                                                     |
| `runHook`, `HookResult`, `RunHookOptions`                                                                                                                     | `runCommand`, `CommandResult`, `RunCommandOptions`                           |
| `KubbHookStartContext`, `KubbHookLineContext`, `KubbHookEndContext`                                                                                           | `KubbCommandStartContext`, `KubbCommandLineContext`, `KubbCommandEndContext` |

The deprecated `kubb:hooks:start`, `kubb:hook:start`, `kubb:hook:line`, `kubb:hook:end`, and `kubb:hooks:end` events are removed. Listen to `kubb:commands:start`, `kubb:command:start`, `kubb:command:line`, `kubb:command:end`, and `kubb:commands:end`, which carry the same payloads.

### @kubb/kit

| Deprecated                     | Use instead                             |
| ------------------------------ | --------------------------------------- |
| `definePlugin`                 | `defineExtension` with `kind: 'plugin'` |
| `defineGenerator`, `Generator` | `defineTemplate`, `Template`            |
| `addGenerator`                 | `defineTemplate` and `addTemplate`      |
| `GeneratorContext`             | `TemplateContext`                       |
| `setMacros`                    | `addMacro(...macros)`                   |
| `macroSimplifyUnion`           | `macroDedupeUnion`                      |
| `camelCase`, `pascalCase`      | `casing.camel`, `casing.pascal`         |
| `extractRefName`               | `ast.ref.getName`                       |
| `syncSchemaRef`                | `ast.ref.mergeSchema`                   |
| `isStringType`                 | `ast.schema.is(node, 'string')`         |

v6 types a template's `ctx.printer` as possibly `undefined`, as at runtime without a printer, so check it first.

### @kubb/ast

| Deprecated                                                       | Use instead                                       |
| ---------------------------------------------------------------- | ------------------------------------------------- |
| `isBareRef`                                                      | `ast.ref.isAlias`                                 |
| `mergeRefWithSchema`                                             | `ast.ref.mergeSchema`                             |
| `refName`, `resolveRefName`                                      | `ast.ref.getName`                                 |
| `resolveRef`                                                     | `ast.ref.getSchema`                               |
| `collectImportedRefNames`                                        | `ast.graph.getImportedNames`                      |
| `collectSchemaRefs`                                              | `ast.graph.getRefNames`                           |
| `collectUsedSchemaNames`                                         | `ast.graph.getUsedNames`                          |
| `findCircularSchemas`                                            | `ast.graph.getCircularNames`                      |
| `getSchemaLiteralValues`                                         | `ast.schema.getLiterals`                          |
| `inferDiscriminatorPropertyName`                                 | `ast.schema.inferDiscriminator`                   |
| `resolveSchemaProperties`                                        | `ast.schema.findProperties`                       |
| `optionality`                                                    | `ast.schema.applyOptionality`                     |
| `schemaTypes`                                                    | `ast.schema.types`                                |
| `findSchema`                                                     | `ast.schema.find`                                 |
| `narrowSchema`                                                   | `ast.schema.narrow`                               |
| `ast.schema.isString`                                            | `ast.schema.is(node, 'string')`                   |
| `findSchema` `followRefs`                                        | `follow: ['ref']`                                 |
| `collect`, `collectSync`                                         | `ast.node.collect`                                |
| `extractStringsFromNodes`                                        | `ast.node.getText`                                |
| `nodeKinds`                                                      | `ast.node.kinds`                                  |
| `transform`                                                      | `ast.node.transform`                              |
| `isHttpOperationNode`                                            | `ast.http.isOperation`                            |
| `compareEnforce`                                                 | `ast.macro.compareOrder`                          |
| `applyMacros`                                                    | `ast.macro.apply`                                 |
| `createPrinter`, `defineMacro`                                   | The `@kubb/kit` exports                           |
| `inlineFiles`, `ast.file.inline`, `InlineLanguage`               | The `Parser.inline(files)` hook, as in `parserTs` |
| `ImportNode`, `ExportNode` `name`                                | `names`                                           |
| `ImportNode`, `ExportNode` (per name), `SourceNode` `isTypeOnly` | `space: 'type'`                                   |
| `ImportNode` `isNameSpace`, `ExportNode` `asAlias`               | `{ name: '*', alias }` in `names`                 |
| `SourceNode` `isExportable`, `isIndexable`                       | `export`                                          |
| `SourceNode` `inline`                                            | `inline` on the file                              |
| `ObjectSchemaNode` `minProperties`, `maxProperties`              | `min`, `max`                                      |
| `NumberSchemaNode` `exclusiveMinimum`, `exclusiveMaximum`        | `exclusive.min`, `exclusive.max`                  |

### Other packages

| Package              | Deprecated                                                | Use instead                              |
| -------------------- | --------------------------------------------------------- | ---------------------------------------- |
| `@kubb/renderer-jsx` | `File.Source`                                             | `Code`, `Raw`, or a JavaScript component |
| `@kubb/renderer-jsx` | `inline` on `Const`, `Type`, `Function`, `Function.Arrow` | `inline` on the `File`                   |
| `@kubb/renderer-jsx` | `JSDoc` type                                              | `JSDocNode` from `@kubb/ast`             |
| `@kubb/parser-ts`    | `TsNode` passed to `print` (warns `KUBB_PRINT_TS_NODE`)   | Printed strings                          |
| `unplugin-kubb`      | `Options` type                                            | `UnpluginKubbOptions`                    |

## Notes

- Exception to "still work in v5": calling a helper that moved from `@kubb/core` to the kit (such as `defineResolver` or `addGenerator`) by its old `@kubb/core` import fails with `KUBB_MOVED_TO_KIT` (see [diagnostics](./diagnostics.md)). Import it from `kubb/kit`.
- Migration (5.20 → 5.40): this page is new; it is not in the 5.20.0 docs. The items were introduced roughly as follows: `defineTemplate` / `addTemplate` and the deprecation of `defineGenerator` / `addGenerator` (5.23.5, #4741), the move of resolver / generator / macro helpers from `@kubb/core` to `@kubb/kit` (5.23.2, #4698), the deprecation of `File.Source` and the addition of `Code` / `Raw` / `Origin` (5.23.3, #4725), the deprecation of `driver.inputNode` and `runHook` (5.29.0, #4833, #4837), and the addition of `ast.ref` / `ast.graph` / `ast.schema` and others (#4583). The other rows of the tables come from the docs diff 5.20 → 5.40
- Source: https://kubb.dev/docs/5.x/reference/deprecations (`docs/5.x/reference/deprecations.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [kit-api](./kit-api.md)
- [jsx](./jsx.md)
- [diagnostics](./diagnostics.md)
