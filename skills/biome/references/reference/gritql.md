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

### How to find node names

Paste code into the [Biome Playground](https://biomejs.dev/playground/) and expand nodes in the **Syntax** tab of the output panel to check names, children, and fields. `NodeName()` matches every instance, and `NodeName(field = ...)` matches a specific child. All nodes and fields are listed in the `.ungram` files under `xtask/codegen` in the repository. The `engine biome(1.0)` directive makes the pattern use Biome's syntax tree, and the `language` directive specifies the grammar (JavaScript when omitted).

### Commonly used node names

| Node name | Matches |
| --- | --- |
| `JsIfStatement` | `if (...) { ... }` |
| `JsConditionalExpression` | `a ? b : c` |
| `JsForStatement` / `JsForOfStatement` | `for (...; ...; ...)` / `for (... of ...)` |
| `JsCallExpression` / `JsNewExpression` | `fn()`, `obj.method()` / `new Foo()` |
| `JsArrowFunctionExpression` / `JsFunctionDeclaration` | Arrow function / function declaration |
| `JsCatchClause` / `JsBlockStatement` | `catch (e) { ... }` / `{ ... }` |
| `JsFormalParameter` / `JsParameters` | A single parameter / parameter list |
| `JsVariableDeclaration` | `const x = 1` |
| `TsAnyType` / `TsTypeAlias` / `TsInterfaceDeclaration` | `: any` / `type Foo = ...` / `interface Foo { ... }` |
| `JsxElement` / `JsxSelfClosingElement` / `JsxAttribute` | `<div>...</div>` / `<img />` / `className="test"` |
| `CssDeclarationWithSemicolon` / `CssComplexSelector` | CSS `property: value;` / `div > .class` |

## Matching source ranges

The `range()` pattern narrows syntax nodes by their position in the source. All arguments are optional named arguments `start_line` / `start_column` / `end_line` / `end_column` (`start_column` requires `start_line`, and `end_column` requires `end_line`; unsigned integer literals 0 to 4294967295). Lines and columns are 1-based, and columns count Unicode scalar values (a tab is 1 column). The whole node must fit within the range.

```gritql
call_expression() as $call where {
    $call <: range(start_line=2, start_column=3, end_line=2, end_column=11)
}
```

`range()` can be used as a condition in search and plugin patterns (including those with a rewrite). It only narrows existing syntax matches; it cannot extract arbitrary source lines or match a comment alone.

## JSON パターン

```gritql
language json
`"foo": $value`
```

In JSON, TreeSitter-compatible node aliases can also be used: `JsonMember` = `pair`, `JsonObjectValue` = `object`, `JsonArrayValue` = `array`.

## 統合状況

GritQL サポートは開発中。多くの機能は動作するが、バグや未実装機能が存在する可能性あり。

## Notes

- Biome's grammar may change between versions, so recheck patterns that use node names or field names when updating Biome
- The title of the official page changed to "GritQL syntax" in 2.6.x, and it now states that the uses are plugins (`guides/plugins`) and `biome search`
- Source: https://biomejs.dev/reference/gritql/ (biomejs/website commit `7e55b3de`, retrieved 2026-12-10)
