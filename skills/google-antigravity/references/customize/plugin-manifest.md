---
source: https://antigravity.google/docs/build-plugins#manifest-file-pluginjson
---

# Plugin manifest (plugin.json), JSON schema, and path variables

The required `plugin.json` manifest fields, the official JSON schema, supported components, and `${PLUGIN_ROOT}` / `${PLUGIN_DATA}` variables.

## Signature / Usage

```json
{
  "$schema": "https://antigravity.google/schemas/v1/plugin.json",
  "name": "acme-cloud",
  "displayName": "Acme Cloud",
  "version": "1.2.0",
  "description": "Deploy and monitor Acme Cloud services in Antigravity.",
  "logo": "assets/logo.svg",
  "suggestedPrompts": [
    "List my failing Acme Cloud deployments from the last 24 hours",
    "Create a staging environment for the current branch",
    "Audit our Acme Cloud IAM policies for overly broad permissions"
  ],
  "author": {
    "name": "Acme Corp",
    "url": "https://acme.example.com"
  },
  "homepage": "https://docs.acme.example.com/antigravity-plugin",
  "repository": "https://github.com/acme/acme-antigravity-plugin",
  "license": "Apache-2.0",
  "keywords": ["acme", "cloud", "deployments", "monitoring"]
}
```

```json
"$schema": "https://antigravity.google/schemas/v1/plugin.json"
```

```bash
agy plugin validate --strict ./my-plugin
```

Path variables in an MCP server definition:

```json
{
  "mcpServers": {
    "my-local-mcp-server": {
      "command": "python3",
      "args": ["${PLUGIN_ROOT}/scripts/mcp_server.py"],
      "env": {
        "CACHE_DIR": "${PLUGIN_DATA}/cache"
      }
    }
  }
}
```

Full JSON schema (hosted at `https://antigravity.google/schemas/v1/plugin.json`):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://antigravity.google/schemas/v1/plugin.json",
  "title": "Antigravity plugin manifest",
  "type": "object",
  "required": ["name"],
  "additionalProperties": false,
  "properties": {
    "$schema": { "type": "string" },
    "name": {
      "type": "string",
      "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
    },
    "displayName": { "type": "string" },
    "description": { "type": "string" },
    "version": { "type": "string" },
    "disabled": { "type": "boolean", "default": false },
    "logo": { "type": "string" },
    "suggestedPrompts": {
      "type": "array",
      "items": { "type": "string", "pattern": "\\S" },
      "maxItems": 3
    },
    "skills": {
      "oneOf": [
        { "type": "string", "pattern": "\\S" },
        { "type": "array", "items": { "type": "string", "pattern": "\\S" } }
      ]
    },
    "author": {
      "anyOf": [
        { "type": "string" },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "name": { "type": "string" },
            "email": { "type": "string" },
            "url": { "type": "string" }
          }
        }
      ]
    },
    "homepage": { "type": "string" },
    "repository": { "type": "string" },
    "license": { "type": "string" },
    "keywords": {
      "type": "array",
      "items": { "type": "string" }
    },
    "extensions": {
      "type": "object",
      "additionalProperties": { "type": "object" }
    }
  }
}
```

## Options / Props

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | String | **Yes** (CLI and Marketplace) / Optional (local folders) | The unique, machine-readable lowercase `kebab-case` identifier of the plugin (`^[a-z0-9]+(-[a-z0-9]+)*$`). Required by `agy plugin validate --strict`, `agy plugin install`, and the Marketplace; defaults to the folder name when loaded from a local directory without a `name`. Namespaces bundled MCP servers (`<name>_<server>`). |
| `displayName` | String | **Yes** (Marketplace) / Optional (local) | Human-readable product or brand title shown in Marketplace cards and plugin lists instead of `name` (for example, `"Acme Cloud"`). Omit suffixes like `"Plugin"` or `"MCP"`, and do not prefix with `"Antigravity"`, `"Gemini"`, `"Claude"`, or `"Cursor"`. |
| `description` | String | **Yes** (Marketplace) / Optional (local) | A concise 1–2 sentence summary of the plugin's purpose and capabilities, displayed on Marketplace cards and plugin listings (120–160 characters recommended). |
| `version` | String | **Yes** (Marketplace) / Optional (local) | Plugin version string (`MAJOR.MINOR.PATCH` Semantic Versioning recommended, such as `"1.2.0"`). Increment on every release so installed clients detect updates. |
| `logo` | String | **Yes** (Marketplace) / Optional (local) | Relative path to a bundled 1:1 square icon inside the plugin (`.svg`, `.png`, `.jpg`, `.jpeg`, or `.webp`, `>= 128x128px` with ~10% transparent padding, such as `"assets/logo.svg"`). Must remain legible on both Light and Dark themes. |
| `suggestedPrompts` | String\[\] | Recommended | Up to **3** actionable starter prompts displayed as clickable chips on the plugin detail page. |
| `skills` | String or String\[\] | No | Extra skill directories, relative to `<plugin-root>`, loaded in addition to the default `skills/` folder (for example, `["./extra-skills"]`). Omit when using the default `skills/` directory. |
| `disabled` | Boolean | No | Whether the plugin starts disabled when first installed (`false` by default). User enable or disable choices take precedence. |
| `author` | String or Object | **Yes** (Marketplace) / Optional (local) | Publisher attribution as a string or `{ "name": "Org Name", "url": "https://example.com" }` (`url` must use `https://`). |
| `homepage` | String | Recommended | Public `https://` URL pointing to the plugin's documentation or product landing page. |
| `repository` | String | No | Public `https://` source code repository URL (for example, `"https://github.com/acme/acme-antigravity-plugin"`). |
| `license` | String | Recommended | SPDX license identifier (for example, `"Apache-2.0"`, `"MIT"`, or `"Proprietary"`). |
| `keywords` | String\[\] | Recommended | Lowercase search keywords used for Marketplace search and filtering. |

