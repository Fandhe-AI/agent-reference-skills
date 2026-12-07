---
source: https://antigravity.google/docs/migration/claude-code
---

# Migrate from Claude Code

Import Claude Code MCP servers, skills, slash commands, custom subagents, and `CLAUDE.md` instructions inside the Antigravity App (available on: Antigravity App, Antigravity CLI). Reversible and non-destructive.

## Signature / Usage

Antigravity writes your imported settings into a single plugin at `~/.gemini/config/plugins/<plugin-name>/` and never edits or deletes your existing `~/.claude/` files.

1. Start the import in the Antigravity App in any of three ways:
   - From the Home screen: if you chose **Software Engineering** during onboarding, click **Bring over my setup from other Agentic Developer Tools** above the composer.
   - Built-in skill: type `/migrate-agent-settings` in any conversation to run the built-in migration skill.
   - Natural language: ask the agent directly:

   ```prompt
   Import my setup from Claude Code into Antigravity.
   ```

2. Confirm what to import. The agent scans your Claude Code paths (and your open workspace's `.mcp.json`, if a workspace is open) and presents a summary grouped by category, along with anything it will skip and why. It never prints secret values such as API keys, tokens, or `Authorization` headers in chat. Before writing any files, confirm:
   - Whether to import everything or leave specific items out (for example, workspace-only MCP servers that would otherwise apply globally inside the new plugin).
   - The name for the new plugin (defaults to `migrated-settings`).
3. Finish and configure MCP variables. Antigravity creates `~/.gemini/config/plugins/<plugin-name>/` with `plugin.json`, `mcp_config.json`, `skills/`, `agents/`, and `rules/`, validates the JSON files, and gives you a direct link to the plugin in **Customizations**.
   - If no MCP server declares `variables`, the plugin loads automatically and its skills, rules, agents, and MCP servers are ready on your next turn.
   - If any server declares `${VAR}` placeholders in its `variables` list, the plugin starts **disabled**. Open the plugin page, fill in the requested values, and toggle the plugin on.

## Options / Props

### What migrates automatically

The Antigravity App's built-in `migrate-agent-settings` skill imports everything below into `~/.gemini/config/plugins/<name>/` (except installed `~/.claude/plugins/`, which use the CLI).

| Claude Code source | Destination in plugin | How it imports |
| --- | --- | --- |
| `~/.claude.json` (`mcpServers`) | `mcp_config.json` | Antigravity App (built-in skill) |
| `<workspace>/.mcp.json` | `mcp_config.json` | Antigravity App (built-in skill) |
| `~/.claude/skills/*/SKILL.md` | `skills/<skill>/SKILL.md` | Antigravity App (built-in skill) |
| `~/.claude/commands/*.md` | `skills/<cmd>/SKILL.md` | Antigravity App (built-in skill) |
| `~/.claude/agents/*.md` | `agents/<agent>.md` | Antigravity App (built-in skill) |
| `~/.claude/CLAUDE.md` | `rules/claude.md` | Antigravity App (built-in skill) |
| `~/.claude/plugins/` (optional) | `~/.gemini/config/plugins/<plugin-name>/` | Antigravity CLI (`agy plugin import claude`) |

### How Claude Code files are converted

- Skills (`~/.claude/skills/*/SKILL.md`): copied whole, including `scripts/` and `references/`. Because Antigravity requires `name` and `description` YAML frontmatter on every `SKILL.md`, the migration fills in missing frontmatter automatically.
- Slash commands (`~/.claude/commands/*.md`): converted to skills named after each file so you can still invoke them with `/<name>`. Placeholders such as `$ARGUMENTS` and `$1` are rewritten into natural-language instructions.
- Subagents (`~/.claude/agents/*.md`): preserves the system prompt body, sets `subagent: true` and `mainAgent: false`, drops `model` and `color`, and maps Claude Code tool grants to Antigravity's native tools:

| Claude Code tool | Antigravity tool |
| --- | --- |
| `Read`, `Glob`, `Grep` | `read_file` |
| `Edit`, `MultiEdit` | `edit_file` |
| `Write` | `write_file` |
| `Bash` | `run_command`, `manage_task` |
| `WebSearch`, `WebFetch` | `search_web` |

- Global instructions (`~/.claude/CLAUDE.md`): converted into `rules/claude.md` with `trigger: always_on`. Tool-specific lines that only apply to Claude Code are stripped and reported in the final summary.
- Name collisions: if an imported MCP server or subagent clashes with an existing Antigravity server or built-in agent (`self`, `browser`, `research`, `deepagent`, `review-agent`), Antigravity prefixes it with `claude-` (for example, `claude-github` or `claude-reviewer`).

## Notes

- Source: https://antigravity.google/docs/migration/claude-code (retrieved 2026-12-07)
- Claude Code itself (CLAUDE.md, skills, subagents, hooks, permissions, plugins) is a different product; see the anthropic-claude-code, anthropic-claude-code-extend and anthropic-claude-code-admin skills for its own behavior. The "skills", "subagents" and "plugins" on this page are Antigravity's.
- Hooks and permissions in `~/.claude/settings.json` are not migrated; see [claude-code-not-migrated.md](./claude-code-not-migrated.md).
- Plugins under `~/.claude/plugins/` are imported with the CLI; see [claude-code-plugin-import.md](./claude-code-plugin-import.md).
- ### Disable or revert a migration
  - Antigravity App: open **Customizations** > **Installed**, select your migrated plugin (for example, `migrated-settings`), and toggle it off or uninstall it.
  - Antigravity CLI: run `agy plugin disable <plugin-name>` to pause it, or `agy plugin uninstall <plugin-name>` to remove it completely.

## Related

- [claude-code-plugin-import.md](./claude-code-plugin-import.md)
- [claude-code-not-migrated.md](./claude-code-not-migrated.md)
- [import-from-codex.md](./import-from-codex.md)
- [import-from-cursor.md](./import-from-cursor.md)
- [gemini-cli-migration.md](./gemini-cli-migration.md)
