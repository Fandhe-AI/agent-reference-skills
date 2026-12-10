# HTML アクション + ソース

## Signature / Usage

Enable HTML actions via `assist.actions.source`. The format follows "How to configure" on the official actions page:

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

### HTML actions

| アクション | 推奨 | 説明 |
|-----------|------|------|
| noDuplicateClasses | — | 重複する CSS クラスを削除 |
| useSortedAttributes | — | HTML 要素の属性をソート（2.5.0 で追加） |

There are no recommended actions (per the official 2.6.10 list).

### Sources

Biome 独自アクションは無し。

| ソース | ESLint プラグインルール | Biome アクション |
|-------|-----------------------|-----------------|
| @html-eslint/eslint-plugin | sort-attrs | useSortedAttributes (inspired) |
| eslint-plugin-astro | sort-attributes | useSortedAttributes (inspired) |
| eslint-plugin-better-tailwindcss | no-duplicate-classes | noDuplicateClasses (inspired) |
| eslint-plugin-svelte | sort-attributes | useSortedAttributes (inspired) |
| eslint-plugin-vue | attributes-order | useSortedAttributes (inspired) |

## Notes

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, retrieved 2026-12-10; source mapping is at `#action-sources`). The old URLs (`/assist/html/actions/` / `/assist/html/sources/`) were merged into the single page `/assist/actions/` on the new site
- The HTML section of the 2.6.10 list has two entries, `noDuplicateClasses` / `useSortedAttributes`, and the source table mapping stays at the five rows above (unchanged). The fix is safe and the default severity is information (checked with `biome explain`)

## Related

- [graphql-actions.md](./graphql-actions.md)
