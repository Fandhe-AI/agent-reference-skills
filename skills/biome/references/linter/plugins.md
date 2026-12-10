# プラグイン

## 概要

組み込みルールで扱えない規約（特定の関数・import の禁止など）を、コミュニティのプラグインまたは自作プラグインで強制する。プラグインは 2 形式:

- **GritQL**: 探したいコードの見た目を書く。コード量が少なく、メモリ使用量が低い。ただしパターンが一致し得ないファイルでも全ファイルで実行され、semantic model やファイルパスは使えない。対象は JavaScript / TypeScript（既定）・CSS・JSON
- **JavaScript**: JavaScript / TypeScript のモジュール。構文木・semantic model・ファイルパスを使える一方、同じルールでも GritQL よりコードが大幅に増える。メモリは制限できず、遅いプラグインは Biome 全体を遅くする。対象は JavaScript / TypeScript とその派生（JSX など）。**Developer Preview** で、パッチリリースでも破壊的変更があり得る

JavaScript プラグインの API は `reference/javascript-plugins.md`、npm パッケージとしての配布は `guides/publish-packages.md`、GritQL の書き方は `reference/gritql.md`、GritQL の実例集は `recipes/gritql-plugins.md` を参照。

## コミュニティプラグイン

GritQL / JavaScript のルールを含む npm パッケージ。インストールして `plugins` で有効化する（手順は `guides/publish-packages.md`）。サードパーティ製で、Biome チームは保守・内容の責任を負わない。一覧への追加は website リポジトリの `src/content/plugins.yaml` への PR。

## GritQL プラグインの作成

`.grit` 拡張子のファイルに GritQL スニペットを書く:

```grit
`$fn($args)` where {
    $fn <: `Object.assign`,
    register_diagnostic(
        span = $fn,
        message = "Prefer object spread instead of `Object.assign()`"
    )
}
```

バッククォート内のパターンは見た目が一致するコードにマッチし、`$fn` / `$args` はその位置の任意のコードを捕捉する。最上位の `plugins` にパスを追加:

```json
{
  "plugins": ["./no-object-assign.grit"]
}
```

`biome lint` / `biome check` で実行され、診断は他のルールと同じ形式で出る。

### register_diagnostic()

| 引数 | 必須 | 説明 |
|------|------|------|
| span | ○ | ハイライトするコード（通常はパターンで捕捉した変数） |
| message | ○ | 表示メッセージ |
| severity | ✕ | `"hint"` / `"info"` / `"warn"` / `"error"`。デフォルト `"error"` |
| fix_kind | ✕ | 修正の安全性（`"safe"` / `"unsafe"`）。`=>` 併用時のみ有効。デフォルト unsafe |

