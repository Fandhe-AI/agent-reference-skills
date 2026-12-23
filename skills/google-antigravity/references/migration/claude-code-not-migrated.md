---
source: https://antigravity.google/docs/migration/claude-code
---

# Claude Code items that do not migrate

Claude Code settings that differ too much from Antigravity's model are intentionally skipped and reported in the migration summary.

## Signature / Usage

For legacy SSE MCP servers, switch to the server's Streamable HTTP URL, or wrap it with the stdio bridge:

```bash
npx -y mcp-remote <url>
```

## Options / Props

| Item | Behavior |
| --- | --- |
| Project-level `.claude/` directories and workspace `CLAUDE.md` | Only user-global `~/.claude/` settings and `<workspace>/.mcp.json` are imported. Rename workspace `CLAUDE.md` to `AGENTS.md`, move skills to `.agents/skills/` and subagents to `.agents/agents/`, and convert `.claude/rules/*.md` into `.agents/rules/*.md`. |
| Auto memory (`~/.claude/projects/*/memory/MEMORY.md`) | Not imported. Move durable team conventions into `AGENTS.md` or `.agents/rules/`. |
| Hooks and permissions in `~/.claude/settings.json` | Claude Code's tool names and allow-list syntax differ from Antigravity's. Configure these directly using Lifecycle hooks (`/docs/hooks`) and Permissions (`/docs/permissions`). |
| Legacy SSE MCP servers | Servers using `"type": "sse"` or a legacy `/sse` endpoint without Streamable HTTP are flagged rather than copied verbatim. |
| Instruction files larger than 24 KB | Each Antigravity rule file has a 24 KB limit. If your `CLAUDE.md` exceeds 24 KB, the agent reports it instead of truncating it silently so you can split it into focused rules or skills. |

## Notes

- Source: https://antigravity.google/docs/migration/claude-code (retrieved 2026-12-23)
- Claude Code's hooks and permissions are a different product's features; see the anthropic-claude-code-extend and anthropic-claude-code-admin skills. Antigravity's equivalents are separate.

## Related

- [import-from-claude-code.md](./import-from-claude-code.md)
- [claude-code-plugin-import.md](./claude-code-plugin-import.md)
