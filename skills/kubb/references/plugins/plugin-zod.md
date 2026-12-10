# @kubb/plugin-zod

OpenAPI スキーマから Zod バリデーションスキーマを生成するプラグイン。v5 で Zod v3 対応は廃止され、`zod@^4` 専用になった（plugin-zod 5.14.0 の docs に準拠）。

## Signature / Usage

### インストール

```bash
npm install --save-dev @kubb/plugin-zod
npm install zod
```

他のプラグインは不要。利用側アプリに `zod` v4 を入れる（`compile` は 4.5 以上、`typeGuards` は 4.6 以上）。`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client` は `validator` オプション指定時にこのスキーマを使う。`kubb add` / `kubb init` / `kubb update` は `package.json` に無ければ `zod` を追加する（5.13.10、`kubb` を更新した場合のみ）。

### 設定例

```typescript
import { defineConfig } from 'kubb/config'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginZod({ inferred: true })],
})
```

## Options / Props

`version` オプションは削除された（Zod v4 専用）。`typed` は `inferred: true` に置き換わった（5.x で `inferred: 'codec'` が追加）。`dateType` / `unknownType` / `emptySchemaType` は `adapterOas` に移動した。`mapper` / `operations` / `wrapOutput` は削除され、`resolver` / `macros` / `printer` に統合された。

