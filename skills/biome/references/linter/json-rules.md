# JSON ルール

## Signature / Usage

Enable rules via `linter.rules.<group>.<rule>` in `biome.json`. The following is from "How to configure" on the official rules page:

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

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| noJsonUnsafeValues | — | 相互運用性に問題のある JSON 値を禁止 |
| noRestrictedDependencies | — | より良い代替がある依存関係を禁止 |
| useConsistentObjectKeys | — | JSON キーの Unicode 表現を統一 |
| useConsistentUnicodeBom | — | Require or disallow a Unicode BOM at the start of the file |
| usePackageJsonCpu | — | Require a `cpu` field in package.json |
| usePackageJsonEngines | — | Require an `engines` field in package.json |
| usePackageJsonValidCpu | — | Require package.json `cpu` to be a list of valid processor types |
| usePackageJsonValidEngines | — | Enforce that the package.json `engines` field is valid |
| usePackageJsonValidLicense | — | Require package.json `license` to be a valid license |

### style

| Rule | Recommended | Description |
|-------|------|------|
| noTopLevelLiterals | — | Require an object/array as the top-level value |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| noBiomeFirstException | ○ (error) | files.includes 内のグロブパターン誤用を防止 |
| noDuplicateDependencies | — | 依存関係の重複を禁止 |
| noDuplicateObjectKeys | ○ (error) | オブジェクト内の重複キーを禁止 |
| noEmptyObjectKeys | — | Disallow empty keys in JSON objects |
| noQuickfixBiome | ○ (info) | エディタ設定での quickfix.biome 使用を禁止 |
| noUntrustedLicenses | — | Disallow dependencies with untrusted licenses |
| useBiomeIgnoreFolder | ○ (warn) | 設定ファイルでのフォルダ無視の正しい使い方を促進 |
| useRequiredScripts | — | package.json に必須スクリプトを強制（nursery から移動） |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, retrieved 2026-12-10). The old URL (`/linter/json/rules/`) redirects to `/linter/rules/#json` on the new site
- Targets Biome 2.6.10. Rows in the JSON section: nursery 9 / style 1 / suspicious 8, total 18 (the individual `rules/*/json.mdx` pages also number 18)
- Differences from the 2.5.15 list: `noTopLevelLiterals` moved from nursery to style, and `noEmptyObjectKeys` and `noUntrustedLicenses` moved from nursery to suspicious. These were added to nursery: `useConsistentUnicodeBom` / `usePackageJsonCpu` / `usePackageJsonEngines` / `usePackageJsonValidCpu` / `usePackageJsonValidEngines` / `usePackageJsonValidLicense`
- `useRequiredScripts` has moved from nursery to suspicious (also suspicious in the 2.6.10 list)
- `(error)` / `(info)` / `(warn)` are the default severity from each rule page

## Related

- [json-sources.md](./json-sources.md)
- [javascript-rules.md](./javascript-rules.md)
