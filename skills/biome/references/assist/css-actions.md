# CSS アクション + ソース

## Signature / Usage

CSS のアクションは `assist.actions.source` で有効化する。公式アクションページの "How to configure" から:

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

### アクション一覧

| アクション | 推奨 | 説明 |
|-----------|------|------|
| useSortedProperties | — | CSS プロパティとネストされたルールの順序を強制 |

### IDE コードアクション名

`source.action.useSortedProperties.biome`

### ソース

- Biome 独自アクション: `useSortedProperties`（公式の "Biome exclusive actions" に載る唯一のアクション。他ツールからのアクション対応は無い）

## Notes

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, 取得 2026-12-10。ソース対応は `#action-sources`)。旧 URL（`/assist/css/actions/` / `/assist/css/sources/`）は新サイトでは単一ページ `/assist/actions/` に統合された
- 2.6.10 の一覧の CSS 節は `useSortedProperties` のみ（Fix: safe、既定 severity: information、available since 2.0.0。`biome explain useSortedProperties` で確認）

## Related

- [javascript-actions.md](./javascript-actions.md)
- [html-actions.md](./html-actions.md)
