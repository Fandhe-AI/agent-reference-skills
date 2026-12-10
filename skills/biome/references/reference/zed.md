# Zed

公式 Zed 拡張（`biomejs/biome-zed`）がどのように Biome を見つけるかと全設定。インストール・フォーマッタ設定・保存時の修正は `guides/editors.md`（公式は 2.6 でこれらを `/configuration/editors#zed` に移した）。

## インストール

Zed >= v0.131.0 が必要。

1. コマンドパレット（Ctrl/⌘+⇧+P）→「zed: extensions」
2.「Biome」を検索 → Install

拡張機能は Biome バイナリを次の順で探す: (1) Zed 設定の `lsp.biome.binary.path`（`arguments: ["lsp-proxy"]`）、(2) `package.json` 経由のローカルインストール、(3) `PATH` 上のシステムインストール。いずれも無ければ Zed に npm で Biome をインストールさせる。

## 設定（lsp.biome.settings）

`.zed/settings.json`。設定ファイルは既定でワークスペースのルートに必要。

| 設定 | デフォルト | 説明 |
|------|-----------|------|
| `config_path` | null | カスタム設定ファイルのパス。未指定なら既定の設定ファイルを使う（旧記載の `configuration_path` は誤り） |
| `require_config_file` | false | プロジェクトに設定ファイルがある場合のみ Biome を有効化 |
| `inline_config` | null | インライン設定。ディスク上の biome.json より優先（例: `{ "linter": { "rules": { "suspicious": { "noConsole": "off" } } } }` でローカル開発中だけ `noConsole` を off） |
| `goto_definition` | false | Go-to definition 機能を有効化 |

```json
{
  "lsp": {
    "biome": {
      "settings": {
        "config_path": "<path>/biome.json",
        "require_config_file": true
      }
    }
  }
}
```

## フォーマッタ設定

言語ごとに language server として Biome を指定する（対象: Astro / CSS / GraphQL / HTML / JSON / JSONC / JSX / JavaScript / Svelte / TSX / TypeScript / Vue.js）:

```json
{
  "languages": {
    "TypeScript": { "formatter": { "language_server": { "name": "biome" } } }
  }
}
```

### code_actions_on_format

```json
{
  "languages": {
    "JavaScript": {
      "formatter": { "language_server": { "name": "biome" } },
      "code_actions_on_format": {
        "source.fixAll.biome": true,
        "source.organizeImports.biome": true
      }
    }
  }
}
```

unsafe fix を保存時に適用したい場合は、そのルールの code fix を safe に設定する必要がある。

### プロジェクト別 / グローバル設定

- Zed Project Settings（プロジェクトルートの `.zed/settings.json`）または User Settings（`~/.config/zed/settings.json`）に書ける
- 特定言語で Biome を無効化: `"GraphQL": { "language_servers": ["!biome", "..."] }`

## Notes

- トップレベルの `language_servers` / `formatter` / `code_actions_on_format` に biome をグローバル指定するのは非推奨（Biome 非対応の Rust・Python 等が壊れる）。以前のドキュメントはグローバル設定を推奨していたが、言語別の明示設定へ切り替えること
- 公式は `lsp.biome.settings` をプロジェクト設定（`.zed/settings.json`）またはユーザー設定（`~/.config/zed/settings.json`、全プロジェクトに既定で適用）に書けるとする。`require_config_file: true` は `biome.json` がプロジェクトにある場合のみ Biome を有効化する
- Source: https://biomejs.dev/reference/zed/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
