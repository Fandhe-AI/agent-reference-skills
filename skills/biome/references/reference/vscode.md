# VS Code

Supported workspaces and all settings of the official Biome VS Code extension (adds formatting, linting, and code fixes for VS Code and its derivatives). For installation, format on save, and fixes on save, see `guides/editors.md` (the official docs moved these to `/configuration/editors#vs-code` in 2.6).

## インストール

Install the official Biome VS Code extension from the Visual Studio Marketplace. For derivatives such as VSCodium and Cursor, use the Open VSX registry.

## デフォルトフォーマッタ設定

1. サポート対象ファイルを開く
2. コマンドパレット（Ctrl/⌘+⇧+P）→「Format Document With…」
3.「Configure Default Formatter」→「Biome」

## 設定項目

設定は VS Code の settings precedence に従い、最も具体的なスコープの値が使われる。

| 設定 | デフォルト | 説明 |
|------|-----------|------|
| `biome.enabled` | true | LSP セッション作成の制御 |
| `biome.requireConfiguration` | false | `true` の場合、ワークスペースフォルダーに biome.json がある場合のみフォーマッター / 診断プロバイダーとして登録される（同じスコープで `biome.enabled` も true が必要） |
| `biome.configurationPath` | null | Custom configuration file path. If unspecified, the default configuration file is used |
| `biome.inlineConfig` | — | インライン設定で上書き（ディスク上の biome.json より優先） |
| `biome.gotoDefinition` | false | Enable the Go-to definition feature (LSP). To enable: `"biome.gotoDefinition": true` |
| `biome.lsp.bin` | null | Override the Biome binary path (a path string, or an object mapping platform to path). The old name `biome.lspBin` is deprecated |
| `biome.runFromTemporaryLocation` | OS依存 | 一時的な場所から実行 |
| `biome.suggestInstallingGlobally` | true | グローバル導入提案 |
| `biome.lsp.trace.server` | off | ログレベル（off/messages/verbose） |
| `biome.lsp.watcher.kind` | null | ファイルウォッチャー動作（`recommended` / `polling` / `none`。Biome 2.4.0+ で有効） |
| `biome.lsp.watcher.pollingInterval` | null | ポーリング間隔（ms、既定動作は 2000。`polling` 時のみ。Biome 2.4.0+ で有効） |

### `biome.lsp.bin` examples

The platform identifier is `<process.os>-<process.arch>`. `@biomejs/biome` itself does not bundle a binary (`bin` is a thin wrapper); the actual binary is in the `@biomejs/cli-*` packages. To point into `node_modules`:

```json
{
  "biome.lsp.bin": "./node_modules/@biomejs/cli-linux-x64/biome"
}
```

Object form:

```json
{
  "biome.lsp.bin": {
    "darwin-arm64": "/path/to/biome",
    "win32-x64": "/path/to/biome.exe"
  }
}
```

### LSP trace

When asked for it in a bug report, set `biome.lsp.trace.server` to `verbose` and reproduce the operation. The trace is in the Output panel under `Biome LSP trace (xxx)` (`guides/investigate-slowness.md`).

## codeActionsOnSave

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "biomejs.biome",
  "editor.codeActionsOnSave": {
    "source.fixAll.biome": "explicit",
    "source.organizeImports.biome": "explicit"
  }
}
```

## 利用パターン（Common use cases）

- **Single-root workspace**: ワークスペースフォルダが 1 つの通常構成（ルートに `biome.json`）
- **Multi-root workspace**: ワークスペースフォルダが複数ある構成。フォルダごとに Biome インスタンスを自動作成（各フォルダに `biome.json` を置ける）

## 拡張機能 2.x からの移行

手順（この順序で）: 拡張機能を更新 → エディタを完全に閉じる → タスクマネージャーで `biome` プロセスを全て終了 → エディタを開く。古いデーモン接続が残ると保存時に誤ったフォーマットになることがある。

- `biome.lspBin` → `biome.lsp.bin`（旧名は当面動作するが非推奨）
- `biome.requireConfigFile` → `biome.requireConfiguration`（旧名は未サポート。必須の移行）

## Notes

- The 2.6 official page removed the "Features" (formatting, code fixes, organize imports), "Troubleshooting", and "Migrating from the `2.x` extension" sections, and now lists Type / Default / Scopes for each setting. The 2.x migration steps above are from the old page; the 2.6 official page retains only the statements in the descriptions of `biome.requireConfiguration` / `biome.lsp.bin` that they "replace the old 2.x names"
- The note "only effective in Biome v2" for `biome.configurationPath` is not on the 2.6 official page
- Source: https://biomejs.dev/reference/vscode/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
