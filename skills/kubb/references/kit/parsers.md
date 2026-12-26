# Kit: Parsers

## Signature / Usage

A parser turns a `FileNode` into the source text Kubb writes. Define one with [`defineExtension`](./extensions.md#defineextension) and `kind: 'parser'`.

> [!TIP]
> Without `parsers`, `defineConfig` adds `parserTs()`, `parserTsx()` from [`@kubb/parser-ts`](../parsers/parser-ts.md), and `parserMd()`. Write one only for another language, such as Python.

### Parser definition

`build` gets the user's options and returns the parser. [`meta`](./extensions.md#meta) and the [factory statics](./extensions.md#factory-statics) work as for every extension.

```typescript [parserText.ts]
import { defineExtension } from 'kubb/kit'

export const parserText = defineExtension({
  kind: 'parser',
  meta: { name: 'text', version: '1.0.0' },
  build: () => ({
    extNames: ['.txt'],
    parse: (file) =>
      file.sources
        .flatMap((source) => source.nodes ?? [])
        .map((node) => (node.kind === 'Text' ? node.value : ''))
        .join('\n'),
    print: (...nodes) => nodes.map(String).join('\n'),
  }),
})
```

> [!WARNING]
> A non-empty `parsers` array replaces the defaults. An empty one keeps them. To keep TypeScript and Markdown output, list them: `parsers: [parserTs(), parserTsx(), parserMd(), parserText()]`.

### Parser naming

| Surface     | Pattern                                          | Example                      |
| ----------- | ------------------------------------------------ | ---------------------------- |
| npm package | `@<scope>/parser-<name>` or `kubb-parser-<name>` | `@kubb/parser-ts`            |
| `meta.name` | Output language or format, lowercase             | `'typescript'`, `'markdown'` |
| Factory     | `parser<Name>`                                   | `parserTs`, `parserMd`       |

### Parser selection

When two parsers in [`parsers`](../reference/configuration.md#parsers) register one extension, the last wins. When none handles an extension, Kubb joins the file's sources as is.

## Options / Props

### Parser members

| Member     | Type                                                        | Required | Purpose                                                                                                                                                                                                   |
| ---------- | ----------------------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `extNames` | `Array<FileNode['extname']> \| undefined`                   | Yes      | Extensions this parser handles. With `undefined`, `parse` never runs.                                                                                                                                     |
| `parse`    | `(file: FileNode) => string`                                | Yes      | Prints a file's sources, once per file after every plugin. Must be synchronous.                                                                                                                           |
| `print`    | `(...nodes: TNode[]) => string`                             | Yes      | Prints compiler nodes for plugins, such as `ts.Node` for `parserTs`.                                                                                                                                      |
| `inline`   | `(files: ReadonlyArray<FileNode>) => InlineResult`          | No       | Once per run, before barrels, moves [inline sources](../reference/jsx.md#inline-sources) into their importers. Returns `{ files, virtualPaths, problems }`. An `InlineLanguage` object is deprecated. |
| `copy`     | `(file: FileNode, source: string) => UserFileNode`          | No       | Describes a `copy` template as nodes, such as `ImportNode`s, for `parse`. Without it, Kubb copies the file as is.                                                                                         |
| `find`     | `(text: string) => Array<{ name: string; offset: number }>` | No       | Each top-level declaration with its name's UTF-16 offset, so Kubb Studio links code to the spec.                                                                                                          |

`parserTs` has `inline` and `find`.

## Notes

- `defineParser` is deprecated and removed in Kubb v6 (see [deprecations](../reference/deprecations.md)). Use `defineExtension` with `kind: 'parser'`.
- Migration (5.20 → 5.40): `inline` is now a function `(files) => InlineResult`; the `InlineLanguage` object form is deprecated and removed in Kubb v6 (`reference/deprecations.md`). `find` is new on the 5.40 page and in the `@kubb/core` type definitions. `defineConfig` adds `parserTs()`, `parserTsx()`, and `parserMd()` when the config sets no `parsers`; a non-empty `parsers` array replaces them, an empty one keeps them. `defineParser` is removed in v6.
- Migration (5.11 → 5.20): `Parser` gains the optional `inline` member, added with inline sources in v5.14.0 (changelog: "Add inline sources ... The parser for the file's extension supplies the language rules through the new `inline` member"). A parser whose `extNames` is `undefined` no longer acts as a catch-all fallback: it is registered for no extension (docs diff 5.11 → 5.20).
- Source: https://kubb.dev/docs/5.x/reference/kit/parsers (`docs/5.x/reference/kit/parsers.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Extensions](./extensions.md)
- [AST](./ast.md)
- [@kubb/parser-ts](../parsers/parser-ts.md)
