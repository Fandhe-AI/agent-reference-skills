# JavaScript/TypeScript アクションのソース

## Signature / Usage

Targets Biome 2.6.10. There are no Biome exclusive actions for JavaScript (the only official exclusive action is CSS's `useSortedProperties`). Actions are enabled in `assist.actions.source`:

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

### ESLint plugin mapping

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

- Some Biome rules may have no options compared with the original rules
- Source: https://biomejs.dev/assist/actions/ (biomejs/website commit 7e55b3de, Biome 2.6.10, retrieved 2026-12-10; checked against the `#action-sources` table, and all 11 rows above match (the presence of `(inspired)` also matches)). The old URL (`/assist/javascript/sources/`) was merged into the single page `/assist/actions/` on the new site
- Mappings in the official table that are not for JavaScript: `@eslint/json` `sort-keys` -> `useSortedKeys` (JSON), `@graphql-eslint` `alphabetize` (GraphQL), Sherif / eslint-plugin-package-json / `sort-package-json` (`useSortedPackageJson`), sort-related rules of `@html-eslint` / Vue / Svelte / Astro (HTML's `useSortedAttributes`). See each language's page

## Related

- [javascript-actions.md](./javascript-actions.md)
- [json-actions.md](./json-actions.md)
- [html-actions.md](./html-actions.md)
- [graphql-actions.md](./graphql-actions.md)
