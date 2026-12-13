# MCP

MCP（Model Context Protocol）サーバーの設定・接続・管理。

## MCP サポートの追加（初回のみ）

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['mcp'], explicit=True)"
```

## MCP サーバーとして Hermes を起動（mcp-serve プラグイン）

```bash
hermes plugins install mcp-serve
hermes mcp-serve
```

v0.23 で `hermes mcp serve` はコアから公式 `mcp-serve` プラグインへ移動した（`hermes mcp serve` は新しい綴りとインストール手順を表示する）。MCP クライアント側設定の `"args": ["mcp", "serve"]` は `["mcp-serve"]` に変える。`-v` 等のオプションはプラグインの README を参照する（v0.23.1 のドキュメントには記載がない）。

## MCP サーバーの登録（stdio）

```bash
hermes mcp add <name> --command <cmd> --args <args>
```

## MCP サーバーの登録（HTTP）

```bash
hermes mcp add <name> --url <url>
```

## MCP サーバーの登録（OAuth 認証）

```bash
hermes mcp add <name> --url <url> --auth oauth
```

## 登録済み MCP サーバーの一覧

```bash
hermes mcp list
hermes mcp ls
```

## MCP サーバーの接続テスト

```bash
hermes mcp test <name>
```

## MCP サーバーのツール選択設定

```bash
hermes mcp configure <name>
hermes mcp config <name>
```

## MCP サーバーの削除

```bash
hermes mcp remove <name>
hermes mcp rm <name>
```

## セッション中に MCP サーバーをリロード（スラッシュコマンド）

```
/reload mcp
```

## OAuth サーバーの再認証

```bash
hermes mcp reauth <name>
hermes mcp reauth --all
```

## ローカルプロジェクト向け MCP 設定例

```yaml
# ~/.hermes/config.yaml
mcp_servers:
  project_fs:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/my-project"]
  git:
    command: "uvx"
    args: ["mcp-server-git", "--repository", "/home/user/project"]
```

## GitHub MCP サーバーの設定例（ホワイトリスト）

```yaml
mcp_servers:
  github:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_PERSONAL_ACCESS_TOKEN: "ghp_..."
    tools:
      include: [list_issues, create_issue, search_code]
```

トークンは実値を設定ファイルへ直書きせず、環境変数や secret 管理経由で渡す。

## ACP サポートの追加（初回のみ）

```bash
cd ~/.hermes/hermes-agent && python -c "import pm; pm.sync_venv(['acp'], explicit=True)"
```

標準の `[all]` に含まれるため、通常は不要。

## 代替エントリポイント（ACP サーバー）

```bash
hermes acp
hermes-acp
python -m acp_adapter
```

## 注記

v1.0.0 の変更: MCP カタログは廃止された。`hermes mcp install` / `catalog` / `picker` は `hermes mcp add` の使い方を表示するだけで、`install` は終了コード 1 になる。カタログ経由で導入済みのサーバーは通常の `mcp_servers` エントリとして変更なく動く。引数なしの `hermes mcp` は設定済みサーバーの一覧を表示する。`/reload-mcp` は `/reload mcp` に変わった。`hermes mcp add` は接続後に全ツールを列挙して `Enable all N tools? [Y/n/select]` を尋ね、`select` で選んだツールは `tools.include` に保存される（`Y` なら未設定、巨大なサーバーは `tools.exclude` を編集）。HTTP サーバーで `--auth oauth` を付けない場合は認証要否を尋ね、Bearer トークンは `~/.hermes/.env` の `MCP_<NAME>_API_KEY` に保存され `config.yaml` には `${VAR}` 参照のみ残る。

v0.23 の変更: `hermes mcp serve` は `mcp-serve` プラグインへ移動。`hermes mcp` の残りのサブコマンド（`add` / `list` / `test` / `configure` / `remove` 等）は変更なし。`hermes acp` は gateway デーモンのビューアになり、`config.yaml` の MCP サーバーを自分では起動しない（`HERMES_ACP_SKIP_CONFIGURED_MCP` は廃止）。サーバーエントリには `events` / `tool_costs` / `spend_limit` / `cost_unit` が追加された（`reference/mcp-config-reference` 参照）。

v1.0.3 の変更: OAuth の状態はアクティブなプロファイルの `$HERMES_HOME/mcp-tokens/`（既定プロファイルは `~/.hermes/mcp-tokens/`）に保存される（`<server>.json` がトークン、`<server>.client.json` がクライアント登録、`<server>.meta.json` が認可サーバーのメタデータ）。保存済みの許可は可能なら自動で再利用・更新され、使えなくなった許可は再認可が必要になる。

- Source: https://hermesagent.com/docs/user-guide/features/mcp (pinned to v1.0.3, retrieved 2026-12-13)
- Source: https://hermesagent.com/docs/reference/cli-commands (pinned to v1.0.3, retrieved 2026-12-13)
