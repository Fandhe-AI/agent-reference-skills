# generate

OpenAPI 仕様からコードを生成するコマンド集（kubb 5.43.0 基準、last verified 2026-12-26）。

## 基本的なコード生成

```sh
npx kubb generate
```

`kubb.config.ts` の `input` から生成する。`kubb` のみでも同じ。

## npm スクリプト経由の生成

```json
{
  "scripts": {
    "generate": "kubb generate"
  }
}
```

```sh
npm run generate
```

## 入力・config の指定

```sh
kubb generate ./petStore.yaml
kubb generate --config ./configs/kubb.config.ts
```

`[input]` はパス・URL・git 入力（`git+<repo>#<ref>:<path>`）。config の `input` を上書きする。

## ウォッチ・ドライラン・差分検査

```sh
kubb generate --watch
kubb generate --dry-run
kubb generate --check
kubb generate --force
```

`--watch` は Ctrl+C で停止する。`--check` は何も書かず、生成物が古ければ終了コード 1。

## ログ量の調整

```sh
kubb generate --verbose
kubb generate --silent
```

レポーター（`--reporter`）は 5.41.6 で削除。CI・パイプ・AI エージェントではプレーン出力になる。

## オプション一覧

| オプション | 短縮形 | デフォルト | 説明 |
| --- | --- | --- | --- |
| `--config <path>` | `-c` | — | config ファイルのパス |
| `--log-level <level>` | `-l` | `info` | `silent` / `info` / `verbose` |
| `--silent` | `-s` | — | ログレベル `silent` の短縮 |
| `--verbose` | — | — | ログレベル `verbose` の短縮 |
| `--watch` | `-w` | `false` | ローカル入力の変更で再生成 |
| `--dry-run` | — | `false` | 書き込まずにプレビュー |
| `--check` | — | `false` | 生成物が古ければ終了コード 1 |
| `--force` | — | `false` | 最新でも生成・format・lint |
| `--no-lockfile` | — | `false` | `kubb-lock.json` を読み書きしない |

## テレメトリーの無効化

```sh
DO_NOT_TRACK=1 kubb generate
KUBB_DISABLE_TELEMETRY=1 kubb generate
```

## OpenAPI ファイルの検証

```sh
kubb validate ./petstore.yaml
```