GritQL の[組み込み関数](https://docs.grit.io/language/functions#built-in-functions)も使える。

### 書き換え（fixable code action）

`=>` 演算子でマッチしたコードを書き換える（2.5.0 で JS / CSS / JSON に対し fixable code action 化）:

```grit
`console.log($msg)` as $call where {
    register_diagnostic(
        span = $call,
        message = "Use console.info instead of console.log.",
        severity = "warn",
        fix_kind = "safe"
    ),
    $call => `console.info($msg)`
}
```

- `--write` なしでは提案として表示されるのみ
- `--write` で `fix_kind = "safe"` の書き換えを適用
- `--write --unsafe` で unsafe な書き換えも適用
- `fix_kind` 省略時は unsafe 扱い

### 対象言語の指定

デフォルトは JavaScript / TypeScript。CSS / JSON はファイル先頭で宣言:

```grit
language css;

`$selector { $props }` where {
    $props <: contains `color: $color` as $rule,
    not $selector <: r"\.color-.*",
    register_diagnostic(
        span = $rule,
        message = "Don't set explicit colors. Use `.color-*` classes instead."
    )
}
```

## JavaScript プラグインの作成

`.js` / `.ts` ファイルに lint ルールを export する。TypeScript で書く場合は型を提供する `@biomejs/runtime` をインストールする。

```ts
import { ast, defineRule, registerDiagnostic } from "@biomejs/runtime/plugin";

export const noObjectAssign = defineRule({
  query: ast("JS_CALL_EXPRESSION"),
  run(node) {
    const callee = node.callee;
    if (callee?.text === "Object.assign") {
      registerDiagnostic(callee, "error", "Prefer object spread instead of `Object.assign()`");
    }
  },
});
```

`defineRule()` は、検査する構文ノードを選ぶ `query` と、各ノードで Biome が呼ぶ `run` からルールを作る。構文ノードの名前（`JS_CALL_EXPRESSION` など）は `biome inspect file` かプレイグラウンドの syntax ビューで調べる。`plugins` にパスを追加する:

```json
{
  "plugins": ["./no-object-assign.ts"]
}
```

### 診断の報告

`registerDiagnostic()` の引数は 4 つ:

- ハイライトするノード（トークンまたは trivia の piece を渡せばその部分のみ）
- 重大度（`"information"` / `"warning"` / `"error"` など。GritQL の `"info"` / `"warn"` とは綴りが異なる）
- メッセージ
- 任意の fix

### 修正の提案

`createMutation()` で mutation を作り編集を追加して、メッセージと `kind`（`"safe"` / `"unsafe"`）と共に `registerDiagnostic()` へ渡す:

```ts
import { ast, createMutation, defineRule, registerDiagnostic } from "@biomejs/runtime/plugin";

export const noDebugger = defineRule({
  query: ast("JS_DEBUGGER_STATEMENT"),
  run(node) {
    const mutation = createMutation(node);
    mutation.removeNode(node);
    registerDiagnostic(node, "warning", "Unexpected debugger statement.", {
      mutation,
      message: "Remove the debugger statement.",
      kind: "safe",
    });
  },
});
```

適用方法は GritQL プラグイン・組み込みルールと同じ（`--write` で safe、`--write --unsafe` で unsafe も）。

## 特定ファイルへの制限

デフォルトではプラグインは Biome が lint する全ファイルで実行される。`plugins` の要素はオブジェクト `{ path, includes }` にでき、`includes` はグロブと否定（`!`）を受け付ける（2.5.0 で追加）:

```json
{
  "plugins": [
    {
      "path": "./react-plugin.grit",
      "includes": ["src/components/**"]
    },
    {
      "path": "./ts-only-plugin.grit",
      "includes": ["src/**/*.ts", "!src/**/*.test.ts"]
    }
  ]
}
```

`includes` 設定時は、1 つ以上の肯定パターンに一致し、否定パターンで除外されないファイルでのみ実行。

## 共有設定からのプラグイン読み込み

設定が共有設定を `extends` するとき、共有設定内のプラグインパスは extends する側の設定のディレクトリから解決される。共有設定に同梱したプラグインを読むには `resolutionKind` を `"config"` にする:

```json
{
  "plugins": [
    {
      "path": "./plugins/no-object-assign.grit",
      "resolutionKind": "config"
    }
  ]
}
```

```json
{
  "extends": ["./biome.shared.jsonc"]
}
```

プラグインパスは `biome.shared.jsonc` のディレクトリから解決される。`includes` のグロブは引き続き `biome.json` のディレクトリから解決される。

## 有効なプラグインの確認

`biome inspect plugins` は設定で有効なプラグインと、各プラグインが実行されるファイルを一覧する。GritQL プラグインのルール名も出る（抑制に使う）。`--path` で 1 ファイルに適用されるプラグインだけに絞れる。自作プラグインだけを実行するには `lint --only=plugin` または `check --only=plugin`。

## 診断の抑制

組み込みルールと同様に `lint/plugin` 抑制コメントで抑制できる（`analyzer/suppressions.md` 参照）。特定のプラグインだけ抑制するには名前を足す: GritQL は拡張子 `.grit` を除いたファイル名、JavaScript は export したルール名:

```js
// biome-ignore lint/plugin/no-object-assign: spread syntax is not available in this environment
const options = Object.assign({}, defaults, overrides);
```

`lint/plugin` だけを書くと全プラグインを抑制する。

## Notes

- Source: https://biomejs.dev/guides/plugins/ (biomejs/website commit 7e55b3de, release 2.6.10, fetched 2026-12-10)。旧 URL `/linter/plugins/`（commit 49293f2 / 2.5.15 時点）の後継で、GritQL に加え JavaScript プラグインを扱う
- 2.6.10 で実測: GritQL プラグイン（`range()` を含む）と JavaScript プラグイン（`ast()` / `grit()` クエリ・`createMutation` + `removeNode` の `--write` 適用）が上記どおり動作し、`lint --only=plugin` で自作プラグインのみ実行できる。`biome inspect plugins` は JavaScript プラグインをファイル名のみで列挙し、ルール名は出さない（"Biome doesn't run JavaScript plugins during inspection"）
- 公式ページの JavaScript プラグインのコード例は `@biomejs/runtime/plugin` の 2.6.10 の型定義と照合済み。型定義と食い違う公式例（存在しない kind `JS_DEBUGGER`、値として import できない `JsDebuggerStatement`）は `reference/javascript-plugins.md` の Notes に記載
- `register_diagnostic()` の `severity` は `"info"` / `"warn"`、JavaScript の `registerDiagnostic()` は `"information"` / `"warning"`（`"fatal"` も可）

### 2.6.x での変更

出典: [`@biomejs/biome` CHANGELOG（タグ 2.6.7 pin）](https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.7/packages/%40biomejs/biome/CHANGELOG.md)。各項目は CHANGELOG 本文と照合済み。節見出しと PR は項目ごとに記載。2.6.10 の `@biomejs/runtime` の型定義には `semantic` の export が無く、`grit` / `ast` の `{ semantic: true }` 形式のみであることを確認した。

- 2.6.2（Minor Changes）: オブジェクト形式のプラグインエントリに `resolutionKind` オプション（`"config"` / `"project"`、省略時 `project`）が追加された（[#10711](https://github.com/biomejs/biome/pull/10711)）。Grit `range()` パターンで構文ノードを `start_line` / `start_column` / `end_line` / `end_column` の範囲で絞り込める（[#11713](https://github.com/biomejs/biome/pull/11713)）。名前付き Grit ルール・ルールプリセット・設定をマニフェスト付きパッケージ経由で配布できる（[#11408](https://github.com/biomejs/biome/pull/11408)、`guides/publish-packages.md`）。`biome inspect plugins` で解決済みルールをプラグイン別に一覧できる（[#11634](https://github.com/biomejs/biome/pull/11634)）
- 2.6.2: プラグイン `includes` のグロブは、設定ファイルのあるディレクトリからの相対パスで照合される（`files.includes` / `overrides[].includes` と同じ。[#12264](https://github.com/biomejs/biome/pull/12264)）
- 2.6.7（Patch Changes）: JavaScript プラグインに `grit()` クエリが追加された（[#12952](https://github.com/biomejs/biome/pull/12952)）。構文 kind を `ast()` で列挙する代わりに GritQL パターンで `run()` に渡すノードを選べ、Grit クエリのプラグインも semantic model を要求できる
- 2.6.7（破壊的）: JavaScript プラグイン API の `semantic()` クエリ関数が削除された（[#13066](https://github.com/biomejs/biome/pull/13066)）。semantic model が必要なルールは `ast()` に `{ semantic: true }` を渡す（`grit()` も同じオプションを受け付ける）。`semantic()` を使う既存プラグインは書き換えが必要

## Related

- [JavaScript plugin API](../reference/javascript-plugins.md)
- [Publish packages](../guides/publish-packages.md)
- [GritQL reference](../reference/gritql.md)
- [GritQL plugin recipes](../recipes/gritql-plugins.md)
