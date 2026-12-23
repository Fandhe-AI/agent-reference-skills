# Markdown rule sources

## Signature / Usage

Mapping between Biome rules and the rules of other tools. Enable a rule under `linter.rules` in `biome.json`. From "How to configure" on the official rule pages:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"nursery": {
				"useTopLevelHeading": "error"
			}
		}
	}
}
```

## Options / Props

### Biome-specific rules

- noEmptySource

### @eslint/markdown

| @eslint/markdown rule | Biome rule |
|---|---|
| no-multiple-h1 | useSingleTopLevelHeading (inspired) |

### ESLint

| ESLint rule | Biome rule |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### markdownlint

| markdownlint rule | Biome rule |
|---|---|
| fenced-code-language | useFencedCodeLanguage |
| first-line-heading | useTopLevelHeading |
| heading-increment | useConsistentHeadingLevel |
| single-title | useSingleTopLevelHeading (inspired) |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/markdown/sources/`) redirects to `/linter/rules/#markdown` on the new site. The official 2.6 page is one table for all languages; this page extracts only the Markdown entries from the "Sources" line of each rule page (`rules/<kebab>/markdown.mdx`).
- Targets Biome 2.6.12: 6 mapping rows (@eslint/markdown 1, ESLint 1, markdownlint 4) and 1 Biome-specific rule.
- Some Biome rules have fewer options than the original. `(inspired)` means the rule is inspired by the original and does not behave identically (the rule page says "Inspired from"); no suffix means "Same as".
- Additions since the 2.5.15 page: @eslint/markdown `no-multiple-h1` to `useSingleTopLevelHeading`; ESLint `unicode-bom` to `useConsistentUnicodeBom`.

## Related

- [markdown-rules.md](./markdown-rules.md)
- [javascript-sources.md](./javascript-sources.md)
