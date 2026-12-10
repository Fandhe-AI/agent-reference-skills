# Markdown ルールのソース

## Signature / Usage

Biome ルールと他ツールのルールの対応表。ルールは `biome.json` の `linter.rules` で有効化する。以下は公式ルールページの "How to configure" から:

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

### Biome 独自ルール

- noEmptySource

### @eslint/markdown 対応

| @eslint/markdown ルール | Biome ルール |
|---|---|
| no-multiple-h1 | useSingleTopLevelHeading (inspired) |

### ESLint 対応

| ESLint ルール | Biome ルール |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### markdownlint 対応

| markdownlint ルール | Biome ルール |
|---|---|
| fenced-code-language | useFencedCodeLanguage |
| first-line-heading | useTopLevelHeading |
| heading-increment | useConsistentHeadingLevel |
| single-title | useSingleTopLevelHeading (inspired) |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/markdown/sources/`）は新サイトで `/linter/rules/#markdown` 系にリダイレクトされる。2.6 の公式ページは全言語共通の 1 表で、本ページは各ルールページ（`rules/<kebab>/markdown.mdx`）の "Sources" 行から Markdown 向けのものだけを抜き出した
- 対象 Biome 2.6.10。対応行 6 件（@eslint/markdown 1, ESLint 1, markdownlint 4）、独自ルール 1 件
- 一部の Biome ルールは元のルールと比べてオプションが少ない。`(inspired)` は元ルールから着想を得たもので挙動が完全一致しない（ルールページの "Inspired from"）。無印は "Same as"
- 2.5.15 時点の旧ページとの差分（追加）: @eslint/markdown `no-multiple-h1` → `useSingleTopLevelHeading`; ESLint `unicode-bom` → `useConsistentUnicodeBom`

## Related

- [markdown-rules.md](./markdown-rules.md)
- [javascript-sources.md](./javascript-sources.md)
