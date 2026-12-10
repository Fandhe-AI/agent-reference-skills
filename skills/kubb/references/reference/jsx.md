# JSX renderer

`kubb/jsx` は `@kubb/renderer-jsx` を背景とする JSX ベースの renderer。`kubb/kit` の `ast.factory` ノードビルダーの代わりに、JSX でテンプレートのファイルを記述する。

## Signature / Usage

tsconfig で `kubb/jsx` ランタイムを指定する（React ではなく）:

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

- renderer はテンプレートが返すものを `FileNode` に変換する。kit は既定で `jsxRenderer` で JSX を描画するため、JSX テンプレート、または `ast.factory` で `FileNode` を返すテンプレートには `addTemplate(template)` で足りる。別の renderer は `addTemplate(template, { renderer })`、描画を省くには `renderer: null`
- `jsxRenderer()` は `render`（JSX 要素を渡す）と `files`（生成ファイルを読み戻す）を持つ renderer を返す
- `createRenderer`（`kubb/kit`）は `{ render, files, [Symbol.dispose] }` を返すファクトリを取り、別のテンプレート形式用の renderer を作る
- `jsxRenderer` は React を使わない。コンポーネントは素の関数として 1 回実行され、hooks・suspense・class コンポーネントは動かない。`async` コンポーネントや別の JSX ランタイム（React など）の要素は `KUBB_RENDER_FAILED` で描画に失敗する

## Built-in components

| Group | Components |
|-------|------------|
| Core | `File`, `Code`, `Raw`, `Origin`, `File.Import`, `File.Export`, `Schema` |
| JavaScript | `Const`, `Function`, `Function.Arrow`, `Type` |
| Markdown | `Callout`, `Frontmatter`, `Heading`, `List`, `Paragraph` |
| JSX | `Jsx` |

`Code` / `Raw` の中では `<br />` が改行になる。

### Choose a component

`File` の中身は import・export・source ブロックのいずれか。source ブロックは内容で選ぶ:

| The content is | Use | Barrels list it |
|----------------|-----|-----------------|
| JSX で書いた宣言 | `Const` / `Type` / `Function`（`export` 付き） | Yes, when exported |
| printer やテンプレートが既に出力した宣言 | `Code`（`export` 付き） | Yes, when exported |
| 宣言を伴わないテキスト（文・JSON など） | `Raw` | No |
| Markdown | Markdown コンポーネント | No |

### File

`baseName` と `path` を渡すと生成ファイルを宣言する。どちらも省略すると children をインライン描画する。`File` 直下の `Code` / `Raw` の外のテキストは throw する。

| Prop | Type | Description |
|------|------|-------------|
| `baseName` | `` `${string}.${string}` `` | 拡張子付きファイル名（例 `petStore.ts`） |
| `path` | `string` | 完全な出力パス |
| `meta?` | `object \| null` | plugin が読むメタデータ |
| `banner?` | `string \| null` | source ブロックの前に置くテキスト |
| `footer?` | `string \| null` | source ブロックの後に置くテキスト |
| `copy?` | `string \| null` | 出力にコピーするファイルの絶対パス |
| `inline?` | `boolean \| null` | ファイルを書き出さない。それを import するファイルが宣言を取り込む（下記 Inline sources） |
| `children?` | `KubbReactNode` | ファイルの source・import・export |

```tsx
<File baseName="petStore.ts" path="src/models/petStore.ts">
  <Type export name="Pet">
    {`{ id: number; name: string }`}
  </Type>
</File>
```

### Code

`File` 内の、任意の言語の出力済み宣言（printer が出すスキーマ、テキストで組んだ class など）。JSX で書く宣言や TypeScript の型は `File` 直下に JavaScript コンポーネントを置く。

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | 宣言名（barrel と重複排除用） |
| `export?` | `boolean` | barrel に載せる。テキスト自体には `export` が別途必要 |
| `default?` | `boolean` | default export とする（barrel は除外） |
| `space?` | `'type' \| 'value'` | 型か値か。既定 `'value'`。`'type'` の import と barrel は `type` を付けて出力 |
| `children?` | `KubbReactNode` | 出力済みの宣言 |

```tsx
<File baseName="pet.ts" path="src/gen/pet.ts">
  <Code name="petSchema" export>
    {printer.print(node)}
  </Code>
</File>
```

### Raw

`File` 内の、宣言を伴わないテキスト（`faker.seed(1)` のような文・JSON・markdown）。barrel は除外する。

| Prop | Type | Description |
|------|------|-------------|
| `name?` | `string` | 重複排除のキー。複数テンプレートが 1 ファイルに足すブロックを 1 回だけ書く |
| `children?` | `KubbReactNode` | そのまま書くテキスト |

```tsx
<File baseName="pet.ts" path="src/gen/pet.ts">
  <File.Import names={[{ name: 'faker', space: 'value' }]} path="@faker-js/faker" />
  <Raw name="faker-seed">{'faker.seed(1)'}</Raw>
</File>
```

