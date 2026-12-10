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

For organizing imports and safe fixes on save, also set `"source.organizeImports.biome": "explicit"` (`guides/editors.md`).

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
# Report code that enabled actions would change (fails if any)
biome check

# Apply the actions
biome check --write

# Apply assist only (formatting and lint disabled)
biome check --write --formatter-enabled=false --linter-enabled=false

# 診断エラーを抑制
biome check --enforce-assist=false
```

`check` は既定でアシストを enforce する。`--enforce-assist=false` では未適用アクションがあっても診断エラーを出さない。

### Organizing imports (`organizeImports`)

The most common action, enabled by default. It sorts imports / exports by source "distance" (URLs, then packages, then relative paths), merges imports from the same module, and sorts the names inside each import. It does not move imports ahead of other code (imports separated by another statement, or by a comment plus a blank line, are sorted separately; a blank line alone does not split them). To customize the order, see the `organizeImports` options in `javascript-actions.md`.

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

Assist is enabled by default. Some actions (such as `organizeImports`) are enabled by default. Toggle actions with `"on"` / `"off"`. Actions with options take the form `{ "level": "on", "options": { "sortOrder": "lexicographic" } }` (example for `useSortedKeys`).

Per-file toggling uses `overrides` (for example, `organizeImports` set to `"off"` only for `src/polyfills.ts`). To exclude some files, use `assist.includes` (for example, `["**", "!**/generated/**"]`; the formatter and linter still process them; to exclude from all tools, use `files.includes`). To disable it entirely, use `assist.enabled: false` (the formatter and linter keep working).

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

For suppressing assist actions, see `analyzer/suppressions.md`. Example: `// biome-ignore assist/source/useSortedKeys: keys follow the visual order`.

## Migrating from other tools

Actions replace the sorting rules of other tools (ESLint's `sort-imports` / `sort-keys`, and the import-order rules of `eslint-plugin-import` / `eslint-plugin-perfectionist`). See each `*-sources.md` for the mapping. When switching, turn off the original tool's rules so the two tools do not reorder the same code differently.

## グループ

- **source**: 保存時に安全に適用可能なアクション

## Notes

- The official `/assist` moved to `/guides/assist`
- Source: https://biomejs.dev/guides/assist/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
