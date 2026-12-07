---
source: https://antigravity.google/docs/migration/claude-code
---

# Import Claude Code plugins via CLI

Optional CLI step for importing Claude Code plugins installed under `~/.claude/plugins/` with `agy plugin import`.

## Signature / Usage

You only need this step if you also have Claude Code plugins installed under `~/.claude/plugins/` (including user-scope marketplace installs tracked in `~/.claude/plugins/installed_plugins.json`). Everything else is handled inside the Antigravity App.

```bash
# Import all enabled user-scope Claude Code plugins
agy plugin import claude

# Verify imported plugins and component counts
agy plugin list
```

The official walkthrough imports a `release-tools` plugin from `~/.claude/plugins/`, verifies its converted skills and MCP server with `agy plugin list`, and launches `agy` to invoke the imported `/release-tools:deploy-check` skill from the slash-command menu.

### CLI import options

```bash
# Import a single local Claude Code plugin directory
agy plugin import /path/to/my-claude-plugin

# Re-import plugins that were already imported earlier
agy plugin import claude --force

# Import from both Claude Code and Gemini CLI in one command
agy plugin import
```

## Options / Props

When importing a Claude Code plugin, `agy plugin import claude` automatically converts each component:

| Claude Code plugin component | Result in Antigravity |
| --- | --- |
| `.claude-plugin/plugin.json` | Converted into a native `plugin.json` manifest |
| `skills/` and extra skill folders listed in the manifest's `skills` field | Copied |
| `commands/*.md` | Converted into Antigravity skills |
| `.mcp.json` server definitions | Migrated; `${CLAUDE_PLUGIN_ROOT}` paths are resolved |
| Supported hook events and tool matchers | Translated into `hooks.json` |

## Notes

- Source: https://antigravity.google/docs/migration/claude-code (retrieved 2026-12-07)
- `agy plugin import claude` imports enabled user-scope installs and top-level directories under `~/.claude/plugins/`. Project-scope and local-scope installs are skipped because imported Antigravity plugins apply across all workspaces; pass a plugin's directory path directly if you want to import it globally.
- Claude Code plugins and hooks are a different product's concepts; see the anthropic-claude-code-extend skill for Claude Code itself.
- `agy plugin import` with no argument imports from both Claude Code and Gemini CLI; for the Gemini CLI side see [gemini-cli-migration.md](./gemini-cli-migration.md). For Gemini CLI itself see the google-gemini-cli skill.

## Related

- [import-from-claude-code.md](./import-from-claude-code.md)
- [claude-code-not-migrated.md](./claude-code-not-migrated.md)
- [gemini-cli-migration.md](./gemini-cli-migration.md)
