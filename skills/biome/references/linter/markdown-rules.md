# Markdown rules

## Signature / Usage

Enable a rule under `linter.rules.<group>.<rule>` in `biome.json`. From "How to configure" on the official rule pages:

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

### nursery

| Rule | Recommended | Description |
|------|-------------|-------------|
| useConsistentHeadingLevel | — | Enforce that all heading levels are consistent and ordered. |
| useConsistentUnicodeBom | — | Require or disallow a Unicode byte order mark at the beginning of a file. |
| useFencedCodeLanguage | — | Enforce that fenced code blocks specify a code tag (language). |
| useSingleTopLevelHeading | — | Enforce that a Markdown document has a single top-level heading. |
| useTopLevelHeading | — | Require Markdown documents to start with a top-level heading. |

### suspicious

| Rule | Recommended | Description |
|------|-------------|-------------|
| noEmptySource | — | Disallow empty sources. |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit b83164e00b, retrieved 2026-12-23)
- Targets Biome 2.6.12. The Markdown section lists 6 rules: nursery 5 and suspicious 1 (6 per-rule pages `rules/*/markdown.mdx`). None is recommended.
- The 2.5.15 list (`/linter/markdown/rules/`) had 4 nursery rules; `useConsistentUnicodeBom` (nursery) and `noEmptySource` (suspicious) were added in 2.6. The old URL redirects to `/linter/rules/#markdown` on the new site.
- The configuration schema has `markdown.linter.enabled`. With Biome 2.6.12, a minimal `biome.json` enabling only `useTopLevelHeading` / `useFencedCodeLanguage` under `linter.rules.nursery` made `biome lint` report both on `.md` files (measured; the default value itself is not confirmed in the official docs).
- The schema has `markdown.analyzeEmbeds` (default `false`) to lint code blocks and frontmatter inside Markdown with each language's rules; details are not confirmed in the official docs.
- Mapping to other tools (`@eslint/markdown` / markdownlint): [markdown-sources.md](./markdown-sources.md)

## Related

- [markdown-sources.md](./markdown-sources.md)
- [javascript-rules.md](./javascript-rules.md)