Supported components (relative to `<plugin-root>`):

| Component | Default path | Purpose |
| --- | --- | --- |
| **Skills** | `skills/<skill-name>/SKILL.md` | Task-specific procedural instructions, scripts, and reference docs loaded on demand or via `/<skill-name>`. |
| **MCP servers** | `mcp_config.json` | Remote HTTPS or local `stdio` Model Context Protocol tool servers, including OAuth and user-prompted credential variables. |
| **Subagents** | `agents/<agent-name>.md` | Specialized custom agents and subagents with dedicated system prompts, model tiers, and tool allowlists. |
| **Rules** | `rules/AGENTS.md` or `rules/<rule-name>.md` | Persistent behavioral constraints, domain guardrails, or glob-scoped coding standards. |
| **Lifecycle hooks** | `hooks.json` | Synchronous shell commands or prompt evaluations that inspect, block, or augment agent lifecycle events and tool calls. |

Plugin path variables:

| Variable | Resolves to |
| --- | --- |
| `${PLUGIN_ROOT}` | The absolute path of the read-only plugin root directory (`~/.gemini/config/plugins/<plugin-name>`). Expanded in `args`, `cwd`, and custom `env` values in MCP server definitions, and automatically exported as `PLUGIN_ROOT` in every plugin MCP server environment. |
| `${PLUGIN_DATA}` | The absolute path of a persistent, writable data directory created for the plugin outside your workspace. Expanded in `args`, `cwd`, and custom `env` values in MCP server definitions, and automatically exported as `PLUGIN_DATA` in every plugin MCP server environment. |
| `${VARIABLE_NAME}` | A user-supplied credential or configuration value declared in `mcpServers.<server>.variables` (expanded in `command`, `args`, `env`, `url`, `headers`, and `oauth`). |

## Notes

- Include the `$schema` key for autocomplete and validation in editors such as VS Code or JetBrains IDEs.
- Installed plugins are unpacked into a read-only plugin directory (`~/.gemini/config/plugins/<plugin-name>`) that is replaced when the plugin updates; use the variables instead of hardcoding absolute paths.
- Inside `SKILL.md`, reference bundled helper scripts and docs with paths relative to the skill directory (such as `scripts/check.mjs` or `references/checklist.md`). Inside `hooks.json`, hook commands run with `<plugin-root>` as their working directory and should use relative paths (such as `node ./scripts/policy.mjs`) rather than `${PLUGIN_ROOT}`.
- The Antigravity plugin manifest is separate from Claude Code's `.claude-plugin/plugin.json` (anthropic-claude-code-extend) and Cursor's `.cursor-plugin/plugin.json`; Codex, OpenCode, and Gemini CLI have their own formats (openai-codex, opencode-usage, google-gemini-cli).
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-07)

## Related

- [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md)
- [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md)
- [plugin-component-agents-rules-hooks.md](./plugin-component-agents-rules-hooks.md)
