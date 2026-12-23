---
source: https://antigravity.google/docs/cli/gcli-migration
---

# Gemini CLI to Antigravity CLI Migration

Convert legacy Gemini CLI extensions into Antigravity plugins and update the MCP server format.

## Signature / Usage

Import Gemini CLI extensions as plugins:

```bash
agy plugin import gemini
```

Expected import output:

```text
[ok]   conductor-tools
       - skills     : skipped (none detected)
       - agents     : skipped (none detected)
       ✔ commands   : 4 legacy commands converted to skills
       - mcpServers : skipped (none detected)
[ok]   google-workspace
       ✔ skills     : 5 skills processed
       - agents     : skipped (none detected)
       ✔ commands   : 2 legacy commands converted to skills
       ✔ mcpServers : 1 server definition migrated to mcp_config.json
```

MCP server definition in the new standalone `mcp_config.json`:

```json
{
  "mcpServers": {
    "remote-indexer": {
      "serverUrl": "https://mcp.example.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_API_TOKEN"
      }
    }
  }
}
```

## Notes

- `YOUR_API_TOKEN` and the endpoint are placeholders; keep real tokens out of committed workspace files.
- Workspace skills in `.gemini/skills/` must be relocated manually to `.agents/skills/`; skills already in `.agents/skills/` work unchanged. Global skills shared by the App, CLI, and IDE go in `~/.gemini/config/skills/`; `~/.gemini/skills/` and `~/.gemini/antigravity-cli/skills/` work in the CLI only.
- `GEMINI.md` and `AGENTS.md` context files work unchanged; MCP servers move from `~/.gemini/settings.json` to `~/.gemini/config/mcp_config.json` or `.agents/mcp_config.json`.
- Remote servers must use Streamable HTTP with `serverUrl` (or `url`); the legacy `httpUrl` / `sseUrl` keys and `/sse` endpoints are not supported. Bridge an SSE-only server as a stdio server with `npx -y mcp-remote <url>`.
- `.agents/skills/` here is the Antigravity workspace path, which is also the directory Codex and OpenCode read for skills installed with `npx skills add`.
- For the Gemini CLI product itself, see the google-gemini-cli skill.
- Source: https://antigravity.google/docs/cli/gcli-migration (retrieved 2026-12-23)

## Related

- [Gemini CLI migration](../references/migration/gemini-cli-migration.md)
- [MCP config](../references/customize/mcp-config.md)
