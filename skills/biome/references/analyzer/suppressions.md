# 抑制（Suppressions）

Source: https://biomejs.dev/guides/suppressions

## 概要

Biome が誤っている、またはルールを破る正当な理由があるとき、抑制コメントで特定のコードを無視させ、理由を残す。ルールをどこでも無効にしたい場合は設定で無効化する（`linter/introduction.md`）。抑制は例外用。抑制エンジンは linter・assist・formatter で共有される。

## 抑制コメントの構文

```
// biome-ignore <category>[/<group>[/<rule>]]: <reason>
```

3 つの要素:

1. `biome-ignore` — 対象範囲を決める（次の行 / ファイル全体 / 範囲）
2. 何を無視するか（例: `lint/suspicious/noDebugger`）
3. 理由（コロンの後。必須）

コメントは各言語の構文で書く（CSS は `/* biome-ignore ... */`、HTML は `<!-- biome-ignore ... -->`）。

## 3つの抑制パターン

### 1. インライン抑制（次行限定）

```javascript
// biome-ignore lint/suspicious/noDebugger: needed to debug the payment flow
debugger;  // 抑制される
debugger;  // 抑制されない
```

### 2. ファイルレベル抑制（`biome-ignore-all`）

ファイル最上部に配置（生成コード向け）。ファイル全体に適用。

```javascript
// biome-ignore-all lint/suspicious/noDebugger: this file is generated
debugger;  // 抑制される
debugger;  // 抑制される
```

最上部以外に配置すると「未使用」と判定される（`suppression/unused` 診断）。

### 3. 範囲抑制（`biome-ignore-start` / `biome-ignore-end`）

```javascript
// biome-ignore-start lint/suspicious/noDoubleEquals: legacy comparison logic
a == b;  // 抑制される
c == d;  // 抑制される
// biome-ignore-end lint/suspicious/noDoubleEquals: legacy comparison logic
e == f;  // 抑制されない
```

各 `start` には対応する `end` が必須。異なるルールの範囲は重ねられる。

## 何を無視するか

カテゴリ（`lint` / `assist` / `syntax` / `format`）に、グループとルール名をスラッシュで区切って足すと具体的になる。なるべく具体的な形を使う。迷ったらルールのドキュメントページまたは診断に表示される diagnostic category をコピーする。

| コメント | 無視する対象 |
| --- | --- |
| `biome-ignore lint: <reason>` | 全 lint ルール |
| `biome-ignore lint/suspicious: <reason>` | `suspicious` グループの全ルール |
| `biome-ignore lint/suspicious/noDebugger: <reason>` | `noDebugger` のみ |
| `biome-ignore assist/source/useSortedKeys: <reason>` | assist アクション `useSortedKeys` のみ |
| `biome-ignore format: <reason>` | フォーマッタ |
| `biome-ignore syntax: <reason>` | 構文診断 |
| `biome-ignore lint/plugin: <reason>` | 全プラグイン |
| `biome-ignore lint/plugin/myPlugin: <reason>` | `myPlugin.grit` の GritQL プラグインのみ（名前は `.grit` 拡張子を除いたファイル名） |
| `biome-ignore lint/plugin/myRule: <reason>` | JavaScript プラグインがエクスポートする `myRule` ルールのみ |

プラグイン診断の抑制はトップレベル（`biome-ignore-all`）と範囲（`biome-ignore-start` / `biome-ignore-end`）でも書ける。

```javascript
// biome-ignore lint/plugin/preferObjectSpread: reason
Object.assign({}, foo);

// biome-ignore lint/plugin: reason
Object.assign({}, foo);
```

### ルール値指定

一部のルールは括弧内で値を指定して 1 つの値だけを無視できる（対応はルールのドキュメントページで確認）: `biome-ignore lint/style/useNamingConvention(foo): reason`、`lint/correctness/useExhaustiveDependencies(user)` は `user` 依存のみ無視。

## エディタからの抑制

エディタで Biome の診断を表示すると、クイックフィックスに抑制コメントを挿入するアクションが含まれる（次の行 / ファイル全体）。表示させたくない場合は、次行抑制を `source.suppressRule.inline.biome`、ファイル全体の抑制を `source.suppressRule.topLevel.biome` で off にする。

## 既存の違反をすべて抑制する

既存プロジェクトへの導入や新ルールの有効化で大量の診断が出る場合、現在の違反をすべて抑制して時間をかけて直せる:

```bash
biome lint --suppress --reason="TODO: fix after adopting Biome"
```

各違反の上に理由付きの `biome-ignore` コメントが追加される。新しいコードは通常どおり検査され、理由を検索すれば残りを探せる。

## 未使用の抑制の掃除

抑制コメントが何も隠さなくなった（コードが直された等）場合、Biome は未使用として報告する。コメントを削除する。

## Notes

- 2.6 で公式の `/analyzer/suppressions` は `/guides/suppressions` に移動し、ページ構成が変わった（本ディレクトリ名 `analyzer/` は維持）。「何を無視するか」の表と、エディタ・`--suppress` の節が加わった
- `lint --suppress --reason` は 2.6.10 の CLI に存在する（`reference/cli.md`）
- Source: https://biomejs.dev/guides/suppressions/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
