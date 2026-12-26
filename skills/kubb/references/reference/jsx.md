# JSX renderer

## Signature / Usage

`kubb/jsx` describes a template's files in JSX instead of [`ast.factory`](../kit/ast.md#astfactory) node builders.

### Renderers

A renderer turns template output into `FileNode`s. Kit uses `jsxRenderer` by default, so `addTemplate(template)` covers JSX templates and ones that return `FileNode`s from `ast.factory`. Pass `addTemplate(template, { renderer })` for another renderer, or `renderer: null` to skip rendering.

> [!WARNING]
> `jsxRenderer` does not use React. Components run once as plain functions, so hooks, suspense, and class components do not work. An `async` component or an element from another JSX runtime, such as React, fails the render with [`KUBB_RENDER_FAILED`](./diagnostics.md#kubb_render_failed).

For another template format, pass `createRenderer` from `kubb/kit` a factory that returns `{ render, files, [Symbol.dispose] }`.

### Setup

Point `tsconfig.json` at the `kubb/jsx` runtime instead of React.

```json [tsconfig.json]
{
  "compilerOptions": {
    "jsx": "react-jsx",
    "jsxImportSource": "kubb/jsx"
  }
}
```

### `jsxRenderer()`

`jsxRenderer()` returns a renderer. Call `render` with a JSX element, then read `files`:

```tsx [render.tsx]
import { File, Type, jsxRenderer } from 'kubb/jsx'

const renderer = jsxRenderer()

await renderer.render(
  <File baseName="petStore.ts" path="src/gen/petStore.ts">
    <Type export name="Pet">
      {'{ id: number }'}
    </Type>
  </File>,
)

const files = renderer.files
```

### Built-in components

| Group                     | Components                                                                                                                                              |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Core](#core)             | [`File`](#file), [`Code`](#code), [`Raw`](#raw), [`Origin`](#origin), [`File.Import`](#fileimport), [`File.Export`](#fileexport), [`Schema`](#schema) |
| [JavaScript](#javascript) | [`Const`](#const), [`Function`](#function), [`Function.Arrow`](#functionarrow), [`Type`](#type)                                                        |
| [Markdown](#markdown)     | [`Callout`](#callout), [`Frontmatter`, `Heading`, `List`, `Paragraph`](#other-markdown-components)                                                                 |
| [JSX](#jsx)               | [`Jsx`](#jsx)                                                                                                                                 |

Inside `Code`, `Raw`, or a [JavaScript component](#javascript), `<br />` adds a line break.

#### Choose a component

Everything in a `File` is an import, an export, or a source block:

| The content is                                          | Use                                                                         | Barrels list it    |
| ------------------------------------------------------- | --------------------------------------------------------------------------- | ------------------ |
| A declaration written in JSX                            | [`Const`](#const), [`Type`](#type) or [`Function`](#function) with `export` | Yes, when exported |
| A declaration a printer or a template already printed   | [`Code`](#code) with `export`                                               | Yes, when exported |
| Text that declares nothing, such as a statement or JSON | [`Raw`](#raw)                                                               | No                 |
| Markdown                                                | A [Markdown component](#markdown)                                           | No                 |

#### JSX

##### `Jsx`

Embeds one plain JSX string as is, fragments included, such as a component body in a `Function`.

```tsx
<Jsx>{'return <div>Hello</div>'}</Jsx>
```

### Less common cases

#### Inline sources

A `File` with `copy` or `inline` is not printed:

- `copy` is an absolute path to copy into the output, through the parser's `copy` hook if it has one. Its sources count for barrels but are not printed.
- `inline` means Kubb never writes the file. A file that imports from it gets the `Const` or `Type` and the imports its body needs. A type used once, or a bare name, goes in place of the name. Anything else becomes one local declaration, numbered on a clash, such as `Response2`. Importing a `Function` or printed `Code` reports [`KUBB_INLINE_FAILED`](./diagnostics.md#kubb_inline_failed), because neither has a body.

The parser's `inline(files)` hook runs before barrels, and only its files absorb inline sources. `parserTs` and `parserTsx` have it. An `InlineLanguage` object as `inline` still works for older parsers but is deprecated.

## Options / Props

### Core

#### `File`

With `baseName` and `path`, `File` declares a generated file. Without them, it renders its children inline. Text directly in a `File`, outside `Code` or `Raw`, throws.

| Prop       | Type                        | Description                                                                                                   |
| ---------- | --------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `baseName` | `` `${string}.${string}` `` | The file name, such as `petStore.ts`                                                                          |
| `path`     | `string`                    | The full output path                                                                                          |
| `meta?`    | `object \| null`            | Metadata for plugins to read                                                                                  |
| `banner?`  | `string \| null`            | Text before the source blocks                                                                                 |
| `footer?`  | `string \| null`            | Text after the source blocks                                                                                  |
| `copy?`    | `string \| null`            | An absolute path of a file to copy into the output                                                            |
| `inline?`  | `boolean \| null`           | Never writes the file. Files that import from it get its declarations. See [Inline sources](#inline-sources). |

#### `Code`

A declaration already printed as text, in any language, such as a schema from a printer.

| Prop       | Type                | Description                                                                                                          |
| ---------- | ------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `name`     | `string`            | The declared name, for barrels and deduplication                                                                     |
| `export?`  | `boolean`           | Lists the declaration in barrels. The text still needs its own `export`.                                             |
| `default?` | `boolean`           | Marks the declaration as the default export, which barrels skip                                                      |
| `space?`   | `'type' \| 'value'` | Whether the declaration is a type or a value. Defaults to `'value'`. Imports and barrels of a `'type'` print `type`. |

```tsx
<Code name="petSchema" export>
  {printer.print(node)}
</Code>
```

#### `Raw`

Text in the enclosing `File` that declares nothing, such as `faker.seed(1)`, JSON, or markdown, written as is. Barrels leave it out.

| Prop    | Type     | Description                                                                      |
| ------- | -------- | -------------------------------------------------------------------------------- |
| `name?` | `string` | Keys deduplication, so a block several templates add to one file is written once |

#### `Origin`

Records the input location of its sources for go to definition, such as in openapi-import. Use it when one template covers several input parts. Otherwise a source gets the generated node's location. An inner `Origin` wins.

| Prop       | Type     | Description                                                                                   |
| ---------- | -------- | --------------------------------------------------------------------------------------------- |
| `pointer?` | `string` | The input location, in the form the adapter reads, such as `#/paths/~1pets/get/responses/200` |

```tsx
<Origin pointer={response.pointer}>
  <Type export name="GetPetsStatus200">
    {printer.print(response.schema)}
  </Type>
</Origin>
```

#### `File.Import`

An import at the top of the enclosing `File`.

| Prop    | Type                                                                 | Description                                                                                                                                   |
| ------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `names` | `Array<{ name: string; alias?: string; space?: 'type' \| 'value' }>` | `name` in the module, `'default'` for its default export, or `'*'` for the whole module. `alias` is the local name. Without `space`, a value. |
| `path`  | `string`                                                             | The module to import from                                                                                                                     |
| `root?` | `string \| null`                                                     | The file path the import is relative to                                                                                                       |

```tsx
<File.Import names={[{ name: '*', alias: 'z', space: 'value' }]} path="zod" />
// import * as z from 'zod'

<File.Import names={[{ name: 'Pet', space: 'type' }]} root={target.path} path={types.path} />
// import type { Pet } from './models/Pet'
```

#### `File.Export`

An export at the top of the enclosing `File`. It takes `names` and `path` as `File.Import` does, and `{ name: '*' }` exports everything, under one `alias` when set.

```tsx
<File.Export names={[{ name: '*', alias: 'models', space: 'value' }]} path="./models" />
// export * as models from './models'
```

#### `Schema`

Prints `node`, adds the printer's imports, and calls `children` with the code. It renders nothing when the printer returns nothing.

| Prop       | Type                               | Description                                                 |
| ---------- | ---------------------------------- | ----------------------------------------------------------- |
| `node`     | `SchemaNode`                       | The schema to print                                         |
| `printer`  | `Printer`                          | The printer, such as one built with `createPrinter`         |
| `children` | `(code: TOutput) => KubbReactNode` | Renders declarations for the printed code, usually a string |

```tsx
<Schema node={node} printer={printer}>
  {(code) => (
    <Const export name="petSchema">
      {code}
    </Const>
  )}
</Schema>
```

### JavaScript

These emit TypeScript. Each takes `name: string`, `export?: boolean | null`, and `JSDoc?: { comments?: Array<string | undefined> } | null` for a JSDoc block.

Directly in a `File`, each is a source block named after `name`, and `export` adds it to barrels unless `default`. In an [`inline` file](#inline-sources), importing files use its body in place of its name.

#### `Const`

A `const` declaration, with the children as the initializer.

| Prop       | Type              | Description                           |
| ---------- | ----------------- | ------------------------------------- |
| `type?`    | `string \| null`  | The annotation after `const name:`    |
| `asConst?` | `boolean \| null` | Adds `as const` after the initializer |

```tsx
<Const export name="petSchema" type="z.ZodType<Pet>">{`z.object({ id: z.number() })`}</Const>
// export const petSchema: z.ZodType<Pet> = z.object({ id: z.number() })
```

#### `Function`

A function declaration, with the children as the body.

| Prop          | Type                              | Description                                         |
| ------------- | --------------------------------- | --------------------------------------------------- |
| `default?`    | `boolean \| null`                 | Adds `default` after `export`                       |
| `async?`      | `boolean \| null`                 | Adds `async` and wraps `returnType` in `Promise<…>` |
| `params?`     | `string \| null`                  | The parameter list                                  |
| `generics?`   | `string \| Array<string> \| null` | The type parameters. An array joins with commas.    |
| `returnType?` | `string \| null`                  | The return type after `:`                           |

```tsx
<Function export async name="getPet" generics={['TData = Pet']} params="petId: string" returnType="TData">
  {body}
</Function>
// export async function getPet<TData = Pet>(petId: string): Promise<TData> { … }
```

#### `Function.Arrow`

An arrow function in a `const`. It takes every `Function` prop, plus `singleLine?: boolean | null` for an expression body without braces.

```tsx
<Function.Arrow export name="double" params="n: number" returnType="number" singleLine>{`n * 2`}</Function.Arrow>
// export const double = (n: number): number => n * 2
```

#### `Type`

A type alias or an interface, with the children as the type. Barrels re-export it with `export type`.

| Prop      | Type                    | Description                                                     |
| --------- | ----------------------- | --------------------------------------------------------------- |
| `name`    | `string`                | The alias name                                                  |
| `syntax?` | `'type' \| 'interface'` | `'interface'` needs object-type children. Defaults to `'type'`. |

```tsx
<Type export name="Pet" syntax="interface">{`{ id: number }`}</Type>
// export interface Pet { id: number }
```

### Markdown

Put these directly in a `.md` `File`, not in `Code` or `Raw`, so `parserMd` prints them.

#### `Callout`

A GitHub alert in `> [!TYPE]` syntax.

| Prop       | Type                                                       | Description                             |
| ---------- | ---------------------------------------------------------- | --------------------------------------- |
| `type`     | `'tip' \| 'note' \| 'important' \| 'warning' \| 'caution'` | The alert kind, printed in uppercase    |
| `title?`   | `string \| null`                                           | Text on the marker line                 |
| `children` | `string`                                                   | The body. Each line gets a `> ` prefix. |

```tsx
<Callout type="warning" title="Heads up">
  Breaking change in v6.
</Callout>
// > [!WARNING] Heads up
// > Breaking change in v6.
```

#### Other Markdown components

| Component     | Props                                                       | Prints                                                                                    |
| ------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `Frontmatter` | `data: Record<string, unknown>`                             | YAML between `---` fences, as the first child of the `File`. Empty `data` prints nothing. |
| `Heading`     | `level: 1 \| 2 \| 3 \| 4 \| 5 \| 6`, `children: string`     | An ATX heading, such as `## Installation` for `level={2}`                                 |
| `List`        | `items: ReadonlyArray<string>`, `ordered?: boolean \| null` | One item per line, as a `-` list, or numbered `1.`, `2.` with `ordered`                   |
| `Paragraph`   | `children: string`                                          | A paragraph. Inline Markdown passes through as written.                                   |

## Notes

- Migration (5.20 → 5.40): Added `Code` / `Raw` / `Origin`, and `File.Source` is deprecated (5.23.3, #4725). `Type` / `TypeNode` accept `syntax: 'interface'` (5.23.3, #4725). Write `File.Import` / `File.Export` with a `names` array (`{ name, alias?, space? }`). `jsxRenderer` renders JSX when the generator has no `renderer` (5.23.5, #4736). Components that return a Promise, a React element, or a plain object fail with `KUBB_RENDER_FAILED` (5.29.0, #4834). The `inline` prop of `File`, the `Schema` component, and the `Choose a component` table come from the docs diff 5.20 → 5.40 (not recorded individually in the changelog). For the list of deprecated APIs, see [deprecations](./deprecations.md)
- Source: https://kubb.dev/docs/5.x/reference/jsx (`docs/5.x/reference/jsx.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [kit-api](./kit-api.md)
- [deprecations](./deprecations.md)
- [diagnostics](./diagnostics.md)
