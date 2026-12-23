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
| **Sidecars** | `sidecars/<sidecar-name>/sidecar.json` | Background sidecar processes and scheduled automations (Antigravity App only; global plugins only). |

Plugin path variables:

| Variable | Resolves to |
| --- | --- |
| `${PLUGIN_ROOT}` | The absolute path of the read-only plugin root directory (`~/.gemini/config/plugins/<plugin-name>`). Expanded in `args`, `cwd`, and custom `env` values in MCP server definitions, and automatically exported as `PLUGIN_ROOT` in every plugin MCP server environment. |
| `${PLUGIN_DATA}` | The absolute path of a persistent, writable data directory created for the plugin outside your workspace. Expanded in `args`, `cwd`, and custom `env` values in MCP server definitions, and automatically exported as `PLUGIN_DATA` in every plugin MCP server environment. |
| `${VARIABLE_NAME}` | A user-supplied credential or configuration value declared in `mcpServers.<server>.variables` (expanded in `command`, `args`, `env`, `url`, `headers`, and `oauth`). |

### Agent plugins specification (1.0.0 and 1.1.0)

In addition to the native Antigravity plugin format, Antigravity supports portable plugins that follow the open Agent Plugins specification (https://agent-plugins.org/specification) (`agent-plugins.org`). Use this format when you want to distribute a single plugin package across multiple compatible AI coding tools while keeping Antigravity-specific settings isolated in the `com.google.antigravity` namespace.

- **Agent Plugins 1.0.0**: Supported in Antigravity App `v2.29.0` and later and Antigravity CLI `v1.5.9` and later.
- **Agent Plugins 1.1.0** (adds portable `hooks.json`, including `UserPromptSubmit`): Supported in Antigravity App `v2.39.0` and later.

#### Specification `$schema` URLs

Antigravity detects an Agent Plugins package from the `$schema` URL in `plugin.json`. Any `mcp.json` or `hooks.json` in the plugin must declare the matching release version. Plugins declaring an unsupported `agent-plugins.org` schema version are rejected and do not load.

| File | Agent Plugins 1.0.0 `$schema` | Agent Plugins 1.1.0 `$schema` |
| --- | --- | --- |
| `plugin.json` | `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` | `https://agent-plugins.org/schemas/1.1.0/plugin.schema.json` |
| `mcp.json` | `https://agent-plugins.org/schemas/1.0.0/mcp.schema.json` | `https://agent-plugins.org/schemas/1.1.0/mcp.schema.json` |
| `hooks.json` | _(Not supported in 1.0.0)_ | `https://agent-plugins.org/schemas/1.1.0/hooks.schema.json` |

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.1.0/plugin.schema.json",
  "name": "acme-portable",
  "version": "1.0.0",
  "description": "Cross-client Acme Cloud plugin.",
  "extensions": {
    "com.google.antigravity": {}
  }
}
```

When a plugin declares an Agent Plugins `$schema`, skills load only from `skills/<skill-name>/SKILL.md` (the native `plugin.json` `skills` path list is ignored).

#### Portable MCP servers (`mcp.json`) and Antigravity overlays

Agent Plugins packages declare MCP servers in `<plugin-root>/mcp.json` under `mcpServers`. Each server must specify a `type`:

| Transport (`type`) | Supported `mcp.json` fields |
| --- | --- |
| `"stdio"` | `type`, `command`, `args`, `env`, `cwd` |
| `"streamable-http"` | `type`, `url`, `headers` |

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.1.0/mcp.schema.json",
  "mcpServers": {
    "acme-api": {
      "type": "streamable-http",
      "url": "https://mcp.acme.example.com/v1/mcp"
    },
    "acme-local": {
      "type": "stdio",
      "command": "node",
      "args": ["${PLUGIN_ROOT}/scripts/mcp-server.mjs"]
    }
  }
}
```

To configure Antigravity-specific MCP fields that `mcp.json` cannot express, add an overlay file at `<plugin-root>/com.google.antigravity/mcp_config.json` using the same server names as `mcp.json`. Antigravity merges these overlay fields onto the matching `mcp.json` servers:

| Overlay field | Purpose |
| --- | --- |
| `authProviderType` | Selects a built-in authentication provider type for the server. |
| `oauth` | Configures OAuth client metadata (such as `clientId`). |
| `tools`, `enabledTools`, `disabledTools` | Controls which tools from the server are exposed to the agent. |
| `timeoutSeconds` | Sets the per-call request timeout in seconds. |
| `disabled` | Disables the server by default when `true`. |

`mcp.json` remains authoritative for transport fields (`command`, `args`, `url`, and `headers`). Servers listed in `com.google.antigravity/mcp_config.json` that are not declared in `mcp.json` are ignored.

#### Portable hooks (`hooks.json`, 1.1.0)

