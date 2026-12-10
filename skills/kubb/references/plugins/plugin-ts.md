# @kubb/plugin-ts

OpenAPI スキーマから TypeScript の型・インターフェースを生成するプラグイン。

## Signature / Usage

### インストール

```bash
npm install --save-dev @kubb/plugin-ts
```

### 設定例

`Pet` スキーマ（`status` enum 付き）に対し、この config は `src/gen/types/Pet.ts` を書き出す。

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

```typescript
// excerpt, without JSDoc
export const petStatusEnum = {
  available: 'available',
  pending: 'pending',
  sold: 'sold',
} as const

export type PetStatusEnumKey = (typeof petStatusEnum)[keyof typeof petStatusEnum]

export type Pet = {
  id?: bigint
  name: string
  photoUrls: string[]
  status?: PetStatusEnumKey
}
```

## Options / Props

`enumType` / `enumSuffix` / `enumTypeSuffix` / `enumKeyCasing` は単一の `enum` オブジェクトに統合された。`dateType` / `integerType` / `unknownType` / `emptySchemaType` は `adapterOas` に移動した。`contentType` / `paramsCasing` / `generators` は削除され、`transformers.name` は `resolver` に置き換わった（v4 → v5）。

| オプション | 型 | デフォルト | 説明 |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'types', barrel: { type: 'named' } }` | 出力先（`path` / `mode` / `barrel` / `banner` / `footer`） |
| `group` | `Group` | None | tag / path によるフォルダー分割（`output.mode: 'directory'` 必須） |
| `enum` | `{ type?, constCasing?, typeSuffix?, keyCasing? }` | `{ type: 'asConst', constCasing: 'camelCase', typeSuffix: 'Key', keyCasing: 'none' }` | enum の表現形式・ケーシングをまとめて指定。`type`: `'asConst' \| 'enum' \| 'constEnum' \| 'literal' \| 'inlineLiteral'`（`'inlineLiteral'` は property 上の enum を使用箇所に inline する。`$ref` が指すコンポーネント enum は名前付き型のまま）、`constCasing`: `'camelCase' \| 'pascalCase'`（`asConst` のみ）、`typeSuffix`: `asConst` の補助型の接尾辞（`''` で省略）、`keyCasing`: `'none' \| 'camelCase' \| 'pascalCase' \| 'snakeCase' \| 'screamingSnakeCase'` |
| `syntaxType` | `'type' \| 'interface'` | `'type'` | オブジェクトスキーマを type alias か interface で出力 |
| `optionalType` | `'questionToken' \| 'undefined' \| 'questionTokenAndUndefined'` | `'questionToken'` | オプショナルフィールドの表記 |
| `arrayType` | `'array' \| 'generic'` | `'array'` | 配列構文（`Type[]` vs `Array<Type>`） |
| `operations` | `'export' \| 'inline'` | `'inline'` | operation ごとの型ファイル（`AddPetOptions` / `AddPetResponses` / `AddPetStatus200` / `AddPetPath` 等。response の `headers` は `ListPetsStatus200Headers`、cookie は `ListPetsCookies`）を出力するか（`'export'`）、スキーマ型のみ出力して利用側に inline 展開するか（`'inline'`、6.0.0 から既定）。出力先を単一ファイル（`output: { path: 'types.ts' }`）にした場合はスキーマも同じファイルにあるため operation 型も export される |
| `include` | `Array<Include>` | None | 対象を絞り込むフィルタリング |
| `exclude` | `Array<Exclude>` | `[]` | 対象を除外するフィルタリング |
| `override` | `Array<Override>` | `[]` | パターン単位のオプション上書き |
| `resolver` | `ResolverInput<ResolverTs>` | `resolverTs` | 生成名・ファイルパスのカスタマイズ（旧 `transformers.name`）。1 つの patch または patch の配列（左から右へ `resolverTs` に merge）。省略したメンバーは既定のまま。メンバーは下記「Resolver members」 |
| `macros` | `Array<Macro>` | `[]` | 出力前の AST ノード書き換え |
| `printer` | `{ nodes?: PrinterTsNodes }` | None | スキーマ種別ごとのハンドラー差し替え。各ハンドラーは TypeScript の型を文字列で返す（コンパイラーノードを返すハンドラーは deprecated） |

### Resolver members

`resolver` の共通メンバー `name` / `file` / `imports` に加え、`resolverTs` は次のメンバーを持つ（`.d.ts` の `ResolverTs` と一致を確認済み）。

| メンバー | 例 |
|---------|-----|
| `param.name(node, param)` | `'DeletePetPathPetId'` |
| `param.path(node, param)` | `'GetPetByIdPath'` |
| `param.query(node, param)` | `'FindPetsByStatusQuery'` |
| `param.headers(node, param)` | `'DeletePetHeaders'` |
| `param.cookies(node, param)` | `'GetCookiesCookies'` |
| `response.status(node, statusCode)` | `'ListPetsStatus200'` |
| `response.headers(node, statusCode)` | `'ListPetsStatus200Headers'` |
| `response.options(node)` | `'ListPetsOptions'` |
| `response.responses(node)` | `'ListPetsResponses'` |
| `response.response(node)` | `'ListPetsResponse'` |
| `response.body(node)` | `'CreatePetBody'` |
| `enum.keyName(node, enumTypeSuffix?)` | `'PetStatusKey'` |

## Notes

- Migration (v4 → v5): `enumType` / `enumTypeSuffix` / `enumKeyCasing` は `enum` の `type` / `typeSuffix` / `keyCasing` へ。`'asPascalConst'` は `{ type: 'asConst', constCasing: 'pascalCase' }`
- 生成されるリクエスト入力は `operations: 'export'` のとき `body` / `path` / `query` / `headers` を持つ `*Options`。プロパティは OpenAPI の名前を保持（`pet_id`、`X-Api-Key` など）
- 既定の enum は const-asserted オブジェクト + `*Key` ユニオン型。インライン enum 名は operation スコープ。開いた string ユニオンは `(string & {})` で補完候補を保持
- `output` オブジェクトを渡すと既定の `barrel: { type: 'named' }` が置き換わる（plugin-barrel.md 参照）
- `typeSuffix: ''` と `constCasing: 'pascalCase'` の組み合わせで const と型が同名 `PetStatus` に統合される
- `operations: 'export'`（v5 の既定）で operation ファイル名がスキーマファイル名と大文字小文字無視で衝突する場合は `Operation` 接尾辞が付く（operation `point` は `PointOperation.ts`、スキーマ `Point.ts` と共存）。`plugin-zod` / `plugin-faker` も同じ命名。`'inline'` には Kubb 5.27.1 以降が必要（6.0.0 changelog: 名前衝突した inline import を alias 化する）。`resolver` に `param.cookies` と `response.headers` が追加された
- Migration (5.11 → 5.20): printer handlers that return TypeScript compiler nodes are deprecated and will be removed in the next major. They still work when `@kubb/parser-ts` and `typescript` 5 or 6 (or `@typescript/typescript6` next to TypeScript 7) are installed; without `@kubb/parser-ts` the build stops with an error. The macro helper is imported as `defineMacro` from `kubb/kit` (was `ast.defineMacro`)
- Migration (v5 → v6): `@kubb/plugin-ts` 6.0.0 は major。`operations` の既定が `'export'` から `'inline'` に変わり、operation ごとの型ファイル（`types/pet/AddPet.ts`）と `AddPetOptions` / `AddPetResponses` / `GetPetByIdStatus200` などの operation 型が出力されなくなる。クライアント・フック・モックが利用箇所で inline 展開する。v5 の出力を保つには `pluginTs({ operations: 'export' })`。Kubb `^5.27.1` が必要
  - 手順: `npm install --save-dev kubb@latest @kubb/plugin-ts@6` → `npx kubb generate`（per-operation 型ファイルが消える）→ `npx tsc --noEmit`（削除された operation 型の import がコンパイルエラーになる）→ 下表で修正
  - 影響: operation 型（`AddPetOptions` など）の import → スキーマ型（`Pet` など）を import するか `operations: 'export'`。`isResponseError<GetPetByIdResponses>(error)` の responses 型 → `operations: 'export'`（inline には名前付き responses 型が無い）。カスタム printer の `examples` オプション → 削除（型がスキーマ全体の `@example` を持たなくなった）
  - コンパイルは通るが変わる点: 出力はスキーマ型のみ（単一出力ファイルは operation 型も export）。inline 化したスキーマが既存の名前と衝突すると `Options2` / `Response2` のように alias される。operation 内で宣言した enum は inline モードでは literal union。前のステータスコードと同じ response headers は `ListPetsStatus429Headers = ListPetsStatus200Headers` のように alias。プロパティコメントの末尾 `@type`（`@type integer \| undefined` など）が無くなり、型がスキーマ全体や response body の `@example` を持たず、プロパティだけが持つ
  - 参照: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/migrate-to-v6
- Migration (5.5.1 → 6.0.12): 5.6.0 で `resolver` が patch の配列を受け付ける（左から右に merge）。5.7.0 で plugin-ts が `typeGenerator` を廃止し template（`typeSchema` / `typeOperation`）を `addTemplate` で登録する形に変更（出力は同じ）。5.7.1 で識別子でないオブジェクト型のキーはシングルクォート（`{ 'content-type': string }`）。5.7.2 で `additionalProperties` の値が nullable のとき index signature に `| null` を付与。5.7.3 で nullable な union は `Foo | null`（`Foo | (null | null)` ではない）、メンバー無しの union は `never`、`printer.nodes` 内で `this.base(node)` が使える、`resolver.enum.keyName(node)` は接尾辞なしで `Key` を付与。5.7.4 で inline enum（parameters / response headers）に `enumSuffix` が付き（`FindPetsByStatusStatusEnum`）、`not` 内だけの値は runtime enum を出力しない。6.0.6 で単一メンバー `allOf` の `additionalProperties` は参照先スキーマを出力（`unknown` ではない）。出典は `@kubb/plugin-ts` CHANGELOG.md（6.0.12 まで）
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/options と https://kubb.dev/extensions/kubb-labs/plugin-ts （`@kubb/plugin-ts@6.0.12`、`kubb-labs/plugins` タグ `@kubb/plugin-ts@6.0.12`（commit `6ad1803`）の `packages/plugin-ts/docs/{overview,options}.md` と `.d.ts`、取得日 2026-12-10）
- カスタマイズ（resolver の prefix、printer の schema 型マッピング、description の削除）は [ts-customization](../plugin-guides/ts-customization.md) を参照

## Related

- [ts-customization](../plugin-guides/ts-customization.md)
- [plugin-barrel](./plugin-barrel.md)
