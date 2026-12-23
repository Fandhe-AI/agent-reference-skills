# Troubleshooting

Kubbでよく発生する問題とその解決方法。

## インストール問題

### Node.jsバージョンエラー

**症状:** バージョン関連のエラーが発生する

**解決策:** Kubb 5.x は **Node.js 22.22 以上** が必須。

```bash
node --version
# v22.22.0 以上であることを確認
```

### パッケージマネージャーの競合

**症状:** 依存関係のインストールが失敗する、または予期しないバージョンが入る

**解決策:** キャッシュをクリアして依存関係を再インストールする:

```bash
# npm
npm cache clean --force && npm install

# pnpm
pnpm store prune && pnpm install

# yarn
yarn cache clean && yarn install

# bun
bun pm cache rm && bun install
```

## 設定問題

### 設定ファイルが認識されない

**症状:** `kubb generate` 実行時に設定ファイルが見つからないエラー

**Solution:** Kubb loads the `--config` file, or otherwise the first `kubb.config.ts` or a variant of it (such as `.kubbrc.ts`) in the working folder or a parent folder (`.config/` and `configs/` are also searched; see the Config loading section of the official configuration page). Examples of accepted extensions:

- `kubb.config.ts`
- `kubb.config.js`
- `kubb.config.mjs`
- `kubb.config.cjs`

### OpenAPI仕様のバリデーションエラー

**症状:** OpenAPIファイルのパースエラー

**Solution:** Validate with `kubb validate <input>`. It prints the line and column of the problem (`at: openapi.yaml:8:9`), the cause, a suggested fix, and a docs link ([validate](../commands/validate.md)). The [Swagger Editor](https://editor.swagger.io/) can also be used.

### モジュールエラー（ESM）

**症状:** `require is not defined` または `Cannot use import statement` エラー

**解決策:** `package.json` に `"type": "module"` を追加するか、設定ファイルの拡張子を `.mjs` にする:

```json
{
  "type": "module"
}
```

## 生成の失敗

### プラグインが見つからない

**症状:** プラグイン関連のエラーが発生する

**解決策:** ほとんどのプラグインは `@kubb/plugin-oas` を依存として必要とする:

```bash
npm install --save-dev @kubb/plugin-oas
```

### 出力が空になる

**症状:** 生成コマンドは成功するが、ファイルが生成されない

**解決策:**
1. OpenAPIファイルの内容を確認する
2. プラグインの `include` / `exclude` 設定を確認する

### TypeScriptエラー

**症状:** 生成されたコードでTypeScriptコンパイルエラーが発生する

**解決策:** `tsconfig.json` の `moduleResolution` 設定を確認する:

```json
{
  "compilerOptions": {
    "moduleResolution": "bundler"
  }
}
```

## パフォーマンス問題

### 生成が遅い

**解決策:** `include` オプションで必要なエンドポイントのみを生成し、不要なプラグインを無効化する。

### メモリ不足エラー

**症状:** `JavaScript heap out of memory` エラー

**解決策:** Node.jsのヒープサイズを増やす:

```bash
NODE_OPTIONS="--max-old-space-size=4096" npx kubb generate
```

## ランタイム問題

### インポートエラー

**症状:** 生成されたコードのインポートが解決できない

**解決策:**
- 出力パスとインポート文が一致しているか確認する
- バレルファイル（`index.ts`）の生成設定を確認する（`output.barrelType`）

### クライアントリクエストの失敗

**症状:** 生成されたHTTPクライアントがリクエストに失敗する

**解決策:**
- `baseURL` の設定が正しいか確認する
- CORSの設定を確認する

## デバッグモード

Run with verbose output to see more detail (`--debug` was removed in v5):

```bash
kubb generate --verbose
```

For failures in AI agents or CI, the plain output prints `at:` / `why:` / `fix:` / `docs:` for each problem ([generate](../commands/generate.md)). Exit code 1 is a failure, and 2 is an unknown flag or a wrong argument.

## サポート

問題が解決しない場合は以下を活用する:

- **GitHub Issues:** github.com/kubb-labs/kubb/issues（バージョン番号と最小再現手順を添えて報告）
- **Discord:** discord.gg/shfBFeczrm

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. Migration: `--reporter` was removed (5.41.6, #5012); use `--verbose`.
- The official troubleshooting page was removed in the 5.x docs. Diagnostics now carry `KUBB_*` codes with fixes; see [diagnostics.md](../reference/diagnostics.md)
- Node.js requirement updated to 22.22+ (docs 5.x how-to/installation; 5.13.0 changelog #4426)
- Source: https://kubb.dev/docs/5.x/introduction/installation (docs/5.x/introduction/installation.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): The 5.40.0 docs also have no dedicated troubleshooting page. The `kubb generate --debug` section was changed to `--reporter file`, and config file discovery was aligned with the official configuration page (variants such as `.kubbrc.ts`, and `.config/` / `configs/`). `kubb validate` prints the line and column of the problem (5.32.0, #4896). Invalid flags and arguments give exit code 2 (5.33.0, #4905). (superseded in 5.41.6, which removed `--reporter`)
- Not confirmed in the official docs: `@kubb/plugin-oas` in the "plugin not found" section above does not exist in 5.x (see the v5 changes above), so the corresponding `npm install --save-dev @kubb/plugin-oas` is not used in 5.x. The "performance problems" section (narrowing with `include`, `NODE_OPTIONS`) comes from the old version of the page and is not in the official 5.40.0 page.
- v5 changes that affect items above: `@kubb/plugin-oas` no longer exists (`defineConfig` supplies `adapterOas()`); `output.barrelType` is replaced by `barrel: { type, nested }`; `--debug` is replaced by `--log-level verbose` (see [migration-guide.md](../guides/migration-guide.md)). The `.kubb` debug-log guidance below is kept from the previous version

## Related

- [diagnostics.md](../reference/diagnostics.md)
- [installation.md](./installation.md)
- [quick-start.md](./quick-start.md)
- [telemetry.md](./telemetry.md)
