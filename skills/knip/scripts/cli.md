# cli

knip CLI の基本実行・オプション別コマンド集。

## 基本実行

```sh
knip
```

```sh
npm run knip
```

```sh
pnpm knip
```

```sh
bun knip
```

## バージョン・ヘルプ確認

```sh
knip --version
```

```sh
knip --help
```

## Bun ランタイムで実行

```sh
knip-bun
```

## カラー出力の無効化

```sh
NO_COLOR=1 knip
```

環境変数 `NO_COLOR` を設定することでカラーなし出力になる。

## oxc-parser の raw transfer を無効化（メモリエラー回避）

```sh
KNIP_DISABLE_RAW_TRANSFER=1 knip
```

低 RAM のマシンや Node.js 22 以上の Windows で `RangeError: Array buffer allocation failed` が出る場合に使用する。通常のパーサー経路に切り替わる。

## プログレス表示の無効化

```sh
knip --no-progress
```

CI 環境では自動的に適用される。

## カスタム設定ファイルの指定

```sh
knip --config knip.custom.json
```

```sh
knip -c knip.custom.json
```

## tsconfig の指定

```sh
knip --tsConfig tsconfig.app.json
```

```sh
knip -t tsconfig.app.json
```

## tsconfig でプロジェクトファイルを定義

```sh
knip --use-tsconfig-files
```

## 実行ディレクトリの変更

```sh
knip --directory packages/my-lib
```

## 大規模コードベースでの表示制限

```sh
knip --max-show-issues 5
```

## 最大 issue 数のしきい値設定（超過で exit 1）

```sh
knip --max-issues 10
```

## 常に exit 0 で終了

```sh
knip --no-exit-code
```

## 設定ヒントの非表示

```sh
knip --no-config-hints
```

## 設定ヒントをエラーとして扱う

```sh
knip --treat-config-hints-as-errors
```

## タグヒントの非表示

```sh
knip --no-tag-hints
```

## タグヒントをエラーとして扱う

```sh
knip --treat-tag-hints-as-errors
```

タグヒントがあると exit code `1` で終了する。

## キャッシュを有効化（連続実行を 10-40% 高速化）

```sh
knip --cache
```

```sh
knip --cache --cache-location .cache/knip
```

## ファイル変更の監視

```sh
knip --watch
```

## エントリーファイルの未使用 exports をレポートに含める

```sh
knip --include-entry-exports
```

## 未使用 subpaths を報告（package.json の exports、6.45.0 以降）

```sh
knip --include-subpath-exports
```

リポジトリ内でのみ使われるパッケージ向け。`imports` フィールドの subpath は常に報告される。

## .gitignore を無視

```sh
knip --no-gitignore
```

## カスタムレポーター形式

```sh
knip --reporter json
```

```sh
knip --reporter markdown
```

```sh
knip --reporter compact
```

```sh
knip --reporter sarif
```

```sh
knip --reporter cycles
```

`cycles` レポーターは循環依存をツリー表示する。`knip --cycles --reporter cycles` の形で使う。

```sh
knip --reporter json --output-file knip-report.json
```

`--output-file [reporter=]path` はレポーターの出力をファイルへ書き出す（6.44.0 以降）。複数レポーター併用時は `--output-file json=knip.json` のようにレポーター名を前置する。

## 既存の issue を一括で抑制（suppressions ファイルの生成）

```sh
knip --suppress-all
```

プロジェクトルートに `.knip-suppressions.json` を書き出す（`--production` は `.knip-suppressions.production.json`、`--strict` は `.knip-suppressions.strict.json`）。`rules` が `error` の issue タイプのみ対象。`--exports` や `--workspace` と組み合わせると一部だけ抑制できる。

## 不要になった suppressions を削除

```sh
knip --prune-suppressions
```

## suppressions ファイルの場所を指定

```sh
knip --suppressions-location <path>
```

## suppressions を無視して実行

```sh
knip --no-suppressions --exports
```
