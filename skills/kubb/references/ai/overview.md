# AI アシスタントから Kubb を使う

AI アシスタントは CLI または Kubb Studio 経由で Kubb を実行し、Kubb のドキュメントを読んで正しい config を書ける。AI エージェントが `kubb generate` / `kubb validate` を実行すると、CLI は変更ファイルと、各問題の行・修正案・docs リンクをプレーン出力する。

## Signature / Usage

| Tool | What it does | Guide |
| --- | --- | --- |
| Claude Code, Cursor, Codex | `kubb generate` / `kubb validate` を実行しプレーン出力を読む | [generate](../commands/generate.md)（Plain output） |
| Claude, Claude Code, 任意の MCP クライアント | Kubb Studio にペアリングした runner で Kubb を実行し、生成コードを探す | [studio.md](./studio.md) |
| Context7 | Context7 を持つ任意のアシスタントで最新の Kubb ドキュメント | [docs.md](./docs.md) |
| URL を読む任意のアシスタント | `llms.txt` / `llms-full.txt` | [docs.md](./docs.md) |
| 自分の API を呼ぶ Claude Desktop | `@kubb/plugin-mcp` が生成するサーバー経由 | [claude-desktop.md](./claude-desktop.md) |

```shell
kubb generate --reporter json   # JSON report instead of plain output
```

## Notes

- AI エージェントは `AI_AGENT` / `CLAUDECODE` / `CURSOR_AGENT` / `CODEX_SANDBOX` などの環境変数で検出される（出典は `generate` のページ）。
- Migration (5.20 → 5.40): 旧 `ai/` の Claude Code プラグイン・`kubb mcp`・Claude Desktop 手順の一覧は、5.32.0 の削除（#4895）で上の表になった。削除済みページの記録は [claude.md](./claude.md) / [mcp.md](./mcp.md)。
- Source: https://kubb.dev/docs/5.x/ai （kubb@5.40.0 の docs/5.x/ai.md、取得日 2026-12-10）

## Related

- [studio.md](./studio.md)
- [docs.md](./docs.md)
- [generate](../commands/generate.md)
