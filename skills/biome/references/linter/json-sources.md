# JSON ルールのソース

## Signature / Usage

Mapping between Biome rules and rules of other tools. Rules are enabled with `linter.rules` in `biome.json`. The following is from "How to configure" on the official rule page:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"nursery": {
				"noJsonUnsafeValues": "error"
			}
		}
	}
}
```

## Options / Props

### Biome's own rules

- noBiomeFirstException
- noQuickfixBiome
- noUntrustedLicenses
- useBiomeIgnoreFolder
- useRequiredScripts

### @e18e/eslint-plugin mappings

| @e18e/eslint-plugin ルール | Biome ルール |
|---|---|
| ban-dependencies | noRestrictedDependencies |

### @eslint/json mappings

| @eslint/json ルール | Biome ルール |
|---|---|
| no-duplicate-keys | noDuplicateObjectKeys |
| no-empty-keys | noEmptyObjectKeys |
| no-unnormalized-keys | useConsistentObjectKeys |
| no-unsafe-values | noJsonUnsafeValues |
| top-level-interop | noTopLevelLiterals |

### ESLint mappings

| ESLint rule | Biome rule |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### eslint-plugin-package-json mappings

| eslint-plugin-package-json rule | Biome rule |
|---|---|
| require-cpu | usePackageJsonCpu |
| require-engines | usePackageJsonEngines |
| unique-dependencies | noDuplicateDependencies |
| valid-cpu | usePackageJsonValidCpu |
| valid-engines | usePackageJsonValidEngines |
| valid-license | usePackageJsonValidLicense |
| valid-os | usePackageJsonValidOs |

### eslint-plugin-package-json-dependencies mappings

| eslint-plugin-package-json-dependencies rule | Biome rule |
|---|---|
| duplicate-dependencies | noDuplicateDependencies |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/json/sources/`) redirects to `/linter/rules/#json` on the new site. The 2.6 official page is a single table shared by all languages; this page extracts only the JSON-related entries from the "Sources" line of each rule page (`rules/<kebab>/json.mdx`)
- Targets Biome 2.6.12. 15 mapping rows (@e18e/eslint-plugin 1, @eslint/json 5, ESLint 1, eslint-plugin-package-json 7, eslint-plugin-package-json-dependencies 1), 5 own rules
- Some Biome rules have fewer options than the original rules. `(inspired)` means inspired by the original rule, with behavior that does not match exactly ("Inspired from" on the rule page). No mark means "Same as"
- Differences from the old page as of 2.5.15 (additions): ESLint `unicode-bom` → `useConsistentUnicodeBom`; eslint-plugin-package-json `require-cpu` → `usePackageJsonCpu`; eslint-plugin-package-json `require-engines` → `usePackageJsonEngines`; eslint-plugin-package-json `valid-cpu` → `usePackageJsonValidCpu`; eslint-plugin-package-json `valid-engines` → `usePackageJsonValidEngines`; eslint-plugin-package-json `valid-license` → `usePackageJsonValidLicense`

## Related

- [json-rules.md](./json-rules.md)
- [javascript-sources.md](./javascript-sources.md)
