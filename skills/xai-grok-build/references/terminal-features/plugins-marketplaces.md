---
source: https://docs.grok.com/build/features/skills-plugins-marketplaces
---

# Plugins and marketplaces

Plugins extend Grok with additional skills, agents, hooks, MCP servers, and LSP servers. This page covers the Terminal UI; the Agents Window has its own pages.

## Signature / Usage

Grok loads plugins from:

```text
./.grok/plugins/
~/.grok/plugins/
~/.grok/plugins/marketplaces/
--plugin-dir <PATH>
```

Also extra paths under `[plugins] paths` in `~/.grok/config.toml`. `~/.grok/plugins/marketplaces/` holds marketplace installs.

Manage plugins, hooks, skills, and MCP servers from a single extensions modal in the TUI; open it with any of `/plugins`, `/hooks`, `/skills`, or `/mcps`.

## Options / Props

### Hook discovery

| Location | Notes |
| --- | --- |
| `~/.grok/hooks/` | Extra roots via `~/.grok/hooks-paths` |
| Project `.grok/hooks/` | Requires `/hooks-trust` |
| Enabled plugins | Plugin hooks also receive `GROK_PLUGIN_ROOT` and `GROK_PLUGIN_DATA` in their environment |

## Notes

- Marketplaces: the TUI includes a Marketplace tab for browsing and installing plugins from configured sources. Sources come from `[[marketplace.sources]]` in `~/.grok/config.toml` and `~/.grok/plugins/known_marketplaces.json`.
- For hook events, the JSON format, and the script contract, see the Hooks page.
- Grok automatically reads Claude Code marketplaces and plugins alongside `.grok/`; no extra setup is needed.
- Grok Build plugins and marketplaces are a separate product feature from Claude Code plugins (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill), and OpenCode plugins (opencode-usage / opencode-build skills).
- Source: https://docs.grok.com/build/features/skills-plugins-marketplaces (retrieved 2026-12-07)

## Related

- [Skills](./skills.md)
- [Hooks](./hooks.md)
- [MCP servers](./mcp-servers.md)
