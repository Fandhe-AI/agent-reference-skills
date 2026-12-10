# JSON アクション + ソース

## Signature / Usage

JSON actions are enabled in `assist.actions.source`. From "How to configure" on the official actions page:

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

### Action list

| アクション | 推奨 | 説明 |
|-----------|------|------|
| useSortedKeys | — | JSON オブジェクトのキーを自然順でソート |
| useSortedPackageJson | — | package.json のフィールドを確立された慣習に従って整理（2.5.0 で追加） |

### IDE code action names

| アクション | コードアクション |
|-----------|----------------|
| useSortedKeys | `source.action.useSortedKeys.biome` |
| useSortedPackageJson | `source.action.useSortedPackageJson.biome` |

### Sources

Biome 独自アクションは無し。

| ソース | ルール | Biome アクション |
|-------|-------|-----------------|
| @eslint/json | sort-keys | useSortedKeys |
| Sherif | unordered-dependencies | useSortedPackageJson (inspired) |
| eslint-plugin-package-json | sort-collections | useSortedPackageJson (inspired) |
| eslint-plugin-package-json-dependencies | alphabetically-sorted-dependencies | useSortedPackageJson (inspired) |
| sort-package-json | sort-package-json | useSortedPackageJson |

## Notes

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, retrieved 2026-12-10; source mappings at `#action-sources`). The old URLs (`/assist/json/actions/` / `/assist/json/sources/`) were merged into the single page `/assist/actions/` on the new site
- The JSON section of the 2.6.10 list has 2 actions, `useSortedKeys` / `useSortedPackageJson`, and the source mappings remain the 5 rows above (unchanged). Fix is safe and the default severity is information (confirmed with `biome explain`)

## Related

- [javascript-actions.md](./javascript-actions.md)
- [javascript-sources.md](./javascript-sources.md)
