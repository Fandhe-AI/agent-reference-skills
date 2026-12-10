# CSS アクション + ソース

## Signature / Usage

CSS actions are enabled in `assist.actions.source`. From "How to configure" on the official actions page:

```json title="biome.json"
{
	"assist": {
		"actions": {
			"source": {
				"useSortedProperties": "on"
			}
		}
	}
}
```

## Options / Props

### Action list

| アクション | 推奨 | 説明 |
|-----------|------|------|
| useSortedProperties | — | CSS プロパティとネストされたルールの順序を強制 |

### IDE code action names

`source.action.useSortedProperties.biome`

### Sources

- Biome-exclusive action: `useSortedProperties` (the only action listed under "Biome exclusive actions" on the official page; there is no mapping from other tools' actions)

## Notes

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, retrieved 2026-12-10; source mapping is at `#action-sources`). The old URLs (`/assist/css/actions/` / `/assist/css/sources/`) were merged into the single page `/assist/actions/` on the new site
- The CSS section of the 2.6.10 list contains only `useSortedProperties` (Fix: safe, default severity: information, available since 2.0.0; confirmed with `biome explain useSortedProperties`)

## Related

- [javascript-actions.md](./javascript-actions.md)
- [html-actions.md](./html-actions.md)
