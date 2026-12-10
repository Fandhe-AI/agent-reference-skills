# JSON アクション + ソース

## Signature / Usage

JSON のアクションは `assist.actions.source` で有効化する。公式アクションページの "How to configure" から:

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

### アクション一覧

| アクション | 推奨 | 説明 |
|-----------|------|------|
| useSortedKeys | — | JSON オブジェクトのキーを自然順でソート |
| useSortedPackageJson | — | package.json のフィールドを確立された慣習に従って整理（2.5.0 で追加） |

### IDE コードアクション名

| アクション | コードアクション |
|-----------|----------------|
| useSortedKeys | `source.action.useSortedKeys.biome` |
| useSortedPackageJson | `source.action.useSortedPackageJson.biome` |

### ソース

Biome 独自アクションは無し。

| ソース | ルール | Biome アクション |
|-------|-------|-----------------|
| @eslint/json | sort-keys | useSortedKeys |
| Sherif | unordered-dependencies | useSortedPackageJson (inspired) |
| eslint-plugin-package-json | sort-collections | useSortedPackageJson (inspired) |
| eslint-plugin-package-json-dependencies | alphabetically-sorted-dependencies | useSortedPackageJson (inspired) |
| sort-package-json | sort-package-json | useSortedPackageJson |

## Notes

- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, 取得 2026-12-10。ソース対応は `#action-sources`)。旧 URL（`/assist/json/actions/` / `/assist/json/sources/`）は新サイトでは単一ページ `/assist/actions/` に統合された
- 2.6.10 の一覧の JSON 節は `useSortedKeys` / `useSortedPackageJson` の 2 件で、ソース表の対応も上記 5 行のまま（変更なし）。Fix は safe、既定 severity は information（`biome explain` で確認）

## Related

- [javascript-actions.md](./javascript-actions.md)
- [javascript-sources.md](./javascript-sources.md)
