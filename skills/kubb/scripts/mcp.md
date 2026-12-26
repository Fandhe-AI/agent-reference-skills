# mcp

AI クライアントから Kubb を使うための MCP コマンド（kubb 5.43.0 基準、last verified 2026-12-26）。

`kubb mcp` と `@kubb/mcp` による CLI 同梱の MCP サーバーは 5.32.0 で削除。後継はリモートの Kubb Studio コネクタ（`https://mcp.kubb.studio/mcp`、Pro プランが必要）。

## Claude Code への追加

```sh
claude mcp add --transport http kubb-studio https://mcp.kubb.studio/mcp
```

追加後、Claude Code で `/mcp` を実行してサインインする。

## Codex への追加

```sh
codex mcp add kubb-studio --url https://mcp.kubb.studio/mcp
codex mcp login kubb-studio
```

接続手順・ツール・権限の詳細は [studio.md](../references/ai/studio.md)。
