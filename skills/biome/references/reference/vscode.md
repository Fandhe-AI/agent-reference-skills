# VS Code

公式 Biome VS Code 拡張機能（VS Code および派生エディタ向けにフォーマット・lint・コード修正を追加）の対応ワークスペースと全設定。インストール・保存時フォーマット・保存時の修正は `guides/editors.md`（公式は 2.6 でこれらを `/configuration/editors#vs-code` に移した）。

## インストール

Visual Studio Marketplace から公式 Biome VS Code 拡張機能をインストール。VSCodium・Cursor などの派生は Open VSX registry から。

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
| `biome.configurationPath` | null | カスタム設定ファイルパス。未指定なら既定の設定ファイルを使う |
| `biome.inlineConfig` | — | インライン設定で上書き（ディスク上の biome.json より優先） |
| `biome.gotoDefinition` | false | Go-to definition 機能を有効化（LSP）。有効化は `"biome.gotoDefinition": true` |
| `biome.lsp.bin` | null | Biome バイナリパス上書き（パス文字列、またはプラットフォーム → パスのオブジェクト）。旧名 `biome.lspBin` は非推奨 |
| `biome.runFromTemporaryLocation` | OS依存 | 一時的な場所から実行 |
| `biome.suggestInstallingGlobally` | true | グローバル導入提案 |
| `biome.lsp.trace.server` | off | ログレベル（off/messages/verbose） |
| `biome.lsp.watcher.kind` | null | ファイルウォッチャー動作（`recommended` / `polling` / `none`。Biome 2.4.0+ で有効） |
| `biome.lsp.watcher.pollingInterval` | null | ポーリング間隔（ms、既定動作は 2000。`polling` 時のみ。Biome 2.4.0+ で有効） |

### `biome.lsp.bin` の指定例

プラットフォーム識別子は `<process.os>-<process.arch>`。`@biomejs/biome` 自体はバイナリを同梱せず（`bin` は薄いラッパー）、実体は `@biomejs/cli-*` パッケージ。`node_modules` 内を指す場合:

```json
{
  "biome.lsp.bin": "./node_modules/@biomejs/cli-linux-x64/biome"
}
```

オブジェクト形式:

```json
{
  "biome.lsp.bin": {
    "darwin-arm64": "/path/to/biome",
    "win32-x64": "/path/to/biome.exe"
  }
}
```

### LSP trace

問題報告時に求められる場合は `biome.lsp.trace.server` を `verbose` にして操作を再現する。trace は Output パネルの `Biome LSP trace (xxx)`（`guides/investigate-slowness.md`）。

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

- 2.6 の公式ページは「Features」（フォーマット・コード修正・import 整理）・「Troubleshooting」・「Migrating from the `2.x` extension」の節を削除し、設定 1 件ごとに Type / Default / Scopes を並べる構成にした。上記の 2.x 移行手順は旧ページの記載で、2.6 の公式ページには `biome.requireConfiguration` / `biome.lsp.bin` の説明内に「2.x の旧名を置き換える」記述のみ残る
- `biome.configurationPath` の「Biome v2 のみ有効」の注記は 2.6 の公式ページに無い
- Source: https://biomejs.dev/reference/vscode/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
