# JSX renderer

`kubb/jsx` is a JSX-based renderer backed by `@kubb/renderer-jsx`. Instead of the `ast.factory` node builders from `kubb/kit`, you write the template's files in JSX.

## Signature / Usage

Set the `kubb/jsx` runtime in tsconfig (not React):

```json
{
  "compilerOptions": {
    "jsx": "react-jsx",
    "jsxImportSource": "kubb/jsx"
  }
}
```

```tsx
import { File, Function, Type, jsxRenderer } from 'kubb/jsx'

const renderer = jsxRenderer()

await renderer.render(
  <File baseName="petStore.ts" path="src/gen/petStore.ts">
    <Type export name="Pet">
      {'{ id: number; name: string }'}
    </Type>
    <Function export name="getPet" async>
      {"return fetch('/pets')"}
    </Function>
  </File>,
)

const files = renderer.files
```

## Renderers

- The renderer converts what a template returns into a `FileNode`. The kit renders JSX with `jsxRenderer` by default, so `addTemplate(template)` is enough for JSX templates and for templates that return a `FileNode` built with `ast.factory`. Use `addTemplate(template, { renderer })` for a different renderer, or `renderer: null` to skip rendering
- `jsxRenderer()` returns a renderer with `render` (takes a JSX element) and `files` (reads the generated files back)
- `createRenderer` (from `kubb/kit`) takes a factory that returns `{ render, files, [Symbol.dispose] }` and creates a renderer for another template format
- `jsxRenderer` does not use React. Components run once as plain functions, so hooks, suspense, and class components do not work. `async` components and elements from another JSX runtime (such as React) fail to render with `KUBB_RENDER_FAILED`

## Built-in components

| Group | Components |
|-------|------------|
| Core | `File`, `Code`, `Raw`, `Origin`, `File.Import`, `File.Export`, `Schema` |
| JavaScript | `Const`, `Function`, `Function.Arrow`, `Type` |
| Markdown | `Callout`, `Frontmatter`, `Heading`, `List`, `Paragraph` |
| JSX | `Jsx` |

Inside `Code` / `Raw`, `<br />` becomes a line break.

### Choose a component

The contents of a `File` are import, export, or source blocks. Choose the source block by content:

| The content is | Use | Barrels list it |
|----------------|-----|-----------------|
| Declaration written in JSX | `Const` / `Type` / `Function` (with `export`) | Yes, when exported |
| Declaration already emitted by a printer or template | `Code` (with `export`) | Yes, when exported |
| Text without a declaration (statements, JSON, etc.) | `Raw` | No |
| Markdown | Markdown components | No |

### File

Passing `baseName` and `path` declares a generated file. Omitting both renders the children inline. Text directly under `File` outside `Code` / `Raw` throws.

| Prop | Type | Description |
|------|------|-------------|
| `baseName` | `` `${string}.${string}` `` | 拡張子付きファイル名（例 `petStore.ts`） |
| `path` | `string` | Full output path |
| `meta?` | `object \| null` | plugin が読むメタデータ |
| `banner?` | `string \| null` | Text placed before the source blocks |
| `footer?` | `string \| null` | Text placed after the source blocks |
| `copy?` | `string \| null` | Absolute path of a file to copy to the output |
| `inline?` | `boolean \| null` | Do not write the file; the files that import it pull in its declarations (see Inline sources below) |
| `children?` | `KubbReactNode` | The file's sources, imports, and exports |

```tsx
<File baseName="petStore.ts" path="src/models/petStore.ts">
  <Type export name="Pet">
    {`{ id: number; name: string }`}
  </Type>
</File>
```

### Code

An already-emitted declaration in any language inside a `File` (a schema emitted by a printer, a class built as text, etc.). For declarations written in JSX or TypeScript types, place a JavaScript component directly under `File`.

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | Declaration name (for the barrel and deduplication) |
| `export?` | `boolean` | Include in the barrel. The text itself needs its own `export` |
| `default?` | `boolean` | Make it a default export (excluded from the barrel) |
| `space?` | `'type' \| 'value'` | Type or value. Defaults to `'value'`. A `'type'` import and barrel entry are emitted with `type` |
| `children?` | `KubbReactNode` | The emitted declaration |

