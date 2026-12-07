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

Adapted (not in the official docs): the token is sent with `headers` (`Authorization: Bearer YOUR_API_TOKEN`, the form of the MCP configuration page) instead of `env`, which only applies to local `stdio` servers.

```json
{
    "mcpServers": {
        "remote-indexer": {
            "serverUrl": "https://mcp.internal.enterprise.com/sse",
            "headers": {
                "Authorization": "Bearer YOUR_API_TOKEN"
            }
        }
    }
}
```

## Notes

- Adapted from the official docs: the Gemini CLI migration page puts `"AUTH_TOKEN": "secure_alpha_token"` under `env` for a remote `serverUrl` server, but the MCP configuration page defines `env` as environment variables for local `stdio` server processes and `headers` as the HTTP headers sent with remote `serverUrl` connections, so the example uses `headers`. Keep real tokens out of committed workspace files.
- Workspace skills move from `.gemini/skills/` to `.agents/skills/` and must be relocated manually; global skills stay in `~/.gemini/skills/` or `~/.gemini/antigravity-cli/skills/`.
- `GEMINI.md` and `AGENTS.md` context files work unchanged; MCP servers move from `~/.gemini/settings.json` to `~/.gemini/config/mcp_config.json` or `.agents/mcp_config.json`.
- Source disagreement: this page lists `url` / `httpUrl` as legacy keys and shows an `/sse` endpoint with `env`, while the MCP guide says remote servers must use Streamable HTTP, that `url` also works, that the HTTP+SSE transport and `httpUrl` / `sseUrl` are unsupported, and that `env` applies to stdio servers. The block above uses `headers` (see the Adapted note) but keeps the source's `/sse` endpoint; treat `YOUR_API_TOKEN` and the endpoint as placeholders and check the MCP guide before relying on them.
- `.agents/skills/` here is the Antigravity workspace path, which is also the directory Codex and OpenCode read for skills installed with `npx skills add`.
- For the Gemini CLI product itself, see the google-gemini-cli skill.
- Source: https://antigravity.google/docs/cli/gcli-migration (retrieved 2026-12-07)

## Related

- [Gemini CLI migration](../references/migration/gemini-cli-migration.md)
- [MCP config](../references/customize/mcp-config.md)
