# JSON ルールのソース

## Signature / Usage

Biome ルールと他ツールのルールの対応表。ルールは `biome.json` の `linter.rules` で有効化する。以下は公式ルールページの "How to configure" から:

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

### Biome 独自ルール

- noBiomeFirstException
- noQuickfixBiome
- noUntrustedLicenses
- useBiomeIgnoreFolder
- useRequiredScripts

### @e18e/eslint-plugin 対応

| @e18e/eslint-plugin ルール | Biome ルール |
|---|---|
| ban-dependencies | noRestrictedDependencies |

### @eslint/json 対応

| @eslint/json ルール | Biome ルール |
|---|---|
| no-duplicate-keys | noDuplicateObjectKeys |
| no-empty-keys | noEmptyObjectKeys |
| no-unnormalized-keys | useConsistentObjectKeys |
| no-unsafe-values | noJsonUnsafeValues |
| top-level-interop | noTopLevelLiterals |

### ESLint 対応

| ESLint ルール | Biome ルール |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### eslint-plugin-package-json 対応

| eslint-plugin-package-json ルール | Biome ルール |
|---|---|
| require-cpu | usePackageJsonCpu |
| require-engines | usePackageJsonEngines |
| unique-dependencies | noDuplicateDependencies |
| valid-cpu | usePackageJsonValidCpu |
| valid-engines | usePackageJsonValidEngines |
| valid-license | usePackageJsonValidLicense |

### eslint-plugin-package-json-dependencies 対応

| eslint-plugin-package-json-dependencies ルール | Biome ルール |
|---|---|
| duplicate-dependencies | noDuplicateDependencies |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/json/sources/`）は新サイトで `/linter/rules/#json` 系にリダイレクトされる。2.6 の公式ページは全言語共通の 1 表で、本ページは各ルールページ（`rules/<kebab>/json.mdx`）の "Sources" 行から JSON 向けのものだけを抜き出した
- 対象 Biome 2.6.10。対応行 14 件（@e18e/eslint-plugin 1, @eslint/json 5, ESLint 1, eslint-plugin-package-json 6, eslint-plugin-package-json-dependencies 1）、独自ルール 5 件
- 一部の Biome ルールは元のルールと比べてオプションが少ない。`(inspired)` は元ルールから着想を得たもので挙動が完全一致しない（ルールページの "Inspired from"）。無印は "Same as"
- 2.5.15 時点の旧ページとの差分（追加）: ESLint `unicode-bom` → `useConsistentUnicodeBom`; eslint-plugin-package-json `require-cpu` → `usePackageJsonCpu`; eslint-plugin-package-json `require-engines` → `usePackageJsonEngines`; eslint-plugin-package-json `valid-cpu` → `usePackageJsonValidCpu`; eslint-plugin-package-json `valid-engines` → `usePackageJsonValidEngines`; eslint-plugin-package-json `valid-license` → `usePackageJsonValidLicense`

## Related

- [json-rules.md](./json-rules.md)
- [javascript-sources.md](./javascript-sources.md)
