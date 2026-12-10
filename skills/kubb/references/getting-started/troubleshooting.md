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

**解決策:** Kubb は `--config` のファイル、無ければ作業フォルダーまたは親フォルダーの最初の `kubb.config.ts` またはその派生（`.kubbrc.ts` など）を読み込む（`.config/` と `configs/` も探索対象。公式 configuration の Config loading 節）。受け付ける拡張子の例:

- `kubb.config.ts`
- `kubb.config.js`
- `kubb.config.mjs`
- `kubb.config.cjs`

### OpenAPI仕様のバリデーションエラー

**症状:** OpenAPIファイルのパースエラー

**解決策:** `kubb validate <input>` で検証する。問題の行・列（`at: openapi.yaml:8:9`）・原因・修正案・docs リンクが出る（[validate](../commands/validate.md)）。[Swagger Editor](https://editor.swagger.io/) も使える。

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

詳細なログを `.kubb/kubb[-<name>]-<timestamp>.log` に出力する（`--debug` は v5 で削除され `--reporter file` に置き換わった）:

```bash
kubb generate --reporter file
```

このログファイルを使って問題を特定できる。`--reporter html` は閲覧用レポートを `.kubb/` に出す。AI エージェントや CI での失敗は、プレーン出力が問題ごとに `at:` / `why:` / `fix:` / `docs:` を表示する（[generate](../commands/generate.md)）。終了コード 1 は失敗、2 は未知のフラグ・引数の誤り。

## サポート

問題が解決しない場合は以下を活用する:

- **GitHub Issues:** github.com/kubb-labs/kubb/issues（バージョン番号と最小再現手順を添えて報告）
- **Discord:** discord.gg/shfBFeczrm

## Notes

- The official troubleshooting page was removed in the 5.x docs. Diagnostics now carry `KUBB_*` codes with fixes; see [diagnostics.md](../reference/diagnostics.md)
- Node.js requirement updated to 22.22+ (docs 5.x how-to/installation; 5.13.0 changelog #4426)
- Source: https://kubb.dev/docs/5.x/introduction/installation （kubb@5.40.0 の docs/5.x/introduction/installation.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): 5.40.0 の docs にも専用のトラブルシューティングページは無い。`kubb generate --debug` の節を `--reporter file` に直し、設定ファイル探索は公式 configuration の記述（`.kubbrc.ts` などの派生と `.config/` / `configs/`）に合わせた。`kubb validate` は問題の行・列を出す（5.32.0, #4896）。不正なフラグ・引数は終了コード 2（5.33.0, #4905）。
- 公式未確認: 上の「プラグインが見つからない」節の `@kubb/plugin-oas` は 5.x に存在しない（上記 v5 の変更）ため、該当の `npm install --save-dev @kubb/plugin-oas` は 5.x では使わない。「パフォーマンス問題」節（`include` による絞り込み、`NODE_OPTIONS`）は旧版ページ由来で 5.40.0 の公式ページには記載が無い。
- v5 changes that affect items above: `@kubb/plugin-oas` no longer exists (`defineConfig` supplies `adapterOas()`); `output.barrelType` is replaced by `barrel: { type, nested }`; `--debug` is replaced by `--reporter file` (see [migration-guide.md](../guides/migration-guide.md)). The `.kubb` debug-log guidance below is kept from the previous version

## Related

- [diagnostics.md](../reference/diagnostics.md)
- [installation.md](./installation.md)
- [quick-start.md](./quick-start.md)
- [telemetry.md](./telemetry.md)
