# Printer の上書き

A Printer is not the end of the pipeline; it works inside a Plugin's template (formerly Generator). The [Adapter](../adapters/adapter-oas.md) converts the spec into the [AST](./ast.md), a [Macro](./macros.md) rewrites nodes, and the Printer converts each schema node into code for one output target. `@kubb/plugin-ts` prints TypeScript type strings, `@kubb/plugin-zod` prints Zod expressions, and `@kubb/plugin-faker` prints Faker expressions. Converting the assembled file into source text is still the job of the Parser, after which Storage writes it to disk, followed by the CLI formatter, linter, and `postGenerate` command.

これら 3 つの Plugin は `printer.nodes` オプションとして、schema 型からハンドラーへの部分マップを公開する。ハンドラーは 1 つの schema 型についての標準出力を置き換えるため、`date` schema を JavaScript の `Date` オブジェクトとして印字したり、Plugin をフォークせずに全ての Zod object へ `.openapi(...)` を追加したりできる。

## 形

マップは schema の判別用 `type`（`'string'`・`'integer'`・`'date'`・`'enum'`・`'object'` 等）をキーにする。置き換えたいハンドラーだけを渡せば、残りは標準搭載のハンドラーが埋める。

```typescript
type PrinterNodes = Partial<{
  [K in SchemaType]: (this: Context, node: SchemaNodeByType[K], ctx?: Context) => Output | null
}>
```

Handlers receive the context both as `this` and as the second argument. In an arrow function, read the second argument and assert it with `!` because its type is optional: `(node, ctx) => ctx!.base(node)`. `this.transform(node)` recurses into nested schema nodes through the full handler map, including overrides. `this.base(node)` runs the standard handler that was overridden, so you can wrap it without rebuilding the output. `this.options` reads the resolved Printer options, such as `arrayType` of `@kubb/plugin-ts`.

## TypeScript の型

`@kubb/plugin-ts` は型文字列を印字するため、ハンドラーは TypeScript の型を文字列で返す。この例は `date` schema を `string` の代わりに JavaScript の `Date` オブジェクトとして印字する。

```typescript
import { pluginTs } from '@kubb/plugin-ts'

pluginTs({
  printer: {
    nodes: {
      date() {
        return 'Date'
      },
    },
  },
})
```

ハンドラー内では `this.transform(node)` がネストした schema の印字済みの型を文字列で返す。その結果を `ts.factory` に渡していたハンドラーは動かなくなるため、型を文字列として組み立てる。`typescript` 5 / 6 や `@typescript/typescript6` のコンパイラノードを返すハンドラーは引き続き動くが、その形式は非推奨で次のメジャーで削除される。

## Zod schema

`@kubb/plugin-zod` は式文字列を印字するため、ハンドラーは Zod のコードを文字列で返す。`mini: true` を指定すると同じ上書きが Zod Mini Printer を対象にする。

```typescript
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({
  printer: {
    nodes: {
      date() {
        return 'z.iso.date()'
      },
    },
  },
})
```

`this.base` を使うと標準出力を保ったまま装飾できる。この例は全ての object schema に `.openapi(...)` を追加し、ネストしたノードは通常のハンドラーで印字され続ける。

```typescript
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({
  printer: {
    nodes: {
      object(node) {
        return `${this.base(node)}.openapi(${JSON.stringify({ description: node.description })})`
      },
    },
  },
})
```

Zod のハンドラーは `this.options.direction` も読める。レスポンス schema の印字中は `'decode'`、リクエストボディとパラメーターの印字中は `'encode'`。方向ごとに異なる式を返すと、Plugin はそのノードを双方向変換として扱い、リクエストボディが解決する `${name}InputSchema` バリアントも出力する。handlers オブジェクトは `@kubb/plugin-zod` の `PrinterZodNodes` で型付けする（inline の `printer.nodes` 型は `direction` を持たない Zod Mini も含むため）。詳細は plugin-zod の guides/customization「Encode a custom type on requests」。