In Agent Plugins 1.1.0, `<plugin-root>/hooks.json` uses the portable Agent Plugins hooks format (https://agent-plugins.org/plugin-authors/hooks) (`https://agent-plugins.org/schemas/1.1.0/hooks.schema.json`) with a top-level `hooks` object mapping event names to handler arrays. Each handler specifies a `command` (a bare executable name on `PATH` or a `./` path that resolves inside `<plugin-root>`), an optional `args` array, and an optional `extensions` object (ignored by Antigravity). `command` is executed directly rather than as a shell command string, with each `args` entry passed as a separate argument. Antigravity expands `${PLUGIN_ROOT}` and `${PLUGIN_DATA}` only in `args` (not in `command`), exports `PLUGIN_ROOT` and `PLUGIN_DATA` in the environment, sets the working directory to `<plugin-root>`, and applies a `30`\-second timeout.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.1.0/hooks.schema.json",
  "hooks": {
    "UserPromptSubmit": [
      {
        "command": "node",
        "args": ["${PLUGIN_ROOT}/scripts/check-prompt.mjs"]
      }
    ],
    "PreToolUse": [
      {
        "command": "./scripts/guard-tool.sh"
      }
    ]
  }
}
```

Portable hooks use a `snake_case` JSON protocol on `stdin` and `stdout` and apply to all tools for tool events (there is no `matcher` field). `session_id` is always the root conversation ID, including for subagent tool calls. Return empty (or whitespace-only) output for no opinion, or a single JSON object matching one of the event’s result shapes below; unlike native hooks, `{}` is not a valid no-opinion output. Execution errors, non-zero exit codes, timeouts, or invalid JSON fail open (logged and ignored).

| Event | Key `stdin` fields | Supported `stdout` JSON (exit `0`) | Behavior |
| --- | --- | --- | --- |
| `SessionStart` | `hook_event_name`, `session_id`, `cwd` | `{"additional_context": "..."}` | Injects context before the first model call. Does not run for subagents or workflow workers. |
| `UserPromptSubmit` | `hook_event_name`, `session_id`, `cwd`, `prompt` | `{"additional_context": "..."}` or `{"decision": "deny", "reason": "..."}` | Runs before the user message reaches the agent. A denied prompt is never queued or added to the conversation. |
| `PreToolUse` | `hook_event_name`, `session_id`, `cwd`, `tool_use_id`, `tool_name`, `tool_input` | `{"decision": "allow"}` or `{"decision": "deny", "reason": "..."}` | `"allow"` defers to remaining hooks and permission checks; any `"deny"` blocks the tool call and returns every deny reason to the agent. |
| `PostToolUse` | `hook_event_name`, `session_id`, `cwd`, `tool_use_id`, `tool_name`, `tool_input`, `tool_result` | `{"additional_context": "..."}` | Appends context to the tool result shown to the agent (skipped if the tool failed or returned no text). |
| `Stop` | `hook_event_name`, `session_id`, `cwd`, `continuation_active` | `{"decision": "continue", "reason": "..."}` | Keeps the agent running with every returned reason. Runs only on normal completion for top-level conversations. |

> **Note**: Antigravity does not currently send the specification’s optional `tool_profile` field on `PreToolUse` or `PostToolUse` events. Handlers receive the native `tool_name`, `tool_input`, and (for `PostToolUse`) `tool_result` fields.

#### Validating portable plugin packages

`agy plugin validate` detects the 1.0.0 and 1.1.0 `$schema` in `plugin.json` and validates the plugin against the matching specification rules, including:

- Checking `mcp.json` against the declared specification version and validating overlay fields in `com.google.antigravity/mcp_config.json`.
- Validating 1.1.0 portable `hooks.json` files, including `UserPromptSubmit` handlers, command containment rules, invalid arguments, and warnings when a local `./` hook script path does not exist in the plugin.

### Plugin `auth.json` redirect allowlist

Plugins that declare credential providers in `<plugin-root>/auth.json` for sandboxed plugin CLIs can set `additionalAllowedUnauthenticatedHTTPHosts` on a provider entry when the API redirects downloads or asset requests to dynamic hosts (such as per-tenant storage or CDN subdomains) that cannot be listed in `domains`:

```json
{
  "providers": {
    "acme-storage": {
      "type": "oauth2",
      "domains": ["api.acme.example.com"],
      "clis": ["acme"],
      "additionalAllowedUnauthenticatedHTTPHosts": [
        "*.sharepoint.com",
        "downloads.acme-cdn.example.net"
      ]
    }
  }
}
```

| Rule | Behavior |
| --- | --- |
| **Supported host formats** | Bare ASCII hostnames (no scheme, port, path, whitespace, or userinfo) or a single leading `*.` subdomain wildcard with at least two domain labels after `*.` (for example, `"*.sharepoint.com"`). |
| **Public suffix restriction** | Wildcards cannot span a public suffix (for example, `"*.co.uk"` is rejected); specify a registered domain under the suffix instead. |
| **No credential forwarding** | Credentials are never injected or forwarded to hosts in `additionalAllowedUnauthenticatedHTTPHosts`. Only hosts in `domains` receive injected credentials. |
| **Sandbox scoping** | Widens network access only inside the sandbox of the plugin CLIs served by that provider. The main agent sandbox is unchanged, and hosts gated by other plugin CLIs remain denied. |

## Notes

- The manifest lives at `<plugin-root>/plugin.json`, or at `<plugin-root>/.antigravity-plugin/plugin.json` for multi-provider repositories (the latter takes precedence).
- Include the `$schema` key for autocomplete and validation in editors such as VS Code or JetBrains IDEs.
- Installed plugins are unpacked into a read-only plugin directory (`~/.gemini/config/plugins/<plugin-name>`) that is replaced when the plugin updates; use the variables instead of hardcoding absolute paths.
- Inside `SKILL.md`, reference bundled helper scripts and docs with paths relative to the skill directory (such as `scripts/check.mjs` or `references/checklist.md`). Inside `hooks.json`, hook commands run with `<plugin-root>` as their working directory and should use relative paths (such as `node ./scripts/policy.mjs`) rather than `${PLUGIN_ROOT}`.
- The Antigravity plugin manifest is separate from Claude Code's `.claude-plugin/plugin.json` (anthropic-claude-code-extend) and Cursor's `.cursor-plugin/plugin.json`; Codex, OpenCode, and Gemini CLI have their own formats (openai-codex, opencode-usage, google-gemini-cli).
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-23)

## Related

- [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md)
- [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md)
- [plugin-component-agents-rules-hooks.md](./plugin-component-agents-rules-hooks.md)