```tsx
<File baseName="pet.ts" path="src/gen/pet.ts">
  <Code name="petSchema" export>
    {printer.print(node)}
  </Code>
</File>
```

### Raw

Text inside a `File` that carries no declaration (a statement such as `faker.seed(1)`, JSON, markdown). Excluded from the barrel.

| Prop | Type | Description |
|------|------|-------------|
| `name?` | `string` | Deduplication key. Writes a block that several templates add to one file only once |
| `children?` | `KubbReactNode` | The text to write as is |

```tsx
<File baseName="pet.ts" path="src/gen/pet.ts">
  <File.Import names={[{ name: 'faker', space: 'value' }]} path="@faker-js/faker" />
  <Raw name="faker-seed">{'faker.seed(1)'}</Raw>
</File>
```

### Origin

Records where in the input the enclosed sources come from, so openapi-import and similar tools can trace generated code back to definitions. It applies to source blocks in any language inside a `File`. Use it when one template writes code from several places in the input. Without it, a source carries the position of the node being generated. An inner `Origin` takes precedence over an outer one.

| Prop | Type | Description |
|------|------|-------------|
| `pointer?` | `string` | Input location in the format the adapter reads (for example `#/paths/~1pets/get/responses/200`) |
| `children?` | `KubbReactNode` | The sources it applies to |

```tsx
<File baseName="getPets.ts" path="src/gen/getPets.ts">
  <Type export name="GetPetsResponses">
    {printer.print(responses)}
  </Type>
  <Origin pointer={response.pointer}>
    <Type export name="GetPetsStatus200">
      {printer.print(response.schema)}
    </Type>
  </Origin>
</File>
```

### File.Import

Emits imports at the top of the enclosing `File`.

| Prop | Type | Description |
|------|------|-------------|
| `names` | `Array<{ name: string; alias?: string; space?: 'type' \| 'value' }>` | Names to import. `name` is the name on the target module's side (`'default'` is the default export, `'*'` the whole module); `alias` is the local name |
| `path` | `string` | Module to import from |
| `root?` | `string \| null` | File path the import is relative to |

Names with `space` set to `'type'` are emitted with `type`; names without `space` are emitted as values.

```tsx
<File.Import names={[{ name: 'useState', space: 'value' }]} path="react" />
// import { useState } from 'react'

<File.Import names={[{ name: '*', alias: 'z', space: 'value' }]} path="zod" />
// import * as z from 'zod'

<File.Import names={[{ name: 'default', alias: 'useSWR', space: 'value' }]} path="swr" />
// import useSWR from 'swr'

<File.Import names={[{ name: 'Pet', space: 'type' }]} root={target.path} path={types.path} />
// import type { Pet } from './models/Pet'
```

### File.Export

Emits exports at the top of the enclosing `File`.

| Prop | Type | Description |
|------|------|-------------|
| `names` | `Array<{ name: string; alias?: string; space?: 'type' \| 'value' }>` | Names to export. `{ name: '*' }` exports everything, and adding an `alias` to it exports the module under a single name |
| `path` | `string` | Module to export from |

Names without `space` are values.

```tsx
<File.Export names={[{ name: 'Pet', space: 'type' }]} path="./models/petStore" />
// export type { Pet } from './models/petStore'

<File.Export names={[{ name: '*', space: 'value' }]} path="./models/petStore" />
// export * from './models/petStore'

<File.Export names={[{ name: '*', alias: 'models', space: 'value' }]} path="./models" />
// export * as models from './models'
```

### Schema

Prints `node`, adds the printer's imports, and calls the function with the code as `children`. Renders nothing if the printer returns nothing.

| Prop | Type | Description |
|------|------|-------------|
| `node` | `SchemaNode` | The schema to print |
| `printer` | `Printer` | A printer such as one made with `createPrinter` |
| `children` | `(code: string) => KubbReactNode` | Renders a declaration from the code |

