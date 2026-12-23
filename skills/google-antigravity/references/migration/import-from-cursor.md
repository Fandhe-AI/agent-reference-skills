---
source: https://antigravity.google/docs/migration/cursor
---

# Migrate from Cursor

Import Cursor MCP servers and `.cursor/rules/*.mdc` project rules inside the Antigravity App, or install the Antigravity extension inside Cursor to keep your current editor. Reversible and non-destructive.

## Signature / Usage

Antigravity writes imported Cursor settings into a single plugin at `~/.gemini/config/plugins/<plugin-name>/` and never modifies or deletes your `.cursor/` files.

1. Start the import. Open the Antigravity App (with your project workspace open if you also want to import `.cursor/mcp.json` or `.cursor/rules/*.mdc`) and start the built-in migration in any of three ways:
   - From the Home screen: if you chose **Software Engineering** during onboarding, click **Bring over my setup from other Agentic Developer Tools** above the composer.
   - Built-in skill: type `/migrate-agent-settings` in any conversation to run the built-in migration skill.
   - Natural language: ask the agent directly:

   ```prompt
   Import my setup from Cursor into Antigravity.
   ```

2. Confirm what to import. The agent lists the MCP servers and `.mdc` rules it discovered without printing secret values in chat. If workspace-level `.cursor/mcp.json` or `.cursor/rules/` files are found, the agent notes that placing them in your global plugin applies them across every workspace so you can choose to exclude them or keep them workspace-scoped in `.agents/rules/`. Confirm what you want to import and choose a plugin name (defaults to `migrated-settings`).
3. Finish and configure MCP variables. Antigravity creates `~/.gemini/config/plugins/<plugin-name>/`, validates `plugin.json` and `mcp_config.json`, and gives you a direct link to the plugin in **Plugins**.
   - Cursor `${env:VAR}` placeholders in `headers`, `url`, `args`, or `env` are converted to `${VAR}` with a matching `variables` entry (redundant pass-through entries like `"TOKEN": "${env:TOKEN}"` are dropped so stdio servers inherit from your environment).
   - If no server declares `variables`, the plugin loads automatically and is ready on your next turn. Otherwise, it starts **disabled** until you fill in those values on the plugin page and toggle it on.

## Options / Props

### What migrates automatically

| Cursor source | Destination in plugin | Conversion details |
| --- | --- | --- |
| `~/.cursor/mcp.json` | `mcp_config.json` | Converts stdio and remote `url` servers; rewrites `${env:VAR}` placeholders into plugin `variables` |
| `<workspace>/.cursor/mcp.json` | `mcp_config.json` | Discovered when a workspace is open (agent warns that importing makes it global) |
| `<workspace>/.cursor/rules/*.mdc` | `rules/<rule>.md` | Maps `alwaysApply`, `globs`, and `description` frontmatter to Antigravity rule triggers |

### What does not migrate automatically

- Cursor user rules and settings in its app database: global user rules configured only inside Cursor's UI settings database are not stored in `.cursor/` files and must be copied manually into Rules (`/docs/rules`).
- Cursor skills (`.cursor/skills/` and `~/.cursor/skills/`): copy them to `.agents/skills/<name>/SKILL.md` or `~/.gemini/config/skills/<name>/SKILL.md`.
- Cursor subagents (`.cursor/agents/*.md`) and hooks (`.cursor/hooks.json`): move subagents to `.agents/agents/*.md` or `~/.gemini/config/agents/*.md`, and recreate hooks in `.agents/hooks.json` or `~/.gemini/config/hooks.json`.
- Legacy SSE MCP servers: servers with `"type": "sse"` or a `/sse` URL without Streamable HTTP are flagged during discovery. Switch to Streamable HTTP or use the stdio bridge `npx -y mcp-remote <url>`.
- Rule files larger than 24 KB: each Antigravity rule file has a 24 KB cap; larger `.mdc` files are flagged so you can split them.

## Notes

- Source: https://antigravity.google/docs/migration/cursor (retrieved 2026-12-23)
- Rule frontmatter mapping is in [cursor-mdc-rules-mapping.md](./cursor-mdc-rules-mapping.md).
- ### Disable or revert a migration
  - Antigravity App: open **Plugins** > **Installed**, select your migrated plugin (for example, `migrated-settings`), and toggle it off or uninstall it.
  - Antigravity CLI: run `agy plugin disable <plugin-name>` to pause it, or `agy plugin uninstall <plugin-name>` to remove it completely.
- ### Keep using Cursor with the Antigravity extension
  - If you want to use Antigravity without leaving Cursor, you can install the Antigravity VS Code extension (`/docs/ide/extensions/vscode`) directly inside Cursor (which supports VS Code extensions). The extension shares your `~/.gemini/config/` plugins, rules, skills, and MCP servers with the Antigravity App and Antigravity CLI.

## Related

- [cursor-mdc-rules-mapping.md](./cursor-mdc-rules-mapping.md)
- [import-from-claude-code.md](./import-from-claude-code.md)
- [import-from-codex.md](./import-from-codex.md)
- [gemini-cli-migration.md](./gemini-cli-migration.md)
