---
source: https://antigravity.google/docs/plugins
---

# Plugin management in the CLI: /plugin and agy plugin

Install, import, list, enable, disable, uninstall, and validate plugins from the CLI TUI or your shell.

## Signature / Usage

Inline commands in the TUI:

```text
/plugin install <plugin-name>@antigravity-plugins-official
/plugin install <plugin-name>@antigravity-plugins-partners
/plugin install <local-path>
/plugin enable <plugin-name>
/plugin disable <plugin-name>
/plugin uninstall <plugin-name>
/plugin list
```

Shell commands:

```bash
# Install a Google plugin (bare name defaults to antigravity-plugins-official)
agy plugin install <plugin-name>
agy plugin install <plugin-name>@antigravity-plugins-official

# Install a partner plugin
agy plugin install <plugin-name>@antigravity-plugins-partners

# Install from a GitHub repository link
agy plugin install https://github.com/<owner>/<repo>

# Install from a local plugin directory
agy plugin install </path/to/local/plugin>
```

```bash
agy plugin import
agy plugin import gemini
agy plugin import claude
```

```bash
# Human-readable summary of installed plugins
agy plugin list

# Machine-readable JSON output with component names and paths
agy plugin list --json
```

```bash
agy plugin disable <plugin_name>
agy plugin enable <plugin_name>
```

```bash
agy plugin uninstall <plugin_name>
```

```bash
agy plugin validate ./my-plugin
agy plugin validate --strict ./my-plugin
agy plugin validate --json ./my-plugin
```

Sample `agy plugin list` output:

```text
Installed plugins:
- firebase (enabled, 1.0.3)
    Source:     antigravity-plugins-official
    Components: 13 skills, 1 agent
- flutter (enabled, 1.0.6)
    Source:     antigravity-plugins-official
    Components: 25 skills, 1 agent, 2 rules, 1 MCP server
- gcalendar (enabled, 0.0.7)
    Source:     antigravity-plugins-official
    Components: 1 skill
```

Sample `agy plugin list --json` output:

```json
[
  {
    "name": "firebase",
    "enabled": true,
    "version": "1.0.3",
    "source": "antigravity-plugins-official",
    "path": "/home/user/.gemini/config/plugins/firebase",
    "skills": [
      "firebase-ai-logic",
      "firebase-app-hosting",
      "firebase-auth-basics",
      "firebase-basics"
    ],
    "agents": [
      "firebase"
    ]
  },
  {
    "name": "gcalendar",
    "enabled": true,
    "version": "0.0.7",
    "source": "antigravity-plugins-official",
    "path": "/home/user/.gemini/config/plugins/gcalendar",
    "skills": [
      "gcalendar"
    ]
  }
]
```

## Notes

- Available on: Antigravity CLI.
- `/plugin` (alias `/plugins`) opens the interactive **Plugins Manager**: browse the marketplace in the **Discover** tab, install from a local directory, or enable, disable, and uninstall in the **Installed** tab. Inline subcommands are `install`, `uninstall`, `enable`, `disable`, and `list`; for Marketplace installs specify `antigravity-plugins-official` for Google plugins or `antigravity-plugins-partners` for partner plugins.
- `agy plugin install` accepts the official Google Marketplace, the partner Marketplace, a GitHub repository URL, or a local directory. Marketplace installs require an active `agy` sign-in session.
- `agy plugin import` migrates existing extensions from `~/.gemini/extensions/` (Gemini CLI) or `~/.claude/plugins/` (Claude Code), or from a specific directory path. See the migration references for MCP servers, skills, subagents, and instruction files.
- `agy plugin list` shows each plugin's enabled or disabled state, version, source, and component counts; `--json` outputs a JSON array with full component names (`skills`, `agents`, `rules`, `mcpServers`, `hooks`) and installation paths.
- `agy plugin validate` validates `plugin.json`, component frontmatter, MCP server and hook configurations, and logo paths; `--strict` treats warnings as errors; `--json` outputs machine-readable findings for CI. For files meant for other tools that Antigravity ignores or shadows, see plugin-validation-and-publishing.md.
- Installed plugin assets are staged in `~/.gemini/config/plugins/<plugin_name>/`.
- `agy plugin import claude` and `agy plugin import gemini` convert from Claude Code (anthropic-claude-code-extend) and Gemini CLI (google-gemini-cli) formats; the plugin systems themselves are separate products.
- Source: https://antigravity.google/docs/plugins (retrieved 2026-12-07)
- CLI 1.6.4: the `/plugin` hooks review step requires pressing `y` (or `Y`) to confirm installing or enabling a plugin; `Enter` and submit shortcuts no longer confirm it. Source: https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.4 (retrieved 2026-12-26).

## Related

- [plugins.md](./plugins.md)
- [marketplace.md](./marketplace.md)
- [plugin-validation-and-publishing.md](./plugin-validation-and-publishing.md)
- [../migration/gemini-cli-migration.md](../migration/gemini-cli-migration.md)
- [../migration/import-from-claude-code.md](../migration/import-from-claude-code.md)