```tsx
<Schema node={node} printer={printer}>
  {(code) => (
    <Const export name="petSchema">
      {code}
    </Const>
  )}
</Schema>
```

### JavaScript components

JavaScript components emit TypeScript. All of them accept `export?: boolean | null` (adds `export`) and `JSDoc?: { comments?: Array<string | undefined> } | null` (a JSDoc block). A component directly under `File` becomes an independent source block named by `name`. With `export` it goes into the barrel (not when `default` is also set). In an `inline` file, the importing side uses its body instead of the name.

```tsx
<File baseName="pet.ts" path="src/zod/pet.ts">
  <Const export name="petSchema">
    {'z.object({ id: z.number() })'}
  </Const>
  <Type export name="Pet">
    {'z.infer<typeof petSchema>'}
  </Type>
</File>
```

#### Const

A `const` declaration. The children are the initializer.

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | Name |
| `type?` | `string \| null` | `const name:` の後の型注釈 |
| `asConst?` | `boolean \| null` | 初期化式の後に `as const` |

```tsx
<Const export name="petSchema" type="z.ZodType<Pet>">
  {`z.object({ id: z.number() })`}
</Const>
// export const petSchema: z.ZodType<Pet> = z.object({ id: z.number() })
```

#### Function

A function declaration. The children are the function body.

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | Name |
| `default?` | `boolean \| null` | `export` の後に `default` を出力 |
| `async?` | `boolean \| null` | Emits `async` and wraps `returnType` in `Promise<…>` |
| `params?` | `string \| null` | Parameter list |
| `generics?` | `string \| Array<string> \| null` | Type parameters. An array is joined with commas |
| `returnType?` | `string \| null` | `:` の後の戻り値型 |

```tsx
<Function export async name="getPet" generics={['TData = Pet']} params="petId: string" returnType="TData">
  {'return client.get("/pets/" + petId)'}
</Function>
// export async function getPet<TData = Pet>(petId: string): Promise<TData> { … }
```

#### Function.Arrow

An arrow function assigned to a `const`. Takes every `Function` prop plus `singleLine?: boolean | null` (uses an expression body without braces).

```tsx
<Function.Arrow export name="double" params="n: number" returnType="number" singleLine>
  {`n * 2`}
</Function.Arrow>
// export const double = (n: number): number => n * 2
```

#### Type

A type alias or interface. The children are the type. The barrel re-exports it with `export type`.

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | Alias name |
| `syntax?` | `'type' \| 'interface'` | `'interface'` emits `interface Name { … }`, so the children must be an object type. Defaults to `'type'` |

```tsx
<Type export name="PetId">
  {`string | number`}
</Type>
// export type PetId = string | number

<Type export name="Pet" syntax="interface">
  {`{ id: number }`}
</Type>
// export interface Pet { id: number }
```

### Markdown components

Each Markdown component emits its own source block, so place it directly under `File`, not inside `Code` / `Raw`. Name the file `.md` so that `parserMd` outputs it.

```tsx
import { Callout, File, Frontmatter, Heading, List, Paragraph, jsxRenderer } from 'kubb/jsx'

const renderer = jsxRenderer()

await renderer.render(
  <File baseName="pets.md" path="src/docs/pets.md">
    <Frontmatter data={{ title: 'Pets', layout: 'doc' }} />
    <Heading level={2}>Pets</Heading>
    <Paragraph>{'A pet object with an id and a name.'}</Paragraph>
    <List items={['id: number', 'name: string']} />
    <Callout type="tip">Keep the generator hot with kubb generate --watch.</Callout>
  </File>,
)
```

