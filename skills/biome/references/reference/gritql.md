# GritQL

## 概要

GritQL はソースコード内の構造的検索を実行するクエリ言語。空白やクォートの違いは無視し、構文構造のマッチングに焦点を当てる。

## サポート言語

- JavaScript/TypeScript: `language js`（オプション: `typescript`, `jsx`）
- CSS: `language css`
- JSON: `language json`

## パターンの基本

バッククォートでコードスニペットを囲む:

```gritql
`console.log('Hello, world!')`
```

フォーマット詳細は無視。クォートやスペースの違いもマッチ。

## 変数

`$` で始まる識別子:

```gritql
`console.log($message)`
`console.$method($message)`
```

同じ変数名の複数使用で一貫性チェック:
```gritql
`$fn && $fn()`
```

## 条件文

`where` と `<:` マッチ演算子:

```gritql
`console.$method($message)` where {
    $method <: or { `log`, `info`, `warn`, `error` }
}
```

## 構文ノードマッチング

Biome 内部ノード（PascalCase）を直接マッチ:

```gritql
JsIfStatement() as $stmt where {
  register_diagnostic(...)
}
```

### ノード名の調べ方

[Biome Playground](https://biomejs.dev/playground/) にコードを貼り、出力パネルの **Syntax** タブでノードを展開して名前・子・フィールドを確認する。`NodeName()` は全インスタンスに、`NodeName(field = ...)` は特定の子にマッチする。全ノードとフィールドはリポジトリの `xtask/codegen` の `.ungram` ファイルに列挙されている。`engine biome(1.0)` ディレクティブが Biome の構文木を使うことを、`language` ディレクティブが文法を指定する（省略時は JavaScript）。

### よく使うノード名

| ノード名 | マッチ対象 |
| --- | --- |
| `JsIfStatement` | `if (...) { ... }` |
| `JsConditionalExpression` | `a ? b : c` |
| `JsForStatement` / `JsForOfStatement` | `for (...; ...; ...)` / `for (... of ...)` |
| `JsCallExpression` / `JsNewExpression` | `fn()`, `obj.method()` / `new Foo()` |
| `JsArrowFunctionExpression` / `JsFunctionDeclaration` | アロー関数 / 関数宣言 |
| `JsCatchClause` / `JsBlockStatement` | `catch (e) { ... }` / `{ ... }` |
| `JsFormalParameter` / `JsParameters` | 引数 1 つ / 引数リスト |
| `JsVariableDeclaration` | `const x = 1` |
| `TsAnyType` / `TsTypeAlias` / `TsInterfaceDeclaration` | `: any` / `type Foo = ...` / `interface Foo { ... }` |
| `JsxElement` / `JsxSelfClosingElement` / `JsxAttribute` | `<div>...</div>` / `<img />` / `className="test"` |
| `CssDeclarationWithSemicolon` / `CssComplexSelector` | CSS の `property: value;` / `div > .class` |

## ソース範囲のマッチ

`range()` パターンで構文ノードをソース上の位置で絞り込む。引数はいずれも省略可能な名前付き引数 `start_line` / `start_column` / `end_line` / `end_column`（`start_column` は `start_line` が、`end_column` は `end_line` が必要。符号なし整数リテラル 0〜4294967295）。行・列は 1 始まりで、列は Unicode スカラー値単位（タブも 1 列）。ノード全体が範囲に収まる必要がある。

```gritql
call_expression() as $call where {
    $call <: range(start_line=2, start_column=3, end_line=2, end_column=11)
}
```

`range()` は検索・プラグインパターン（rewrite 付きを含む）の条件として使える。既存の構文マッチを絞り込むだけで、任意のソース行の抽出やコメント単独のマッチはできない。

## JSON パターン

```gritql
language json
`"foo": $value`
```

JSON では TreeSitter 互換のノード別名も使える: `JsonMember` = `pair`、`JsonObjectValue` = `object`、`JsonArrayValue` = `array`。

## 統合状況

GritQL サポートは開発中。多くの機能は動作するが、バグや未実装機能が存在する可能性あり。

## Notes

- Biome の文法はバージョン間で変わり得るため、ノード名・フィールド名を使うパターンは Biome の更新時に確認する
- 公式ページの題は 2.6.x で「GritQL syntax」に変わり、用途は plugins（`guides/plugins`）と `biome search` と明記されている
- Source: https://biomejs.dev/reference/gritql/ (biomejs/website commit `7e55b3de`, 取得 2026-12-10)
