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
            "serverUrl": "https://mcp.internal.enterprise.com/sse",
            "env": {
                "AUTH_TOKEN": "secure_alpha_token"
            }
        }
    }
}
```

## Notes

- Workspace skills move from `.gemini/skills/` to `.agents/skills/` and must be relocated manually; global skills stay in `~/.gemini/skills/` or `~/.gemini/antigravity-cli/skills/`.
- `GEMINI.md` and `AGENTS.md` context files work unchanged; MCP servers move from `~/.gemini/settings.json` to `~/.gemini/config/mcp_config.json` or `.agents/mcp_config.json`.
- Source disagreement: this page lists `url` / `httpUrl` as legacy keys and shows an `/sse` endpoint with `env`, while the MCP guide says remote servers must use Streamable HTTP, that `url` also works, that the HTTP+SSE transport and `httpUrl` / `sseUrl` are unsupported, and that `env` applies to stdio servers. The block above is verbatim; treat `AUTH_TOKEN` and the endpoint as placeholders and check the MCP guide before relying on them.
- `.agents/skills/` here is the Antigravity workspace path, which is also the directory Codex and OpenCode read for skills installed with `npx skills add`.
- For the Gemini CLI product itself, see the google-gemini-cli skill.
- Source: https://antigravity.google/docs/cli/gcli-migration (retrieved 2026-12-07)

## Related

- [Gemini CLI migration](../references/migration/gemini-cli-migration.md)
- [MCP config](../references/customize/mcp-config.md)
