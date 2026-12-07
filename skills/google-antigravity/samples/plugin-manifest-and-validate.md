---
source: https://antigravity.google/docs/build-plugins
---

# Plugin Manifest and Local Validation

Create a plugin with a `plugin.json` manifest and a skill, then validate and install it locally with `agy plugin`.

## Signature / Usage

Create the directory:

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

Validate and install:

```bash
# Validate plugin.json, MCP servers, and component discovery
agy plugin validate --strict ./my-first-plugin

# Install the plugin into your local Antigravity environment
agy plugin install ./my-first-plugin

# Verify the plugin is installed and enabled
agy plugin list
```

## Notes

- The source shows these blocks inside a numbered list; the list indentation was removed here, and the content is otherwise unchanged.
- `name` must match `^[a-z0-9]+(-[a-z0-9]+)*$`; Marketplace submission additionally requires `displayName`, `description`, `version`, `logo`, and `author`.
- A plugin can also bundle MCP servers (`mcp_config.json`), subagents (`agents/`), rules (`rules/`), and `hooks.json`; installed plugins unpack to `~/.gemini/config/plugins/<plugin-name>`.
- Marketplace publishing steps were not curated in this sample; see the marketplace references.
- These are Antigravity plugins, distinct from Claude Code plugins and OpenCode plugins (see the anthropic-claude-code-extend and opencode-build skills).
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-07)

## Related

- [Plugin quickstart and structure](../references/customize/plugin-quickstart-and-structure.md)
- [Plugin CLI](../references/customize/plugin-cli.md)
- [Plugins](../references/customize/plugins.md)
