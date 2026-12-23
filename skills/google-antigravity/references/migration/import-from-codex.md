---
source: https://antigravity.google/docs/migration/codex
---

# Migrate from Codex

Import Codex `config.toml` MCP servers, skills, custom prompts, and global `AGENTS.md` instructions inside the Antigravity App. Reversible and non-destructive.

## Signature / Usage

Antigravity writes your imported Codex settings into one plugin at `~/.gemini/config/plugins/<plugin-name>/` and leaves `~/.codex/` untouched.

1. Start the import in the Antigravity App in any of three ways:
   - From the Home screen: if you selected **Software Engineering** during onboarding, click **Bring over my setup from other Agentic Developer Tools** above the composer.
   - Built-in skill: type `/migrate-agent-settings` in any conversation to run the built-in migration skill.
   - Natural language: ask the agent directly:

   ```prompt
   Import my setup from Codex into Antigravity.
   ```

2. Confirm what to import. The agent inspects `~/.codex/` and lists what it found by count and name (without printing secret values in chat), along with anything that will be skipped. Before writing any files, confirm:
   - Whether to import everything or leave specific items out.
   - What to name the generated plugin (defaults to `migrated-settings`).
3. Finish and configure MCP variables. Antigravity writes `~/.gemini/config/plugins/<plugin-name>/`, validates `plugin.json` and `mcp_config.json`, and returns a direct link to the plugin in **Plugins**.
   - If no variables are needed, the plugin loads automatically and is ready on your next turn.
   - If any migrated MCP server uses `bearer_token_env_var`, `env_http_headers`, or `${VAR}` placeholders, Antigravity declares those entries in `variables` and starts the plugin **disabled**. Open the plugin page, enter the values, and toggle the plugin on.

## Options / Props

### What migrates automatically

The built-in `migrate-agent-settings` skill imports everything below into `~/.gemini/config/plugins/<name>/`.

| Codex source | Destination in plugin | Conversion details |
| --- | --- | --- |
| `~/.codex/config.toml` (`[mcp_servers.<name>]`) | `mcp_config.json` | Maps `command`, `args`, `env`, `cwd`, `url`, `http_headers`, `env_http_headers`, and `bearer_token_env_var` |
| `~/.codex/skills/*/SKILL.md` | `skills/<skill>/SKILL.md` | Copies each skill folder whole, including `scripts/` and `references/` |
| `~/.codex/prompts/*.md` | `skills/<prompt>/SKILL.md` | Converts prompts to `/<name>` skills and rewrites `$ARGUMENTS` / `$1` |
| `~/.codex/AGENTS.md` | `rules/codex.md` | Adds `trigger: always_on` frontmatter (up to 24 KB per rule file) |

### What does not migrate automatically

- Legacy SSE MCP servers: servers pointing to a legacy `/sse` endpoint without Streamable HTTP are flagged during discovery. Update them to Streamable HTTP or bridge them via `npx -y mcp-remote <url>`.
- Project-level `.codex/config.toml` and `AGENTS.override.md`: only the global `~/.codex/config.toml` is read. Add workspace MCP servers to `.agents/mcp_config.json`; Antigravity does not read `AGENTS.override.md`.
- Instruction files larger than 24 KB: Antigravity caps each rule file at 24 KB. If `~/.codex/AGENTS.md` exceeds 24 KB, the agent informs you rather than truncating it so you can split it into smaller rules or skills.
- Name collisions: if a Codex MCP server has the same name as an existing Antigravity server, the migrated entry is prefixed (for example, `codex-github`).

## Notes

- Source: https://antigravity.google/docs/migration/codex (retrieved 2026-12-23)
- Workspace `AGENTS.md` files work automatically: Antigravity natively discovers and loads `AGENTS.md` files inside your open project repositories, so you do not need to migrate per-project `AGENTS.md` files.
- OpenAI Codex (config.toml, skills, prompts, AGENTS.md) is a different product; see the openai-codex skill for its own behavior. The "skills" and "rules" on this page are Antigravity's.
- For MCP conversion details see [codex-mcp-conversion.md](./codex-mcp-conversion.md).
- ### Disable or revert a migration
  - Once created, the migrated plugin works in both the Antigravity App and the Antigravity CLI.
  - Antigravity App: open **Plugins** > **Installed** to inspect, toggle, configure MCP variables, or uninstall `migrated-settings`.
  - Antigravity CLI: run `agy plugin list` to view staged components, `agy plugin disable migrated-settings` to pause it, or `agy plugin uninstall migrated-settings` to remove it.

## Related

- [codex-mcp-conversion.md](./codex-mcp-conversion.md)
- [import-from-claude-code.md](./import-from-claude-code.md)
- [import-from-cursor.md](./import-from-cursor.md)
- [gemini-cli-migration.md](./gemini-cli-migration.md)
