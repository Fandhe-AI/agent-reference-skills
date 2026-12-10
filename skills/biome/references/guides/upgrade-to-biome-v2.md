# Upgrade to Biome v2

Source: https://biomejs.dev/guides/upgrade-to-biome-v2

## アップグレード手順

手順は `upgrade-biome.md` の「Upgrade via CLI」に従う（パッケージを更新し、`biome migrate --write` で設定を移行し、出力を確認する）。`migrate` は下記の破壊的変更の大半を緩和するが、手動対応が要るものもある。

## 破壊的変更

### 1. Rome 関連サポート終了

- `rome.json` は認識されなくなった。`biome.json` に移行すること。
- `// rome-ignore` コメントは無効。`// biome-ignore` に変更すること。

### 2. `--config-path` 廃止

CLI の `--config-path` オプションは廃止された。エディタ設定で対応する。

### 3. `ignore`/`include` が `includes` に統合

従来の `ignore` と `include` は `includes` に統合された。

### 4. パス・グロブが設定ファイル位置基準に変更

グロブパターンは設定ファイルが置かれているディレクトリを基準に解決されるようになった。

### 5. linter の `all` オプション廃止

`all` オプションは廃止された。代わりに `domains` を使用する。

### 6. `assert` から `with` 構文へ

インポートアサーションの `assert` キーワードは `with` に変更された。

### 7. ルールのデフォルト重大度が変更

一部ルールのデフォルト重大度（severity）が変更された。

### 8. `style` ルールの挙動変更

`style` ルールは明示的に設定しない限りエラーを発行しなくなった。

### 9. package.json のフォーマット変更

package.json は常に複数行でフォーマットされるようになった。

### 10. インポート整理のソート順変更

インポートのソートアルゴリズムが変更された。

## Notes

- 公式の `/guides/upgrade-to-biome-v2` ページは `/installation/upgrade-to-biome-v2` へ移動した。2.6 では冒頭の手順（`2.0.6` を入れる手順）を削除して `/installation/upgrade-biome#upgrade-via-cli` への案内に置き換えた。破壊的変更の一覧は変わらない
- 原文では `--config-path` の削除は `biome lsp-proxy` と `biome start` コマンドに対するもの。2.6.10 の CLI リファレンスでは `--config-path=<PATH>`（`BIOME_CONFIG_PATH`）が引き続きグローバルフラグとして記載されている
- Source: https://biomejs.dev/installation/upgrade-to-biome-v2/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