| オプション | 型 | デフォルト | 説明 |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'zod', barrel: { type: 'named' } }` | 出力先（`path` / `mode` / `barrel` / `banner` / `footer`） |
| `group` | `Group` | None | tag / path によるフォルダー分割 |
| `importPath` | `string` | `mini ? 'zod/mini' : 'zod'` | `z` の import 元モジュール。`'zod'` / `'zod/mini'` は `import * as z`、カスタムは `import { z }`（名前付き export が必要） |
| `inferred` | `boolean \| 'codec' \| 'direction'` | `false` | 各スキーマの隣に型エイリアスを export（PascalCase 名 + `SchemaType`）。`true` は全スキーマに `z.infer<typeof schema>`、`'codec'` は request スキーマ（body / params）に `z.input<>`、response スキーマに `z.output<>`（codec 利用時にクライアント / query hooks が `@kubb/plugin-ts` なしで operation 型を取れる。`'direction'` は `'codec'` の deprecated 名）。operation ごとの `ResponsesSchema` と inferred 型も出力 |
| `coercion` | `boolean \| { dates?: boolean, strings?: boolean, numbers?: boolean }` | `false` | `z.coerce` による型変換。`false` でも `format: int64`（`bigint` 型、adapter 既定）は `z.coerce.bigint().pipe(z.int64())`（adapter の `integerType: 'number'` では `z.int()`） |
| `guidType` | `'uuid' \| 'guid'` | `'uuid'` | `format: uuid` のバリデーター（`z.uuid()` / 緩い `z.guid()`） |
| `regexType` | `'literal' \| 'constructor'` | `'literal'` | OpenAPI `pattern` の表現（`.regex(/.../)` / `.regex(new RegExp('...'))`） |
| `oneOfType` | `'union' \| 'xor'` | `'union'` | discriminator の無い `oneOf` の検証方法。`'union'` は `z.union([...])`（インライン object メンバーは strict object で、extra key は spec が許してもエラー。全メンバーが `required` キーだけを列挙する `oneOf: [{ required: [a] }, { required: [b] }]` ではメンバーを開いたままにし、raw input に対する `refine` でちょうど 1 メンバーのキーを要求する。同じスキーマまたは `allOf` のインラインプロパティと並ぶ場合も開いたままで、その検査は付かない）、`'xor'` は `z.xor([...])`（ちょうど 1 メンバー一致、Zod 4.2 以上）。discriminator 付きで全メンバーが object の `oneOf` は `z.discriminatedUnion(...)`、`anyOf` は常に `z.union(...)` |
| `compile` | `boolean \| { strict?: boolean }` | `false` | スキーマを `z.compile(...)` で包み検証コード化（Zod 4.5 以上）。`true` はコンパイル不能な部分があればインタープリターへフォールバック、`{ strict: true }` は Zod が throw（ただし Kubb が未コンパイルのまま残すスキーマを除く）。循環参照（`z.lazy`）と、`meta: 'schema'` で独自 runtime メタデータを足していない bare `$ref` レスポンスエイリアスは未コンパイル（`petSchema.describe('A pet')` のようなエイリアスはコンパイルされる）。coerce されたフィールド（`int64` 含む）は Zod のインタープリターで実行される |
| `mini` | `boolean` | `false` | Zod Mini スキーマ生成（beta）。`importPath` の既定が `'zod/mini'` になる |
| `typeGuards` | `boolean \| { is?: boolean, assert?: boolean }` | `false` | `is*` 型ガードと `assert*` アサーションを生成（Zod 4.6 以上。オブジェクト形式では片方ずつ無効化。どちらも既定 `true` なので `{ assert: false }` は `is*` のみ生成）。どちらも `z.input<typeof schema>`（default / transform 実行前の値）に narrow する。output 型が必要なら `parse` を呼ぶ |
| `meta` | `MetaPlacement \| { title?, description?, deprecated?, examples?: MetaPlacement }` | `'jsdoc'` | スキーマの `title` / `description` / `deprecated` / `examples` の出力先。`MetaPlacement` は `'schema'`（`.meta({ … })`。description のみなら `.describe('…')`。`mini` では `.check(z.meta({ … }))` / `.check(z.describe('…'))` で Zod 4.1.13 以上）・`'jsdoc'`（スキーマ const と各 object property の上の JSDoc。`@deprecated` / `@example`）・`['jsdoc', 'schema']`（両方）・`false`（何も出さない）。オブジェクトでフィールドごとに指定でき、省略したフィールドは既定のまま。`$ref` のスキーマ const には `$ref` の隣に付いたメタデータ（リクエストボディの description など）だけが出る |
| `include` | `Array<Include>` | None | 対象を絞り込む |
| `exclude` | `Array<Exclude>` | `[]` | 対象を除外する |
| `override` | `Array<Override>` | `[]` | パターン単位のオプション上書き |
| `resolver` | `ResolverInput<ResolverZod>` | `resolverZod` | 生成名・ファイルパスのカスタマイズ（旧 `transformers.name`）。1 つの patch または patch の配列（左から右へ `resolverZod` に merge）。メンバーは下記「Resolver members」 |
| `macros` | `Array<Macro>` | `[]` | 出力前の AST ノード書き換え |
| `printer` | `{ nodes?: PrinterZodNodes \| PrinterZodMiniNodes }` | None | スキーマ種別ごとのハンドラー差し替え（旧 `wrapOutput`）。`this.base(node)` で既定出力、`this.transform(node)` で再帰 |

### Resolver members

`resolver` の共通メンバーに加え、`resolverZod` は次のメンバーを持つ（`.d.ts` と一致を確認）。

- `schema`: `typeName(name)` / `type(name)` / `inputName(name)` / `inputTypeName(name)` / `isName(name)` / `assertName(name)`
- `param`: `name` / `path` / `query` / `headers` / `cookies`（それぞれ `(node, param) => string`）
- `response`: `status(node, statusCode)` / `headers(node, statusCode)` / `body(node)` / `responses(node)` / `response(node)` / `error(node)` / `options(node)`

### meta の例（`meta: 'schema'`）

```typescript
export const petSchema = z.object({
  name: z.string().meta({ description: 'The pet name.', examples: ['Rex'] }),
}).meta({ title: 'Pet', description: 'A pet in the store.', deprecated: true })
```

### coercion の例

```typescript
// true: z.coerce.string(), z.coerce.number(), z.coerce.date()
// { numbers: true, strings: false }: z.string(), z.coerce.number()
```

### mini モードの例（beta）

```typescript
import { z } from 'zod/mini'
z.optional(z.string())
z.nullable(z.number())
z.array(z.string()).check(z.minLength(1), z.maxLength(10))
```

## Notes

- Migration (v4 → v5): `typed: true` は `inferred: true`。inferred 型名は `Type` で終わる（`PetSchema` → `PetSchemaType`）
- Migration (v4 → v5): レスポンススキーマに `Status<code>` が付く（`listPets200Schema` → `listPetsStatus200Schema`）
- Migration (v4 → v5): `wrapOutput` は printer override に置き換え。`operations` は削除（operation/path マップの再構築にはカスタムプラグインが必要）
- Migration (v4 → v5): 出力は Zod 4 のチェーン呼び出し。`mini: true` では関数型ラッパー。getter は循環参照のみ
- `coercion.dates` は `Date` 型フィールド（adapter の `dateType: 'date'`）のみを変換。ISO 文字列フィールドと `format: time` は変換しない（`new Date()` が素の `HH:mm:ss` を解析できないため）
- printer ハンドラーは `this.options.direction`（レスポンスは `'decode'`、リクエストボディ・パラメーターは `'encode'`）を読める。方向ごとに式が異なると `${name}InputSchema` も出力される
- `coercion.numbers` は number / integer フィールドと、数値 `format`（`type: integer, format: int32` 等）を持つ enum を変換する（他の enum は対象外）。そうした enum が `oneOf` の discriminator だと `z.discriminatedUnion` ではなく `z.union` になる。`number` 型の integer は `z.coerce.number().int()`（Zod Mini では `z.coerce.number().check(z.int())`）になり、`format: int32` / `uint32` は `.min()` / `.max()` で範囲チェックを保つ。`bigint` 型の `int64` は `z.coerce.bigint().pipe(z.int64())` のまま。`coercion.strings` は `base64` / `base64url` / `jwt` / `ulid` / `iban` / `duration` / `hostname` の validator を `z.coerce.string()` に置き換える（`email` / `uri` / `uuid` / `ipv4` / `ipv6` は validator 維持）
- `z.compile` は `z.coerce` と `z.xor` をコンパイルできない。`strict: true` ではそれらを含むスキーマ（と、それを含む union や `$ref` 経由で循環に届くスキーマ）は未コンパイルのまま（`ZodCompileUnsupportedError` を避けるため）。coerce を含む object / array はコンパイルされ、coerce されたフィールドだけがインタープリターで動く。`bigint` 型の `format: int64` は常に coerce されるため、`int64` スキーマをコンパイルしたい場合は adapter の [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) を設定する
- `resolver` に `param.cookies` と `response.headers` が追加された
- Migration (5.9.1 → 5.14.0): 5.10.0 で各スキーマの `description` を const の上の JSDoc として出し（`@deprecated` 付き）、operation の `path` / `query` / `headers` / `cookies` の group スキーマが単一パラメーターのスキーマを参照する。5.10.0 で `format: int64` / `uint64` は `z.coerce.bigint().pipe(z.int64())` / `.pipe(z.uint64())`（`ZodPipe` なので追加チェックは pipe の内側にチェーンする）、`minimum` / `maximum` は `BigInt('…')`、`int8` / `int16` / `uint8` / `uint16` も範囲チェック。5.11.0 で `resolver` が patch の配列を受け付ける。5.11.2 で `adapterOas` 以外のカスタム adapter を許可し、printer の `dateType` オプションは削除（`datetime` ノードの `offset` / `local` フラグを読む）。5.12.0 で `zodGenerator` を廃止し `zodSchema` / `zodOperation` template を `addTemplate` で登録。5.13.0 で `not` を検証（`refine` を追加。`mini: true` の `date-time` は `z.iso.datetime()`）、`pattern` がコンパイル不能なら `KUBB_INVALID_SPEC`、`allOf` で共通 enum 値が無いプロパティは `z.never()`。5.13.6 で `is*` / `assert*` が `z.input` に narrow、`maxItems` が長さと一致する `prefixItems` タプルは閉じる、単一メンバー `allOf` の `additionalProperties` は参照先を出力。5.14.0 で `meta` オプション追加（既定 `'jsdoc'` により `title` が出力され、examples は `.meta({ examples })` から `@example` 行へ移り、JSDoc と `.describe()` の二重出力がなくなる）、`oneOf` の required-only メンバーは開いたまま、継承キー（`toString` 等）を own key として検査。Kubb `^5.27.1` が必要（5.13.2）（`@kubb/plugin-zod` CHANGELOG.md）
- Migration (5.11 → 5.20): `format: int64` now prints `z.coerce.bigint()` (was `z.bigint()`); `format: byte` / `binary` now print `z.instanceof(Blob)` and `format: base64` stays `z.base64()`; `regexType: 'constructor'` prints `new RegExp("...")` with double quotes; `inferred: 'codec'` is new, and with `inferred: true` a request type is the encoded type (for example a string, not `Temporal.PlainTime`)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/options と https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/coercion ・ https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/compiled-schemas （`@kubb/plugin-zod@5.14.0`、`kubb-labs/plugins` タグ `@kubb/plugin-zod@5.14.0`（commit `69c46d7`）の `packages/plugin-zod/docs/**` と `.d.ts`、取得日 2026-12-10）。coercion / compile / inferred / format mapping の詳細は upstream の新規 guides（`guides/coercion` / `compiled-schemas` / `inferred-types` / `format-mappings`）にあるが、本スキルにはそれらのページは無い
- カスタマイズの詳細は plugin-guides の zod-customization（Encode custom types）を参照

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
- [zod-customization](../plugin-guides/zod-customization.md)
