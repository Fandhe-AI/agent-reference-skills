# JavaScript/TypeScript アクション

## Signature / Usage

Enable them with `assist.actions.source`. From "How to configure" on the official actions page:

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

### source category

| アクション | 推奨 | 説明 |
|-----------|------|------|
| organizeImports | ○ (info) | JS/TS のインポート・エクスポートを自動ソート。組み込みまたはカスタム順序ロジック使用 |
| useSortedAttributes | — | JSX 要素の属性をソート |
| useSortedEnumMembers | — | enum メンバーを自然順でソート（2.5.0 で追加。changelog では TypeScript と GraphQL の enum が対象） |
| useSortedInterfaceMembers | — | interface メンバーをキーでソート |
| useSortedKeys | — | JS オブジェクトのプロパティを自然順でソート |
| noDuplicateClasses | — | 重複する CSS クラスを削除 |

### IDE code action names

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

### Verified on 2.6.10

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, retrieved 2026-12-10). The old URL (`/assist/javascript/actions/`) was merged into the single page `/assist/actions/` on the new site
- The JavaScript section of the 2.6.10 list has 6 entries, `noDuplicateClasses` / `organizeImports` / `useSortedAttributes` / `useSortedEnumMembers` / `useSortedInterfaceMembers` / `useSortedKeys`, matching the table above (only `organizeImports` is recommended). With `biome explain`, confirmed that Fix is safe for all of them, the default severity is information, and `organizeImports` is available since 1.0.0
- `useSortedProperties` is an action for CSS and is not in the JavaScript section ([css-actions.md](./css-actions.md))

## Related

- [javascript-sources.md](./javascript-sources.md)
- [css-actions.md](./css-actions.md)
- [graphql-actions.md](./graphql-actions.md)