## Faker モック

`@kubb/plugin-faker` も文字列を印字し、schema ノードごとに 1 つの Faker 式を出力する。この例は仕様が integer を宣言する箇所で float を生成する。

```typescript
import { pluginFaker } from '@kubb/plugin-faker'

pluginFaker({
  printer: {
    nodes: {
      integer() {
        return 'faker.number.float()'
      },
    },
  },
})
```

## Printer の上書きか Macro か

Macro はノードそのものを、印字される前に書き換える。Macro と `plugin-ts` で `integer` schema を `string` に retype すれば、`plugin-ts`・`plugin-zod`・`plugin-faker` はすべて書き換えられたノードを印字するため追従する。Printer の上書きは 1 つの Plugin がそのノード型に対して出力するものだけを変更し、ノード自体や他の Plugin の出力には影響しない。

出力を別の schema ノードとして表現できない場合は Printer の上書きを選ぶ。どの schema ノードも `Date` としては印字されず、`.openapi(...)` 呼び出しも持たないため、Macro ではどちらも生成できない。印字されるコード自体は問題なく、その名前やファイル位置だけを変えたい場合は [Resolver](./resolver-customization.md) を選ぶ。

両者は組み合わせられる。同一 Plugin の `macros` オプションが先にノードを書き換え、その後 Printer が（上書きを含めて）結果を印字する。

## Notes

- Source: https://kubb.dev/docs/5.x/how-to/customize#printers (docs/5.x/how-to/customize.md of kubb@5.40.0, retrieved 2026-12-10). Printer handler context and signatures are in the AST reference ([ast.md](../kit/ast.md), "Printer handlers and context")
- Removed upstream (5.40): the standalone `docs/5.x/how-to/printers` page is gone; its content is now the "Printers" section of the single [Customize generated code](./customize.md) page (`how-to/customize`). The 5.40 section keeps the three plugin examples (`plugin-ts` `date`, `plugin-zod` `date` and `object` with `this.base`, `plugin-faker` `integer`), a table of what each plugin's handler returns (a TypeScript type, a Zod expression or Zod Mini with `mini: true`, a Faker expression), the "TypeScript handlers" and "Zod encode and decode" notes, and drops the long intro, the "Printer override or macro" comparison, and the `PrinterNodes` shape walkthrough kept here from the 5.20 page.
- Migration (5.20 → 5.40): printer handlers and the root `print` override get their context as the second argument, so they can be arrow functions (v5.23.2, #4708); `printer.print(node)` and `printer.transform(node)` no longer take options, use `printer.with(options).print(node)` (#4701); `this.transform(node, options)` passes options to one child (v5.23.0, #4686); a plugin registers its printer once with `setPrinter` and templates read it as `ctx.printer` (#4701). In Kubb v6 `ctx.printer` is typed as possibly `undefined`. `TsNode` (compiler nodes passed to `print`) is deprecated in `@kubb/parser-ts` in favor of printed strings (`reference/deprecations.md`)
- Migration (5.11 → 5.20): `@kubb/plugin-ts` printer handlers now return the type as a string (for example `return 'Date'`) instead of a `ts.TypeNode`. Returning compiler nodes is deprecated and needs `typescript` installed (kubb changelog v5.13.0), emits a `DeprecationWarning` since v5.15.2, and is removed in the next major; handlers that pass `this.transform(node)` into `ts.factory` break because it now returns a string (docs diff 5.11 → 5.20)
- Pass overrides through `createPrinter`'s `overrides` field rather than spreading them into `nodes`, otherwise `this.base` cannot find the original handler (AST reference)
- Macro との使い分けは上記「Printer の上書きか Macro か」を参照。命名・パスの変更は [resolver-customization.md](./resolver-customization.md) を使う

## Related

- [customize](./customize.md)
- [macros](./macros.md)
- [ast](./ast.md)
- [resolver-customization](./resolver-customization.md)
