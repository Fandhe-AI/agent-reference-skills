---
source: https://antigravity.google/docs/cli/gcli-migration
---

# Migrating from Gemini CLI

Convert legacy Gemini CLI configurations, import Gemini CLI extensions as native plugins, adapt custom skills paths, and reformat MCP configurations for the Antigravity CLI.

## Signature / Usage

Convert legacy Gemini extensions to native Antigravity plugins:

```bash
agy plugin import gemini
```

This utility searches your legacy local directories, parses your extension manifests, and converts files into native layout blocks. Expected import output:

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

MCP server definition using the modern `serverUrl` key:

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

## Options / Props

### First-launch onboarding

When you execute `agy` for the first time in an environment containing legacy configurations, the CLI detects your existing profiles. An interactive checklist prompts you to choose which assets to migrate:

1. Auto-conversion: select the extensions and global configurations you want to convert.
2. Keyring storage: the CLI migrates your active session tokens securely into your operating system's native keyring storage.
3. Settings alignment: default visual parameters and rendering buffers map automatically to your new settings profile.

### Context files and workspace rules

Both CLI platforms use identical workspace context rules; no modifications are needed to existing rule documents.

- Workspace local context: the agent continues to parse and enforce rule constraints defined inside your active directory's `GEMINI.md` and `AGENTS.md` files.
- Global developer context: the agent automatically consults and enforces your global constraints located at `~/.gemini/GEMINI.md`.

### Updated skills paths

| Configuration | Gemini CLI | Antigravity |
| --- | --- | --- |
| Global shared path | `~/.gemini/skills/` or `~/.agents/skills/` | `~/.gemini/config/skills/` (shared across App, CLI, and IDE); `~/.gemini/skills/` and `~/.gemini/antigravity-cli/skills/` work in CLI only |
| Workspace project path | `.gemini/skills/` or `.agents/skills/` | `.agents/skills/` |

### MCP config formatting changes

Antigravity CLI separates MCP servers into dedicated JSON profiles instead of nesting them inside the primary preferences configuration.

| Scope | Location |
| --- | --- |
| Legacy Gemini config | Servers declared inline within `~/.gemini/settings.json` |
| Global servers (Antigravity CLI) | `~/.gemini/config/mcp_config.json` |
| Workspace servers (Antigravity CLI) | `.agents/mcp_config.json` |

When manually migrating remote HTTP MCP servers, replace the legacy keys `httpUrl` and `sseUrl` with `serverUrl` (or `url`) pointing to a Streamable HTTP endpoint. Legacy HTTP+SSE transport is not supported: if a server only exposes a `/sse` endpoint, wrap it as a stdio server with `npx -y mcp-remote <url>`.

## Notes

- Source: https://antigravity.google/docs/cli/gcli-migration (retrieved 2026-12-23)
- Partial parity: while Antigravity CLI preserves support for workspace skills, rules, and MCP servers, certain customized terminal themes or experimental visual overlays from Gemini CLI might not be supported.
- Action required: if your project contains custom workspace skills defined in `.gemini/skills/`, you must manually rename or relocate the folder to `.agents/skills/` for the Antigravity agent to recognize them as active slash commands.
- Since Gemini CLI launched, the industry has standardized on the term plugins; Gemini CLI extensions correspond to Antigravity plugins.
- Gemini CLI itself (`gemini`, `settings.json`, extensions) is a different product; see the google-gemini-cli skill. The Gemini Developer API is covered by the google-gemini-api skill.
- Migrating from Claude Code, Codex, or Cursor uses the built-in `/migrate-agent-settings` skill in the Antigravity App to bring over MCP servers, skills, rules, and instructions into one reversible plugin.

## Related

- [claude-code-plugin-import.md](./claude-code-plugin-import.md)
- [import-from-claude-code.md](./import-from-claude-code.md)
- [import-from-codex.md](./import-from-codex.md)
- [import-from-cursor.md](./import-from-cursor.md)
