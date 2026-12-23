---
source: https://antigravity.google/docs/build-plugins#quickstart-create-your-first-plugin
---

# Build plugins: quickstart and directory structure

Create a working plugin with a custom skill, validate it locally, and understand the plugin directory layout.

## Signature / Usage

```bash
mkdir -p my-first-plugin/skills/hello
```

`my-first-plugin/plugin.json`:

```json
{
  "$schema": "https://antigravity.google/schemas/v1/plugin.json",
  "name": "my-first-plugin",
  "displayName": "My First Plugin",
  "version": "1.0.0",
  "description": "Starter plugin that greets the user in Antigravity.",
  "suggestedPrompts": [
    "Greet me and explain how this plugin is structured"
  ]
}
```

`my-first-plugin/skills/hello/SKILL.md`:

```markdown
---
name: hello
description: >-
  Greet the user warmly and explain how this plugin works. Use when
  the user asks for a greeting or wants to test my-first-plugin.
---

Greet the user by name if known, confirm that `my-first-plugin` is
active, and briefly summarize the components an Antigravity plugin
can bundle (skills, MCP servers, subagents, rules, and hooks).
```

```bash
# Validate plugin.json, MCP servers, and component discovery
agy plugin validate --strict ./my-first-plugin

# Install the plugin into your local Antigravity environment
agy plugin install ./my-first-plugin

# Verify the plugin is installed and enabled
agy plugin list
```

Directory structure:

```text
plugins/<plugin-name>/
├── plugin.json               # Required manifest (or .antigravity-plugin/plugin.json)
├── README.md                 # Optional pre-install documentation in Marketplace UI
├── assets/                   # Optional visual assets (for example, assets/logo.svg)
│   └── logo.svg
├── scripts/                  # Optional helper scripts (executable 0755 in Marketplace bundles)
├── mcp_config.json           # Optional MCP server definitions
├── hooks.json                # Optional lifecycle hooks definition
├── skills/                   # Optional skills directory
│   └── <skill-name>/
│       ├── SKILL.md          # Required skill instructions and YAML frontmatter
│       ├── scripts/          # Optional skill-scoped helper scripts (executable 0755)
│       └── references/       # Optional reference docs loaded on demand
├── agents/                   # Optional custom agent and subagent templates
│   └── <agent-name>.md
├── rules/                    # Optional rules directory
│   ├── AGENTS.md             # Optional always-on plugin rule
│   └── <rule-name>.md        # Optional frontmatter-configured rule
├── themes/                   # Optional Antigravity App UI theme definitions
│   └── <theme-id>.json       # JSONC palette, syntax, and wallpaper config
└── sidecars/                 # Optional background sidecars (Antigravity App only)
    └── <sidecar-name>/
        └── sidecar.json
```

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Once installed, invoke `/hello` in chat, or click the starter prompt chip on the plugin's detail page under **Plugins > Installed**.
- Manifest location: place `plugin.json` at `<plugin-root>/plugin.json` for standalone plugins, or inside `<plugin-root>/.antigravity-plugin/plugin.json` for multi-provider repositories that also ship `.claude-plugin/plugin.json` or `.cursor-plugin/plugin.json` (`.antigravity-plugin/plugin.json` takes precedence over root `plugin.json`). Keep component directories (`skills/`, `agents/`, `rules/`, `themes/`, `sidecars/`, `scripts/`, `mcp_config.json`, and `hooks.json`) at `<plugin-root>`.
- Include a `README.md` at `<plugin-root>/README.md` (or `.antigravity-plugin/README.md`) to document setup prerequisites, included tools, and example workflows in the Marketplace detail view before installation.
- Antigravity plugins are distinct from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), OpenCode plugins (opencode-usage), and Gemini CLI extensions (google-gemini-cli), though multi-provider repositories can ship several manifests side by side.
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-23)

## Related

- [themes-app.md](./themes-app.md)
- [plugin-manifest.md](./plugin-manifest.md)
- [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md)
- [plugin-validation-and-publishing.md](./plugin-validation-and-publishing.md)
