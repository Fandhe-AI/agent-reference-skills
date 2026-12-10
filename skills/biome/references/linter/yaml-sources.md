# YAML ルールのソース

## Signature / Usage

Biome ルールと他ツールのルールの対応表。ルールは `biome.json` の `linter.rules` で有効化する。以下は公式ルールページの "How to configure" から:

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

### Biome 独自ルール

- noDuplicateMapKeys

### eslint-plugin-yml 対応

| eslint-plugin-yml ルール | Biome ルール |
|---|---|
| no-boolean-key | noYamlBooleanKeys |
| no-empty-document | noEmptySource |
| no-empty-key | noYamlEmptyMapKeys |
| no-empty-mapping-value | noYamlEmptyMapValues |
| no-empty-sequence-entry | noYamlEmptySequenceEntries |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, 取得 2026-12-10)。2.6 の公式ページは全言語共通の 1 表で、本ページは各ルールページ（`rules/<kebab>/yaml.mdx`）の "Sources" 行から YAML 向けのものだけを抜き出した
- 対象 Biome 2.6.10。対応行 5 件（eslint-plugin-yml 5）、独自ルール 1 件
- 一部の Biome ルールは元のルールと比べてオプションが少ない。`(inspired)` は元ルールから着想を得たもので挙動が完全一致しない（ルールページの "Inspired from"）。無印は "Same as"
- 比較対象の旧ページは無い（YAML は 2.6 で追加された言語）

## Related

- [yaml-rules.md](./yaml-rules.md)
- [javascript-sources.md](./javascript-sources.md)
