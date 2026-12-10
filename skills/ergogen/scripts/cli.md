# CLI

ergogen CLI の実行コマンド集。

## 設定ファイルの処理（グローバルインストール版）

```sh
ergogen <config_file> -o output_folder
```

`<config_file>` には YAML・JSON・JS の設定ファイル（拡張子ではなく内容で判別）、Keyboard Layout Editor (KLE) の JSON エクスポート、ZIP / EKB バンドル、またはバンドル形式のフォルダーを指定する。
`-o` を省略すると、カレントディレクトリ内の `output/` に出力される。

## 設定ファイルの処理（開発ビルド版）

```sh
node src/cli.js <config_file> -o output_folder
```

`git clone` でセットアップした開発ビルドを使用する場合のコマンド。

## SVG 出力を含めて処理

```sh
ergogen <config_file> -o output_folder --svg
```

`--svg` / `--generate-svg` フラグでアウトライン等の SVG ファイルを追加出力する。

## デバッグモードで実行

```sh
ergogen <config_file> -o output_folder --debug
```

通常の出力に加え、前処理後の設定（`source/canonical.yaml`）やポイントの描画（`points/demo.svg` ほか）を書き出し、`_` で始まる private なアウトライン・ケース・PCB も出力する。KLE 入力では自動で有効になる。

## 出力ディレクトリをクリーンしてから処理

```sh
ergogen <config_file> -o output_folder --clean
```

> **警告**: `--clean` は出力ディレクトリの既存ファイルを、設定の処理が通った後・書き込み前に削除する（v4.2.0 以降はディレクトリ自体は残し中身のみ空にする）。上書き・削除は不可逆なので、重要なファイルがある場合はバックアップすること。

## バージョンの表示

```sh
ergogen --version
```

## ヘルプの表示

```sh
ergogen --help
```

利用可能なすべてのオプションを確認できる。

## オプション一覧

| フラグ | エイリアス | デフォルト | 説明 |
|--------|------------|------------|------|
| `<config_file>` | — | （必須） | 処理する設定ファイルまたはディレクトリ |
| `--output <dir>` | `-o` | `output` | 出力フォルダー |
| `--debug` | `-d` | `false` | デバッグモード |
| `--clean` | — | `false` | 書き込み前に出力ディレクトリの中身を削除（設定の処理が通ってから実行するため、失敗した実行は古い出力を残す） |
| `--svg` | `--generate-svg` | `false` | SVG 出力を生成 |

## 終了コード

| コード | 意味 |
|--------|------|
| `0` | 正常終了 |
| `1` | 設定が指定されていない |
| `2` | 設定が存在しない、または開けない（壊れたバンドルを含む） |
| `3` | 設定の処理中にエラー（パースできないテキストを含む）。エラーを出力してから終了する |

## Notes

- Source: https://docs.ergogen.xyz/usage（ergogen-docs commit `00c7367`、取得日 2026-12-10）
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/cli.js（タグ `v4.3.0`、yargs のオプション定義と `process.exit` の 1 / 2 / 3 を確認）
