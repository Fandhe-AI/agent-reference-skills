# JavaScript/TypeScript アクション

## Signature / Usage

`assist.actions.source` で有効化する。公式アクションページの "How to configure" から:

```json title="biome.json"
{
	"assist": {
		"actions": {
			"source": {
				"useSortedKeys": "on"
			}
		}
	}
}
```

## Options / Props

### source カテゴリ

| アクション | 推奨 | 説明 |
|-----------|------|------|
| organizeImports | ○ (info) | JS/TS のインポート・エクスポートを自動ソート。組み込みまたはカスタム順序ロジック使用 |
| useSortedAttributes | — | JSX 要素の属性をソート |
| useSortedEnumMembers | — | enum メンバーを自然順でソート（2.5.0 で追加。changelog では TypeScript と GraphQL の enum が対象） |
| useSortedInterfaceMembers | — | interface メンバーをキーでソート |
| useSortedKeys | — | JS オブジェクトのプロパティを自然順でソート |
| noDuplicateClasses | — | 重複する CSS クラスを削除 |

### IDE コードアクション名

| アクション | コードアクション |
|-----------|----------------|
| organizeImports | `source.organizeImports.biome` |
| useSortedKeys | `source.action.useSortedKeys.biome` |
| useSortedAttributes | `source.action.useSortedAttributes.biome` |
| useSortedEnumMembers | `source.action.useSortedEnumMembers.biome` |
| useSortedInterfaceMembers | `source.action.useSortedInterfaceMembers.biome` |
| noDuplicateClasses | `source.action.noDuplicateClasses.biome` |

## Notes

- `organizeImports` の 2.5.0 での追加: `:STYLE:` グループマッチャー（スタイル import に一致）、`sortBareImports` オプション（`false` で bare import を他の import 内でソート）、`ImportMatcher` の `kind` フィールド（`bare` と否定 `!bare`）。例: `{ "kind": "bare", "source": "**/*.css" }`

```json
{
  "assist": {
    "actions": {
      "source": {
        "organizeImports": {
          "level": "on",
          "options": {
            "sortBareImports": true,
            "groups": [{ "kind": "!bare" }, ":BLANK_LINE:", { "kind": "bare" }]
          }
        }
      }
    }
  }
}
```

### 2.6.10 での確認

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, 取得 2026-12-10)。旧 URL（`/assist/javascript/actions/`）は新サイトでは単一ページ `/assist/actions/` に統合された
- 2.6.10 の一覧の JavaScript 節は `noDuplicateClasses` / `organizeImports` / `useSortedAttributes` / `useSortedEnumMembers` / `useSortedInterfaceMembers` / `useSortedKeys` の 6 件で、上の表と一致（推奨は `organizeImports` のみ）。`biome explain` で Fix は全て safe、既定 severity は information、`organizeImports` は available since 1.0.0 を確認
- `useSortedProperties` は CSS 向けのアクションで JavaScript 節には無い（[css-actions.md](./css-actions.md)）

## Related

- [javascript-sources.md](./javascript-sources.md)
- [css-actions.md](./css-actions.md)
- [graphql-actions.md](./graphql-actions.md)
