# JSON ルール

## Signature / Usage

ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化する。以下は公式ルールページの "How to configure" から:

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
| useConsistentUnicodeBom | — | ファイル先頭の Unicode BOM を要求または禁止 |
| usePackageJsonCpu | — | package.json に `cpu` フィールドを要求 |
| usePackageJsonEngines | — | package.json に `engines` フィールドを要求 |
| usePackageJsonValidCpu | — | package.json の `cpu` が有効なプロセッサー種別のリストであることを要求 |
| usePackageJsonValidEngines | — | package.json の `engines` フィールドが有効であることを強制 |
| usePackageJsonValidLicense | — | package.json の `license` が有効なライセンスであることを要求 |

### style

| ルール | 推奨 | 説明 |
|-------|------|------|
| noTopLevelLiterals | — | トップレベル値にオブジェクト/配列を要求 |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| noBiomeFirstException | ○ (error) | files.includes 内のグロブパターン誤用を防止 |
| noDuplicateDependencies | — | 依存関係の重複を禁止 |
| noDuplicateObjectKeys | ○ (error) | オブジェクト内の重複キーを禁止 |
| noEmptyObjectKeys | — | JSON オブジェクトの空キーを禁止 |
| noQuickfixBiome | ○ (info) | エディタ設定での quickfix.biome 使用を禁止 |
| noUntrustedLicenses | — | 信頼できないライセンスの依存関係を禁止 |
| useBiomeIgnoreFolder | ○ (warn) | 設定ファイルでのフォルダ無視の正しい使い方を促進 |
| useRequiredScripts | — | package.json に必須スクリプトを強制（nursery から移動） |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/json/rules/`）は新サイトで `/linter/rules/#json` にリダイレクトされる
- 対象 Biome 2.6.10。JSON 節の行数: nursery 9 / style 1 / suspicious 8、合計 18（個別ページ `rules/*/json.mdx` も 18 件）
- 2.5.15 時点の一覧との差分: `noTopLevelLiterals` は nursery から style へ、`noEmptyObjectKeys` と `noUntrustedLicenses` は nursery から suspicious へ移った。nursery に `useConsistentUnicodeBom` / `usePackageJsonCpu` / `usePackageJsonEngines` / `usePackageJsonValidCpu` / `usePackageJsonValidEngines` / `usePackageJsonValidLicense` が追加された
- `useRequiredScripts` は nursery から suspicious へ移動済み（2.6.10 の一覧でも suspicious）
- `(error)` / `(info)` / `(warn)` は各ルールページの default severity

## Related

- [json-sources.md](./json-sources.md)
- [javascript-rules.md](./javascript-rules.md)
