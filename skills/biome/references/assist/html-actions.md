# HTML アクション + ソース

## Signature / Usage

HTML のアクションは `assist.actions.source` で有効化する。公式アクションページの "How to configure" 形式:

```json title="biome.json"
{
	"assist": {
		"actions": {
			"source": {
				"useSortedAttributes": "on"
			}
		}
	}
}
```

## Options / Props

### HTML アクション

| アクション | 推奨 | 説明 |
|-----------|------|------|
| noDuplicateClasses | — | 重複する CSS クラスを削除 |
| useSortedAttributes | — | HTML 要素の属性をソート（2.5.0 で追加） |

推奨アクションは無し（2.6.10 の公式一覧）。

### ソース

Biome 独自アクションは無し。

| ソース | ESLint プラグインルール | Biome アクション |
|-------|-----------------------|-----------------|
| @html-eslint/eslint-plugin | sort-attrs | useSortedAttributes (inspired) |
| eslint-plugin-astro | sort-attributes | useSortedAttributes (inspired) |
| eslint-plugin-better-tailwindcss | no-duplicate-classes | noDuplicateClasses (inspired) |
| eslint-plugin-svelte | sort-attributes | useSortedAttributes (inspired) |
| eslint-plugin-vue | attributes-order | useSortedAttributes (inspired) |

## Notes

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, 取得 2026-12-10。ソース対応は `#action-sources`)。旧 URL（`/assist/html/actions/` / `/assist/html/sources/`）は新サイトでは単一ページ `/assist/actions/` に統合された
- 2.6.10 の一覧の HTML 節は `noDuplicateClasses` / `useSortedAttributes` の 2 件で、ソース表の対応も上記 5 行のまま（変更なし）。Fix は safe、既定 severity は information（`biome explain` で確認）

## Related

- [graphql-actions.md](./graphql-actions.md)