### Origin

中の source が input のどこ由来かを記録し、openapi-import などが生成コードから定義へ辿れるようにする。`File` 内のあらゆる言語の source ブロックに効く。1 テンプレートが input の複数箇所のコードを書く場合に使う。使わなければ source は生成中のノードの位置を持つ。内側の `Origin` が外側に優先する。

| Prop | Type | Description |
|------|------|-------------|
| `pointer?` | `string` | adapter が読む形式の input 位置（例 `#/paths/~1pets/get/responses/200`） |
| `children?` | `KubbReactNode` | 適用先の source |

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

囲む `File` の先頭に import を出力する。

| Prop | Type | Description |
|------|------|-------------|
| `names` | `Array<{ name: string; alias?: string; space?: 'type' \| 'value' }>` | import する名前。`name` は相手モジュール側の名前（`'default'` は default export、`'*'` はモジュール全体）、`alias` はローカル名 |
| `path` | `string` | import 元のモジュール |
| `root?` | `string \| null` | import の相対基準となるファイルパス |

`space` が `'type'` の名前は `type` 付きで、`space` なしは値として出力される。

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

囲む `File` の先頭に export を出力する。

| Prop | Type | Description |
|------|------|-------------|
| `names` | `Array<{ name: string; alias?: string; space?: 'type' \| 'value' }>` | export する名前。`{ name: '*' }` は全部を export し、それに `alias` を付けるとモジュールを 1 つの名前で export する |
| `path` | `string` | export 元のモジュール |

`space` なしの名前は値。

```tsx
<File.Export names={[{ name: 'Pet', space: 'type' }]} path="./models/petStore" />
// export type { Pet } from './models/petStore'

<File.Export names={[{ name: '*', space: 'value' }]} path="./models/petStore" />
// export * from './models/petStore'

<File.Export names={[{ name: '*', alias: 'models', space: 'value' }]} path="./models" />
// export * as models from './models'
```

### Schema

`node` を print し、printer の import を足し、コードを `children` に渡して呼ぶ。printer が何も返さなければ何も描画しない。

| Prop | Type | Description |
|------|------|-------------|
| `node` | `SchemaNode` | print するスキーマ |
| `printer` | `Printer` | `createPrinter` で作った printer など |
| `children` | `(code: string) => KubbReactNode` | コードから宣言を描画する |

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

JavaScript コンポーネントは TypeScript を出力する。いずれも `export?: boolean | null`（`export` を付ける）と `JSDoc?: { comments?: Array<string | undefined> } | null`（JSDoc ブロック）を受け取る。`File` 直下のコンポーネントは `name` を名前とする独立した source ブロックになる。`export` で barrel に載る（`default` も付くと除く）。`inline` ファイルでは、import する側が名前の代わりにその本体を使う。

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

`const` 宣言。children が初期化式。

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | 名前 |
| `type?` | `string \| null` | `const name:` の後の型注釈 |
| `asConst?` | `boolean \| null` | 初期化式の後に `as const` |

```tsx
<Const export name="petSchema" type="z.ZodType<Pet>">
  {`z.object({ id: z.number() })`}
</Const>
// export const petSchema: z.ZodType<Pet> = z.object({ id: z.number() })
```

#### Function

関数宣言。children が関数本体。

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | 名前 |
| `default?` | `boolean \| null` | `export` の後に `default` を出力 |
| `async?` | `boolean \| null` | `async` を出力し `returnType` を `Promise<…>` で包む |
| `params?` | `string \| null` | 引数リスト |
| `generics?` | `string \| Array<string> \| null` | 型パラメーター。配列はカンマ結合 |
| `returnType?` | `string \| null` | `:` の後の戻り値型 |

```tsx
<Function export async name="getPet" generics={['TData = Pet']} params="petId: string" returnType="TData">
  {'return client.get("/pets/" + petId)'}
</Function>
// export async function getPet<TData = Pet>(petId: string): Promise<TData> { … }
```

#### Function.Arrow

`const` に代入するアロー関数。`Function` の全 prop に加えて `singleLine?: boolean | null`（波括弧なしの式本体にする）。

```tsx
<Function.Arrow export name="double" params="n: number" returnType="number" singleLine>
  {`n * 2`}
</Function.Arrow>
// export const double = (n: number): number => n * 2
```

#### Type

type alias または interface。children が型。barrel は `export type` で re-export する。

| Prop | Type | Description |
|------|------|-------------|
| `name` | `string` | alias 名 |
| `syntax?` | `'type' \| 'interface'` | `'interface'` は `interface Name { … }` を出力するため children はオブジェクト型にする。既定 `'type'` |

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

