# Assist

## 概要

Biome Assist はコード改善アクションを提供。リンタールールとは異なり、アシストアクションは常にコード修正を提供する。プロパティのソート、式の簡素化、リファクタリングなどを実行。アシストアクション数は公式ページで自動生成される値（言語別の一覧は各 `*-actions.md` 参照）。バグ検出やコーディングスタイルの強制を目的としない。LSP のコードアクション（`codeActionKind`）に近い意味論で、グループに分類される。

## セーフな修正

アシスト修正は一般的に安全に適用できるよう設計。修正がコードを破壊する場合はバグと見なされる。

## IDE での使い方

### VS Code

```json
{
  "editor.codeActionsOnSave": {
    "source.fixAll.biome": "explicit"
  }
}
```

個別アクション:
```json
{
  "editor.codeActionsOnSave": {
    "source.action.useSortedKeys.biome": "explicit"
  }
}
```

保存時の import 整理と safe fix は `"source.organizeImports.biome": "explicit"` も併記する（`guides/editors.md`）。

### Zed

```json
{
  "code_actions_on_format": {
    "source.fixAll.biome": true
  }
}
```

## CLI での実行

```bash
# 有効なアクションが変更するコードを報告（あれば失敗する）
biome check

# アクションを適用
biome check --write

# アシストのみ適用（フォーマット・lint は無効化）
biome check --write --formatter-enabled=false --linter-enabled=false

# 診断エラーを抑制
biome check --enforce-assist=false
```

`check` は既定でアシストを enforce する。`--enforce-assist=false` では未適用アクションがあっても診断エラーを出さない。

### import の整理（`organizeImports`）

最も一般的なアクションで既定で有効。import / export を、ソースの「遠さ」（URL・パッケージから相対パスの順）でソートし、同じモジュールからの import を統合し、各 import 内の名前をソートする。import を他のコードの先へは動かさない（別の文、またはコメント + 空行で区切られた import は別々にソートされ、空行だけでは分割されない）。順序のカスタマイズは `javascript-actions.md` の `organizeImports` のオプション。

```ts
// Before
import { b, a } from "./utils";
import fs from "node:fs";
import { c } from "./utils";
import React from "react";

// After
import fs from "node:fs";
import React from "react";
import { a, b, c } from "./utils";
```

## 設定

```json
{
  "assist": {
    "enabled": true,
    "actions": {
      "source": {
        "useSortedKeys": "on"
      }
    }
  }
}
```

アシストはデフォルトで有効。一部のアクション（`organizeImports` 等）は既定で有効。アクションを `"on"` / `"off"` で切り替える。オプションを持つアクションは `{ "level": "on", "options": { "sortOrder": "lexicographic" } }` の形（`useSortedKeys` の例）。

ファイルごとの切り替えは `overrides`（例: `src/polyfills.ts` だけ `organizeImports` を `"off"`）、一部のファイルを対象外にするには `assist.includes`（例: `["**", "!**/generated/**"]`。フォーマッタ・linter は引き続き処理。全ツールから除外するには `files.includes`）、全体の無効化は `assist.enabled: false`（フォーマッタと linter は動作する）。

### preset

`assist.actions.preset` と `assist.actions.[group].preset` は `"recommended"` | `"all"` | `"none"` を取る（`assist.actions.preset` の既定は `"recommended"`）。

```json
{
  "assist": {
    "actions": {
      "preset": "recommended",
      "source": {
        "preset": "all",
        "useSortedKeys": "off"
      }
    }
  }
}
```

- 優先順位: 個別アクション設定 > グループ preset > `assist.actions.preset`
- `preset` が `"none"` でも、個別アクションを明示的に有効化できる
- `recommended`（boolean）も残るが、同時指定時は `preset` が優先

## 抑制

アシストアクションの抑制は `analyzer/suppressions.md` を参照。例: `// biome-ignore assist/source/useSortedKeys: keys follow the visual order`。

## 他のツールからの移行

アクションは他ツールのソート系ルール（ESLint の `sort-imports` / `sort-keys`、`eslint-plugin-import` / `eslint-plugin-perfectionist` の import 順序ルール）を置き換える。対応は各 `*-sources.md`。切り替え時は元のツール側のルールを off にし、2 つのツールが同じコードを別の順に並べ替えないようにする。

## グループ

- **source**: 保存時に安全に適用可能なアクション

## Notes

- 公式の `/assist` は `/guides/assist` に移動した
- Source: https://biomejs.dev/guides/assist/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
