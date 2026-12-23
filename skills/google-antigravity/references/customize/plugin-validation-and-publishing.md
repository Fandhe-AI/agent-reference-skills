---
source: https://antigravity.google/docs/build-plugins#validating-and-publishing-plugins
---

# Validating and publishing plugins

Validate a plugin with `agy plugin validate`, handle multi-tool repository warnings in CI, run the pre-publish checklist, submit to the Marketplace, and share deep links.

## Signature / Usage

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

CI without `--strict`:

```bash
agy plugin validate ./my-plugin
```

CI filtering known multi-tool files:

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

Deep links:

```html
<!-- HTML link for partner documentation -->
<a href="antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/my-plugin">
  Open in Antigravity
</a>
```

```bash
# Install a published partner plugin from the Antigravity CLI
agy plugin install my-plugin@antigravity-plugins-partners

# Install a published Google plugin from the Antigravity CLI
agy plugin install my-plugin
```

## Options / Props

Validation severities:

| Severity | Meaning |
| --- | --- |
| **Error** | The loader skips the file or plugin, or the component cannot start or apply. Always exits non-zero. |
| **Warning** | The plugin loads, but a file or field is ignored, falls back to a default, or prevents Marketplace publishing (such as a non-kebab-case `name`, missing `version`, or invalid `logo` path). Exits `0` by default; pass `--strict` to fail on warnings as well. |
| **Note** | Informational details about how the plugin loads (such as MCP `variables` leaving the plugin disabled until configured, or a missing `logo` showing a generic icon). Never fails validation. |

Multi-tool repository files:

| File | Behavior in Antigravity |
| --- | --- |
| `.mcp.json` and `mcp.json` | `.mcp.json` is ignored by Antigravity and excluded when packaging the Marketplace bundle. `mcp.json` is ignored in native plugins (which load from `mcp_config.json`), and is loaded when `plugin.json` declares an Agent Plugins specification (`agent-plugins.org`) `$schema`. |
| `plugin.json` (repository root) | Safely shadowed when `.antigravity-plugin/plugin.json` is present. `.antigravity-plugin/plugin.json` takes precedence at runtime and is promoted to the root `plugin.json` when the Marketplace bundle is built. |
| `AGENTS.md` (repository root) | Safely ignored at the repository root because Antigravity loads plugin rules only from `rules/` (such as `rules/AGENTS.md`). This keeps contributor documentation from being injected into end-user sessions as an active rule. |

Pre-publish checklist:

| Check | Requirement and fix |
| --- | --- |
| **CLI validation** | `agy plugin validate ./my-plugin` exits with `0` errors. Pass `--strict` for standalone plugins, or filter expected other-tool warnings in multi-tool repositories. |
| **Plugin naming & branding** | `name` is lowercase `kebab-case` (`^[a-z0-9]+(-[a-z0-9]+)*$`), and `name` / `displayName` represent your product or service without leading with `"Antigravity"`, `"Gemini"`, `"Claude"`, or `"Cursor"`. |
| **Skill folder names** | Each `SKILL.md` frontmatter `name` matches its parent directory name (`skills/<name>/SKILL.md`). |
| **Rule `globs` format** | `globs` in `rules/<rule>.md` is a comma-separated string (`"**/*.tf, **/*.yaml"`), not a YAML array. |
| **MCP `variables` scope** | `variables` is declared inside `mcpServers.<server>.variables` in `mcp_config.json` (not at the root of `mcp_config.json`), and `PLUGIN_ROOT` / `PLUGIN_DATA` are not duplicated in `"env"`. |
| **Hooks structure & paths** | `<plugin-root>/hooks.json` wraps event arrays in a named hook object, uses relative script paths (`./scripts/...`) rather than `${PLUGIN_ROOT}`, and uses a flat handler array for `Stop`, `SessionStart`, `PreInvocation`, and `PostInvocation`. |
| **Bundled local logo & executables** | `logo` in `plugin.json` points to a bundled 1:1 square file inside the plugin (such as `"assets/logo.svg"`), and helper executables are placed under `scripts/` so they retain `0755` permissions in Marketplace bundles. |
| **OAuth redirect URIs & clients** | Hosted HTTPS MCP plugins using OAuth either support open RFC 7591 Dynamic Client Registration (accepting any `https://` redirect URI), allowlist both `https://antigravity.google/oauth-callback` (local) and `https://antigravity.google.com/oauth/callback` (Remote Agents), or provide a pre-registered OAuth client (never commit a plaintext `clientSecret` in `mcp_config.json`). |

Deep link URLs:

| Destination | Deep link URL |
| --- | --- |
| **Partner plugin detail page** | `antigravity://customizations/marketplaces/antigravity-plugins-partners/plugins/<plugin-name>` |
| **Partner plugin (short link)** | `antigravity://plugin/<plugin-name>?marketplace=antigravity-plugins-partners` |
| **Google plugin detail page** | `antigravity://customizations/marketplaces/antigravity-plugins-official/plugins/<plugin-name>` |
| **Google plugin (short link)** | `antigravity://plugin/<plugin-name>` |
| **Marketplace skill detail page** | `antigravity://customizations/marketplaces/<marketplace>/skills/<skill-name>` |
| **Marketplace browse tab** | `antigravity://customizations/marketplaces` |

## Notes

- `agy plugin validate` reads the plugin with the same loader Antigravity uses. In a single-tool repository it helps catch accidental misconfigurations (for example, naming an MCP configuration `.mcp.json` instead of `mcp_config.json`, or placing a plugin rule at `AGENTS.md` instead of `rules/AGENTS.md`).
- Other tool-specific files that Antigravity does not load from a native plugin (such as a root `GEMINI.md`, `hooks/hooks.json`, or `commands/`) emit similar warnings and can remain in the repository when their Antigravity equivalents (`rules/`, `hooks.json`, and `skills/`) are configured at the plugin root.
- Neither `agy plugin install` nor the Marketplace packaging pipeline blocks on `--strict` warnings for shadowed or other-tool files. For CI in a multi-tool repository, run `agy plugin validate` without `--strict` (fails on errors only), or filter known multi-tool files with `--json`, keeping strict checks on all other warnings.
- Publish: once the plugin passes validation (zero errors and no unresolved warnings on Antigravity files) and includes a complete `plugin.json` (`name`, `displayName`, `description`, `version`, `logo`, `suggestedPrompts`, and `author`), `README.md`, and bundled logo asset, submit it through the Antigravity Marketplace partner intake form (https://forms.gle/2EX5RFYPoJe1UgxR9).
- Replace `<plugin-name>` in deep links with the `name` field of your published `plugin.json`. If a link names an unknown catalog entry, the App falls back to the **Plugins > Marketplace** browse tab. You can also link to the plugin's web card at `https://antigravity.google/docs/marketplace/?plugin=<plugin-name>#browse-marketplace-plugins`.
- Antigravity's Marketplace and plugin validation are separate from the Claude Code, OpenAI Codex, OpenCode, and Gemini CLI plugin ecosystems (anthropic-claude-code-extend, openai-codex, opencode-usage, google-gemini-cli).
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-23)

## Related

- [plugin-cli.md](./plugin-cli.md)
- [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md)
- [marketplace.md](./marketplace.md)
