# JavaScript/TypeScript アクションのソース

## Signature / Usage

対象 Biome 2.6.10。独自アクション（Biome exclusive actions）は JavaScript 向けには無い（公式の独自アクションは CSS の `useSortedProperties` のみ）。アクションは `assist.actions.source` で有効化する:

```json title="biome.json"
{
	"assist": {
		"actions": {
			"source": {
				"organizeImports": "on"
			}
		}
	}
}
```

## Options / Props

### ESLint プラグイン対応

| ESLint プラグインルール | Biome アクション |
|-----------------------|-----------------|
| no-duplicate-imports (eslint) | organizeImports (inspired) |
| sort-imports (eslint) | organizeImports (inspired) |
| sort-keys (eslint) | useSortedKeys (inspired) |
| order (eslint-plugin-import) | organizeImports (inspired) |
| sort-enums (eslint-plugin-perfectionist) | useSortedEnumMembers (inspired) |
| sort-interfaces (eslint-plugin-perfectionist) | useSortedInterfaceMembers (inspired) |
| sort-objects (eslint-plugin-perfectionist) | useSortedKeys (inspired) |
| jsx-sort-props (eslint-plugin-react) | useSortedAttributes |
| interface (eslint-plugin-typescript-sort-keys) | useSortedInterfaceMembers (inspired) |
| string-enum (eslint-plugin-typescript-sort-keys) | useSortedEnumMembers (inspired) |
| no-duplicate-classes (eslint-plugin-better-tailwindcss) | noDuplicateClasses (inspired) |

## Notes

- 一部の Biome ルールは元のルールと比べてオプションを持たない場合がある
- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, 取得 2026-12-10。`#action-sources` の表と照合し、上の 11 行は全て一致（`(inspired)` の有無も一致）)。旧 URL（`/assist/javascript/sources/`）は新サイトでは単一ページ `/assist/actions/` に統合された
- 公式の表にあって JavaScript 向けでない対応: `@eslint/json` `sort-keys` → `useSortedKeys`（JSON）、`@graphql-eslint` `alphabetize`（GraphQL）、Sherif / eslint-plugin-package-json / `sort-package-json`（`useSortedPackageJson`）、`@html-eslint` / Vue / Svelte / Astro のソート系（HTML の `useSortedAttributes`）。各言語のページを参照

## Related

- [javascript-actions.md](./javascript-actions.md)
- [json-actions.md](./json-actions.md)
- [html-actions.md](./html-actions.md)
- [graphql-actions.md](./graphql-actions.md)
