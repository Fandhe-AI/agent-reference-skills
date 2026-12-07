---
source: https://antigravity.google/docs/plugins
---

# Plugins

Commands to install, list, enable, disable, validate, and remove Antigravity plugins from the CLI (`agy plugin` and the `/plugin` slash command), and to scaffold and publish your own.

## Signature / Usage

### Manage plugins inline from the TUI

Run `/plugin` (alias `/plugins`) in an interactive session to open the Plugins Manager, or use inline subcommands. For Marketplace installs, specify `antigravity-plugins-official` for Google plugins or `antigravity-plugins-partners` for partner plugins:

```text
/plugin install <plugin-name>@antigravity-plugins-official
/plugin install <plugin-name>@antigravity-plugins-partners
/plugin install <local-path>
/plugin enable <plugin-name>
/plugin disable <plugin-name>
/plugin uninstall <plugin-name>
/plugin list
```

### Install a plugin from your shell

Marketplace installs require an active `agy` sign-in session.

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

Concrete examples:

```bash
# Google plugins (bare name defaults to antigravity-plugins-official)
agy plugin install firebase
agy plugin install firebase@antigravity-plugins-official

# Partner plugins
agy plugin install stripe@antigravity-plugins-partners
```

Manage skills packaged as plugins:

```bash
# List installed plugins (pass --json to include bundled skill names and paths)
agy plugin list
agy plugin list --json

# Install a plugin from the official marketplace (defaults to @antigravity-plugins-official)
agy plugin install <plugin-name>

# Install a skill bundle from a GitHub URL or local plugin path
agy plugin install https://github.com/<owner>/<repo>
agy plugin install ./my-skills-plugin
```

### List installed plugins

```bash
# Human-readable summary of installed plugins
agy plugin list

# Machine-readable JSON output with component names and paths
agy plugin list --json
```

### Enable or disable a plugin

```bash
agy plugin disable <plugin_name>
agy plugin enable <plugin_name>
```

### Uninstall a plugin

> **Warning**: This removes the plugin files and cleans up configuration registries.

```bash
agy plugin uninstall <plugin_name>
```

### Validate a plugin directory

`--strict` treats warnings as errors; `--json` outputs machine-readable findings for CI.

```bash
agy plugin validate ./my-plugin
agy plugin validate --strict ./my-plugin
agy plugin validate --json ./my-plugin
```

### Create, validate, and install your first plugin

```bash
mkdir -p my-first-plugin/skills/hello
```

After creating `my-first-plugin/plugin.json` and the `hello` skill (see the build-plugins references):

```bash
# Validate plugin.json, MCP servers, and component discovery
agy plugin validate --strict ./my-first-plugin

# Install the plugin into your local Antigravity environment
agy plugin install ./my-first-plugin

# Verify the plugin is installed and enabled
agy plugin list
```

### Validate before publishing

```bash
# Validate plugin.json, MCP servers, hooks, and component discovery
agy plugin validate ./my-plugin

# Fail on warnings as well as errors (recommended for standalone plugins)
agy plugin validate --strict ./my-plugin

# Print the validation report as machine-readable JSON
agy plugin validate --json ./my-plugin

# Install the local plugin folder into your profile
agy plugin install ./my-plugin

# Inspect discovered components in JSON format
agy plugin list --json
```

### Validate in CI for a multi-tool repository

Fail on any validation error while permitting multi-tool warnings:

```bash
agy plugin validate ./my-plugin
```

Keep strict checks on all other warnings while ignoring known multi-tool files:

```bash
# Exit non-zero on any error, or any warning outside known multi-tool files
agy plugin validate --json ./my-plugin | jq -e '
  .manifest as $manifest |
  [.findings[] | select(
    .severity == "error" or (
      .severity == "warning" and
      (.file != ".mcp.json" and .file != "mcp.json" and .file != "AGENTS.md") and
      (.file != "plugin.json" or $manifest == "plugin.json")
    )
  )] | length == 0
'
```

### Install a published plugin

```bash
# Install a published partner plugin from the Antigravity CLI
agy plugin install my-plugin@antigravity-plugins-partners

# Install a published Google plugin from the Antigravity CLI
agy plugin install my-plugin
```

## Notes

- Plugins are staged under `~/.gemini/config/plugins/<plugin_name>/` (global) or placed in `.agents/plugins/` (workspace). `.agents/` is the Antigravity workspace directory; workspace skills also live in `.agents/skills/`.
- `plugin.json` fields, hooks, rules, and MCP bundling are documented in the references, not repeated here.
- Antigravity plugins are separate from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-build); `agy plugin import claude` converts Claude Code plugins (see `migration.md`).
- Source: https://antigravity.google/docs/plugins (retrieved 2026-12-07); https://antigravity.google/docs/marketplace, https://antigravity.google/docs/skills, https://antigravity.google/docs/build-plugins (retrieved 2026-12-07)

## Related

- [Skill locations](../references/customize/skill-locations.md)
- [CLI flags and subcommands](../references/cli/reference-flags-subcommands.md)
- [Plugin import from Claude Code](../references/migration/claude-code-plugin-import.md)
- [Migration commands](./migration.md)
