# YAML rule sources

## Signature / Usage

Mapping between Biome rules and the rules of other tools. Enable a rule under `linter.rules` in `biome.json`. From "How to configure" on the official rule pages:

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

### Biome-specific rules

- noDuplicateMapKeys

### eslint-plugin-yml

| eslint-plugin-yml rule | Biome rule |
|---|---|
| no-boolean-key | noYamlBooleanKeys |
| no-empty-document | noEmptySource |
| no-empty-key | noYamlEmptyMapKeys |
| no-empty-mapping-value | noYamlEmptyMapValues |
| no-empty-sequence-entry | noYamlEmptySequenceEntries |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, retrieved 2026-12-10). The official 2.6 page is one table for all languages; this page extracts only the YAML entries from the "Sources" line of each rule page (`rules/<kebab>/yaml.mdx`).
- Targets Biome 2.6.10: 5 mapping rows (eslint-plugin-yml 5) and 1 Biome-specific rule.
- Some Biome rules have fewer options than the original. `(inspired)` means the rule is inspired by the original and does not behave identically (the rule page says "Inspired from"); no suffix means "Same as".
- There is no older page to compare against (YAML was added in 2.6).

## Related

- [yaml-rules.md](./yaml-rules.md)
- [javascript-sources.md](./javascript-sources.md)