各 Markdown コンポーネントは自前の source ブロックを出力するため、`Code` / `Raw` の中ではなく `File` 直下に置く。ファイル名を `.md` にして `parserMd` に出力させる。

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
| `Callout` | `type: 'tip' \| 'note' \| 'important' \| 'warning' \| 'caution'`（大文字で出力）, `title?: string \| null`（marker 行のテキスト）, `children: string`（各行に `> ` が付く） | `> [!TYPE]` 記法の GitHub alert |
| `Frontmatter` | `data: Record<string, unknown>` | `---` で囲んだ YAML。`File` の最初の child に置く。空の `data` は何も出力しない |
| `Heading` | `level: 1 \| 2 \| 3 \| 4 \| 5 \| 6`（`#` の数）, `children: string` | ATX 見出し（`level={2}` なら `## Installation`） |
| `List` | `items: ReadonlyArray<string>`, `ordered?: boolean \| null`（`1.`, `2.` … 番号付き。既定は `-` のリスト） | 1 行 1 項目のリスト |
| `Paragraph` | `children: string` | 段落。inline markdown はそのまま通る |

```tsx
<Callout type="warning" title="Heads up">
  Breaking change in v6.
</Callout>
// > [!WARNING] Heads up
// > Breaking change in v6.
```

### Jsx

生の JSX 文字列（fragment 含む）を、`Function` 内のコンポーネント本体などとして埋め込む。children は 1 つの plain string 必須。

| Prop | Type | Description |
|------|------|-------------|
| `children?` | `string` | そのまま書く JSX ソース |

```tsx
<Function name="MyComponent" export>
  <Jsx>{'return (\n  <>\n    <div>Hello</div>\n  </>\n)'}</Jsx>
</Function>
```

## Notes

- Source: https://kubb.dev/docs/5.x/reference/jsx （kubb@5.40.0 の docs/5.x/reference/jsx.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `Code` / `Raw` / `Origin` を追加し `File.Source` は非推奨（5.23.3, #4725）。`Type` / `TypeNode` が `syntax: 'interface'` を受け取る（5.23.3, #4725）。`File.Import` / `File.Export` は `names` 配列（`{ name, alias?, space? }`）で書く。`jsxRenderer` は generator に `renderer` がなければ JSX を描画する（5.23.5, #4736）。Promise・React element・plain object を返すコンポーネントは `KUBB_RENDER_FAILED`（5.29.0, #4834）。`File` の `inline` prop・`Schema` コンポーネント・`Choose a component` の表は docs diff 5.20 → 5.40 による（changelog に個別記録なし）。非推奨 API 一覧は [deprecations](./deprecations.md)
- 非推奨（v6 で削除）: `File.Source`（`Code` / `Raw`、または `File` 直下の `Const` / `Type` / `Function` に置き換える）と、`Const` / `Type` / `Function` の `inline` prop（`File` の `inline` に置き換える）。`@kubb/renderer-jsx` 5.40.0 のソース（`File.tsx`、`js/Const.tsx`、`js/Function.tsx`、`js/Type.tsx`）の `@deprecated` で確認済み
- `@kubb/ast` 5.40.0 の型定義（`ImportNode` / `ExportNode`）では、旧 `name` / `isTypeOnly` / `isNameSpace` が `@deprecated ... Removed in Kubb v6` として残る。`names` に置き換える
- 5.20 のページにあった「`Type` の `name` が大文字で始まらないと throw」という記述は 5.40.0 の公式ページに無いため削除した（実装の変更かどうかは公式未確認）

### Inline sources

`copy` と `inline` は `File` を出力せずコピー・取り込みにする。

- `copy` は出力にコピーするファイルの絶対パス。parser に `copy` フックがあればそれを通る。その source は barrel の対象になるが print はされない
- `inline` は Kubb がファイルを書かないことを意味する。それを import するファイルは、本体が必要とする `Const` または `Type` と import を取り込む。1 回だけ使う型や素の名前は名前の代わりに入る。それ以外は 1 つのローカル宣言になり、衝突すれば `Response2` のように番号が付く。`Function` や出力済みの `Code` を import すると本体がないため [`KUBB_INLINE_FAILED`](./diagnostics.md) で失敗する

```tsx
<File baseName="AddPet.ts" path="src/gen/models/AddPet.ts" inline>
  <Type export name="AddPetStatus200">
    {'Pet'}
  </Type>
</File>
```

parser の `inline(files)` フックは barrel より前に実行され、そのファイルだけが inline source を取り込む。`parserTs` / `parserTsx` が持つ。`InlineLanguage` オブジェクトを設定した `inline` は古い parser 向けに動くが非推奨。`kubb/jsx` の Setup をすると、`.tsx` は `jsx-runtime` / `jsx-dev-runtime` を `kubb/jsx` から読み込む。

## Related

- [kit-api](./kit-api.md)
- [deprecations](./deprecations.md)
- [diagnostics](./diagnostics.md)
