# YAML ルール

## Signature / Usage

ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化する。以下は公式ルールページの "How to configure" から:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"nursery": {
				"noYamlBooleanKeys": "error"
			}
		}
	}
}
```

## Options / Props

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| noDuplicateMapKeys | — | YAML マップ内の同名キーを禁止 |
| noYamlBooleanKeys | — | 真偽値をキーにすることを禁止 |
| noYamlEmptyMapKeys | — | YAML マップの空キーを禁止 |
| noYamlEmptyMapValues | — | 値のないキーを禁止 |
| noYamlEmptySequenceEntries | — | YAML リストの空要素を禁止 |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| noEmptySource | — | 空ソースを禁止 |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)
- 対象 Biome 2.6.10。YAML 節の行数: nursery 5 / suspicious 1、合計 6（個別ページ `rules/*/yaml.mdx` も 6 件）。推奨ルールは無い（nursery・`noEmptySource` とも推奨に含まれない）
- YAML のルールは 2.6 で追加された。旧サイト（2.5.15 時点）の `linter/` に YAML 用のルール一覧ページは無く、2.6.10 の一覧で初めて YAML 節が現れる（`noDuplicateMapKeys` のルールページの "available since" は `v2.6.0`）
- 設定スキーマには `yaml.linter.enabled` がある。2.6.10 のバイナリで `linter.rules.nursery.noDuplicateMapKeys` だけを書いた最小構成の `biome lint a.yaml`（同名キー 2 つ）でも報告されることを実測した（既定値そのものは公式未確認）
- 他ツールとの対応（`eslint-plugin-yml`）は [yaml-sources.md](./yaml-sources.md)

## Related

- [yaml-sources.md](./yaml-sources.md)
- [javascript-rules.md](./javascript-rules.md)
