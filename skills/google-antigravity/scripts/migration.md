---
source: https://antigravity.google/docs/cli/gcli-migration
---

# Migration

Commands to import Gemini CLI extensions and Claude Code plugins into Antigravity, convert workflows to skills, export a Firebase Studio workspace, and reverse an import.

## Signature / Usage

### Import Gemini CLI extensions as plugins

Searches your legacy local directories (such as `~/.gemini/extensions/`), parses extension manifests, and converts them into native plugins:

```bash
agy plugin import gemini
```

### Import Claude Code plugins

Imports all enabled user-scope Claude Code plugins from `~/.claude/plugins/`:

```bash
# Import all enabled user-scope Claude Code plugins
agy plugin import claude

# Verify imported plugins and component counts
agy plugin list
```

Import options:

> **Warning**: `--force` re-imports plugins that were already imported earlier, which can replace the previously imported copies.

```bash
# Import a single local Claude Code plugin directory
agy plugin import /path/to/my-claude-plugin

# Re-import plugins that were already imported earlier
agy plugin import claude --force

# Import from both Claude Code and Gemini CLI in one command
agy plugin import
```

### Import every supported source at once

```bash
agy plugin import
```

### Reverse a migrated plugin

Pause the plugin, or remove it completely:

> **Warning**: `agy plugin uninstall` removes the migrated plugin's files and configuration.

```text
agy plugin disable <plugin-name>
agy plugin uninstall <plugin-name>
```

### Bring over other tools' settings in the App

The built-in App skill imports MCP servers, skills, rules, and instructions from Claude Code, Codex, and Cursor into one reversible plugin:

```text
/migrate-agent-settings
```

### Convert a workflow to a skill

Create the skill folder (workspace skill):

```bash
mkdir -p .agents/skills/deploy-staging
```

Or the global skill folder:

```bash
mkdir -p ~/.gemini/config/skills/deploy-staging
```

Move the existing workflow Markdown file to `SKILL.md`:

```bash
mv .agents/workflows/deploy-staging.md .agents/skills/deploy-staging/SKILL.md
```

### Update a legacy remote MCP definition

Gemini CLI declared servers inline in `~/.gemini/settings.json`; Antigravity uses `~/.gemini/config/mcp_config.json` (global) or `.agents/mcp_config.json` (workspace) and the `serverUrl` key instead of `url` or `httpUrl`:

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

### Export a Firebase Studio workspace

```bash
npx firebase-tools@latest studio:export <path>
```

## Notes

- Adapted from the official docs: the Gemini CLI migration page puts `"AUTH_TOKEN": "secure_alpha_token"` under `env` for a remote `serverUrl` server, but the MCP configuration page defines `env` as environment variables for local `stdio` server processes and `headers` as the HTTP headers sent with remote `serverUrl` connections, so the example uses `headers`. Keep real tokens out of committed workspace files.
- Gemini CLI workspace skills move from `.gemini/skills/` to `.agents/skills/`; the source tells you to rename or relocate the folder manually and gives no command. `.agents/skills/` is also where `npx skills add` places skills for Codex and OpenCode (see this skill's `SKILL.md`), so skills there can be read by those tools as well.
- `GEMINI.md`, `AGENTS.md`, and `~/.gemini/GEMINI.md` context files need no changes.
- `studio:export` is optimized for Next.js, Flutter, and Angular workspaces; other types may not migrate fully.
- The Cursor and Codex migration guides in the source use the App-side `/migrate-agent-settings` flow and contain no separate shell commands.
- `AUTH_TOKEN` above is a source placeholder; do not commit real tokens.
- Source: https://antigravity.google/docs/cli/gcli-migration (retrieved 2026-12-07); https://antigravity.google/docs/migration/claude-code, https://antigravity.google/docs/plugins, https://antigravity.google/docs/migration/workflows-to-skills, https://antigravity.google/docs/firebase-studio-migration (retrieved 2026-12-07)

## Related

- [Gemini CLI migration](../references/migration/gemini-cli-migration.md)
- [Import from Claude Code](../references/migration/import-from-claude-code.md)
- [Workflows to skills](../references/migration/workflows-to-skills.md)
- [Plugins](./cli-plugins.md)
