# @kubb/parser-ts

Kubb の AST（`FileNode`）を TypeScript ソースコードに変換するパーサー。全プラグインが実際の `.ts` / `.tsx` / `.js` / `.jsx` ファイルを書き出すための出力層。

## インストール

`kubb` に同梱され、`kubb/config` の `defineConfig` が `parserTs` / `parserTsx` / `parserMd` を既定で登録するため追加インストールは不要。単体では次のとおり（`@beta` は不要）。

```bash
npm install --save-dev @kubb/parser-ts
pnpm add -D @kubb/parser-ts
bun add -d @kubb/parser-ts
yarn add -D @kubb/parser-ts
```

## Signature / Usage

```typescript
import { defineConfig } from "kubb/config"
import { parserTs, parserTsx } from "@kubb/parser-ts"

export default defineConfig({
  // ...
  parsers: [parserTs(), parserTsx()],
})
```

- `parserTs()` — `.ts` / `.js` ファイルを処理
- `parserTsx()` — `.tsx` / `.jsx` ファイルを処理（同じオプション。`extension` マップは各自で読むため `.tsx` キーも設定する）

`defineConfig` もバンドラー連携も既定で `parserTs` / `parserTsx` / `parserMd` を登録する。`parsers` 配列を独自定義すると既定セットが丸ごと置き換わるため、プラグインが必要とするパーサーをすべて明示する。どのパーサーにも処理されないファイルは、import / export / banner / footer なしのソーステキストのみで書かれる。

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `extension` | `Record<string, string>` | `{ '.ts': '' }` | 相対 `import` / `export` 文の拡張子を書き換える。key が生成ファイルの拡張子、value がそのファイル内の相対指定子に付く拡張子。`''` で拡張子を落とす（key が無い拡張子も落ちる）。パッケージ指定子とディスク上のファイル名は変わらない |

### 使用例

```typescript
parserTs({ extension: { '.ts': '.js' } }) // './api' ではなく './api.js' を出力（ESM で JavaScript にコンパイルする場合）
parserTs({ extension: { '.ts': '.ts' } }) // './api.ts' を出力（Node.js で .ts を直接実行、または rewriteRelativeImportExtensions でコンパイルする場合）
parserTsx({ extension: { '.tsx': '.js' } }) // parserTsx は独自の extension マップを読む
```

## Notes

- import パスの解決、import/export 文の記述、JSDoc の出力、`extension` オプションに基づく拡張子の書き換えを行う
- プラグイン依存を持たないスタンドアロンパーサー。`defineConfig` が既定で登録する
- `extension` は import 文中の相対モジュール指定子の文字列だけを変更する。実際のディスク上のファイル名には影響しない
- 同じ `extension` マップがプラグインが出力にコピーするランタイムテンプレート（`@kubb/plugin-fetch` の `.kubb/` ファイルなど）にも適用される。それらの最上位 `import` / `export … from` 文も同じ規則で書き換えられ、出力全体が 1 つの規約に従う
- Source: https://kubb.dev/extensions/kubb-labs/parser-ts (kubb@5.40.0, packages/parser-ts/docs/{overview,options}.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): The official docs' description of `extension` was tidied up in 5.40, but the option itself (only `extension`) and the default `{ '.ts': '' }` are unchanged. Output per value: `{ '.ts': '' }` → `import './api'` (when resolved by a bundler or `moduleResolution: 'bundler'`), `{ '.ts': '.js' }` → `import './api.js'` (when compiling to ESM JavaScript), `{ '.ts': '.ts' }` → `import './api.ts'` (when running `.ts` directly in Node.js, or compiling with `rewriteRelativeImportExtensions`). The specifier of a file whose extension has no key also loses its extension. Relative specifiers without an extension are left as is. `parserTsx` reads only its own `extension` map
- Migration (5.20 → 5.40): `Parser.inline` became the function form `(files) => InlineResult` (provided by `parserTs`; the `InlineLanguage` object form is deprecated and removed in v6), and `Parser.find` was added (Kubb Studio uses it to link generated code and the spec; provided by `parserTs`). Changes to parser-ts since 5.20: inlining of generated files is faster for large specs (function body analysis went from 5 passes to 1, v5.29.5, #4870), types used multiple times are declared only once and self-referencing types are inlined too (v5.28.0, #4810), and when an inline import collides with a name it gets an alias (`Options as Options2`) (`@kubb/ast`, v5.27.1, #4807). `TsNode` (the compiler node type passed to `print`) is deprecated; pass the printed string instead (`reference/deprecations.md`)
- Migration (5.11 → 5.20): the 5.20 docs no longer say that `print` uses the official TypeScript printer, and bundler integrations now register `parserMd` as well (docs diff 5.11 → 5.20). Kubb dropped the TypeScript compiler dependency in 5.13.0: printing compiler nodes is deprecated and needs `typescript` installed (changelog v5.13.0)

## Related

- [@kubb/parser-md](./parser-md.md)