| Component | Props | Output |
|-----------|-------|--------|
| `Callout` | `type: 'tip' \| 'note' \| 'important' \| 'warning' \| 'caution'` (emitted in uppercase), `title?: string \| null` (text on the marker line), `children: string` (each line gets `> `) | GitHub alert in `> [!TYPE]` notation |
| `Frontmatter` | `data: Record<string, unknown>` | YAML wrapped in `---`. Place it as the first child of `File`. An empty `data` emits nothing |
| `Heading` | `level: 1 \| 2 \| 3 \| 4 \| 5 \| 6` (number of `#`), `children: string` | ATX heading (`level={2}` gives `## Installation`) |
| `List` | `items: ReadonlyArray<string>`, `ordered?: boolean \| null` (numbered `1.`, `2.` ...; the default is a `-` list) | A list with one item per line |
| `Paragraph` | `children: string` | 段落。inline markdown はそのまま通る |

```tsx
<Callout type="warning" title="Heads up">
  Breaking change in v6.
</Callout>
// > [!WARNING] Heads up
// > Breaking change in v6.
```

### Jsx

Embeds a raw JSX string (including fragments), for example as a component body inside `Function`. The children must be a single plain string.

| Prop | Type | Description |
|------|------|-------------|
| `children?` | `string` | The JSX source to write as is |

```tsx
<Function name="MyComponent" export>
  <Jsx>{'return (\n  <>\n    <div>Hello</div>\n  </>\n)'}</Jsx>
</Function>
```

## Notes

- Source: https://kubb.dev/docs/5.x/reference/jsx (docs/5.x/reference/jsx.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): Added `Code` / `Raw` / `Origin`, and `File.Source` is deprecated (5.23.3, #4725). `Type` / `TypeNode` accept `syntax: 'interface'` (5.23.3, #4725). Write `File.Import` / `File.Export` with a `names` array (`{ name, alias?, space? }`). `jsxRenderer` renders JSX when the generator has no `renderer` (5.23.5, #4736). Components that return a Promise, a React element, or a plain object fail with `KUBB_RENDER_FAILED` (5.29.0, #4834). The `inline` prop of `File`, the `Schema` component, and the `Choose a component` table come from the docs diff 5.20 → 5.40 (not recorded individually in the changelog). For the list of deprecated APIs, see [deprecations](./deprecations.md)
- Deprecated (removed in v6): `File.Source` (replace with `Code` / `Raw`, or with `Const` / `Type` / `Function` directly under `File`) and the `inline` prop of `Const` / `Type` / `Function` (replace with `inline` on `File`). Confirmed from the `@deprecated` tags in the `@kubb/renderer-jsx` 5.40.0 sources (`File.tsx`, `js/Const.tsx`, `js/Function.tsx`, `js/Type.tsx`)
- In the `@kubb/ast` 5.40.0 type definitions (`ImportNode` / `ExportNode`), the old `name` / `isTypeOnly` / `isNameSpace` remain marked `@deprecated ... Removed in Kubb v6`. Replace them with `names`
- The statement in the 5.20 page that "`Type` throws if `name` does not start with an uppercase letter" is absent from the official 5.40.0 page, so it was removed (whether the implementation changed is not confirmed by the official docs)

### Inline sources

`copy` and `inline` make a `File` copied or inlined instead of emitted.

- `copy` is the absolute path of a file to copy to the output. If the parser has a `copy` hook, it goes through it. Its sources are subject to the barrel but are not printed
- `inline` means Kubb does not write the file. A file that imports it pulls in the `Const` or `Type` and the imports its body needs. A type used only once, or a bare name, replaces the name. Otherwise it becomes one local declaration, numbered like `Response2` on a collision. Importing a `Function` or an already-emitted `Code` fails with [`KUBB_INLINE_FAILED`](./diagnostics.md) because there is no body

```tsx
<File baseName="AddPet.ts" path="src/gen/models/AddPet.ts" inline>
  <Type export name="AddPetStatus200">
    {'Pet'}
  </Type>
</File>
```

The parser's `inline(files)` hook runs before the barrel, and only those files pull in inline sources. `parserTs` / `parserTsx` provide it. `inline` with an `InlineLanguage` object set still works for older parsers but is deprecated. With the `kubb/jsx` setup, `.tsx` files load `jsx-runtime` / `jsx-dev-runtime` from `kubb/jsx`.

## Related

- [kit-api](./kit-api.md)
- [deprecations](./deprecations.md)
- [diagnostics](./diagnostics.md)
