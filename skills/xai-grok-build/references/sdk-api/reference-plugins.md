---
source: https://docs.grok.com/build/agents-window/reference/plugins
---

# Plugins Reference

Reference for building, structuring, and submitting Grok Build plugins. Plugins package rules, skills, agents, commands, MCP servers, and hooks into distributable bundles. This page covers the Agents Window; the Terminal UI uses the `[plugins]` section of `config.toml`.

## Signature / Usage

```text
my-plugin/
├── .cursor-plugin/
│   └── plugin.json        # Required: Grok Build plugin manifest
├── rules/                 # Grok Build rules (.mdc files)
│   ├── coding-standards.mdc
│   └── review-checklist.mdc
├── skills/                # Agent skills
│   └── code-reviewer/
│       └── SKILL.md
├── agents/                # Custom agent configurations
│   └── security-reviewer.md
├── commands/              # Agent-executable commands
│   └── deploy.md
├── hooks/                 # Hook definitions
│   └── hooks.json
├── mcp.json               # MCP server definitions
├── assets/                # Logos and static assets
│   └── logo.svg
├── scripts/               # Hook and utility scripts
│   └── format-code.py
└── README.md
```

```json
{
  "name": "enterprise-plugin",
  "version": "1.2.0",
  "description": "Enterprise development tools with security scanning and compliance checks",
  "author": {
    "name": "ACME DevTools",
    "email": "devtools@acme.com"
  },
  "keywords": ["enterprise", "security", "compliance"],
  "logo": "assets/logo.svg"
}
```

Variables (`.cursor-plugin/plugin.json` and `mcp.json`):

```json
{
  "name": "example-plugin",
  "variables": {
    "type": "object",
    "properties": {
      "API_TOKEN": {
        "type": "string",
        "title": "API token",
        "description": "Bearer token for the example HTTP MCP"
      }
    },
    "required": ["API_TOKEN"]
  }
}
```

```json
{
  "mcpServers": {
    "example-api": {
      "url": "https://mcp.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${API_TOKEN}"
      }
    }
  }
}
```

Hooks (`hooks/hooks.json`):

```json
{
  "hooks": {
    "afterFileEdit": [
      {
        "command": "./scripts/format-code.sh"
      }
    ],
    "beforeShellExecution": [
      {
        "command": "./scripts/validate-shell.sh",
        "matcher": "rm|curl|wget"
      }
    ],
    "sessionEnd": [
      {
        "command": "./scripts/audit.sh"
      }
    ]
  }
}
```

Marketplace manifest (`.cursor-plugin/marketplace.json`):

```json
{
  "name": "my-marketplace",
  "owner": {
    "name": "Your Org",
    "email": "plugins@yourorg.com"
  },
  "metadata": {
    "description": "A collection of developer tool plugins"
  },
  "plugins": [
    {
      "name": "plugin-one",
      "source": "plugin-one",
      "description": "First plugin"
    },
    {
      "name": "plugin-two",
      "source": "plugin-two",
      "description": "Second plugin"
    }
  ]
}
```

Component file formats:

```text
---
description: Prefer const over let for variables that are never reassigned
alwaysApply: true
---

prefer-const: Always use `const` for variables that are never reassigned.
Only use `let` when the variable needs to be reassigned. Never use `var`.
```

```text
---
name: api-designer
description: Design RESTful APIs following OpenAPI 3.0 specification.
  Use when designing new API endpoints, reviewing API contracts,
  or generating API documentation.
---
```

```text
---
name: security-reviewer
description: Security-focused code reviewer that checks for
  vulnerabilities and proven approaches
---
```

```text
---
name: deploy-staging
description: Deploy the current branch to the staging environment
---
```

## Options / Props

### Supported plugin formats

| Format | Manifest location | Components |
| --- | --- | --- |
| Agent Plugins (open standard) | `plugin.json` at the plugin root | Skills, MCP servers |
| Grok Build Plugins | `.cursor-plugin/plugin.json` | Skills, MCP servers, rules, agents, commands, hooks, variables |

### Manifest fields

| Field | Type | Description |
| --- | --- | --- |
| `name` | string (required) | Plugin identifier. Lowercase, kebab-case (alphanumerics, hyphens, and periods). Must start and end with an alphanumeric character. Examples: `my-plugin`, `prompts.chat` |
| `description` | string | Brief plugin description |
| `version` | string | Semantic version (e.g., `1.0.0`) |
| `author` | object | `name` (required), `email` (optional) |
| `homepage` | string | URL to plugin homepage |
| `repository` | string | URL to plugin repository |
| `license` | string | License identifier (e.g., `MIT`) |
| `keywords` | array | Tags for discovery and categorization |
| `logo` | string | Relative path to a logo file in the repo (e.g., `assets/logo.svg`), or an absolute URL. Relative paths resolve to `raw.githubusercontent.com` URLs. |
| `rules` | string or array | Path(s) to rule files or directories |
| `agents` | string or array | Path(s) to agent files or directories |
| `skills` | string or array | Path(s) to skill directories |
| `commands` | string or array | Path(s) to command files or directories |
| `hooks` | string or object | Path to hooks config file, or inline hook config |
| `mcpServers` | string, object, or array | Path to MCP config file, inline MCP server config, or an array of either. Overrides default `mcp.json` discovery. |
| `variables` | object | JSON Schema declaring variable names (tokens, connection strings). Values are set in the dashboard (Plugins, Configure) and substituted into `${VAR}` placeholders. |

### Component discovery

| Component | Default location | How it's discovered |
| --- | --- | --- |
| Skills | `skills/` | Each subdirectory containing a `SKILL.md` file |
| Rules | `rules/` | All `.md`, `.mdc`, or `.markdown` files |
| Agents | `agents/` | All `.md`, `.mdc`, or `.markdown` files |
| Commands | `commands/` | All `.md`, `.mdc`, `.markdown`, or `.txt` files |
| Hooks | `hooks/hooks.json` | Parsed for hook event names |
| MCP Servers | `mcp.json` | Parsed for server entries |
| Root Skill | `SKILL.md` at plugin root | Single-skill plugin (only if no `skills/` dir and no manifest `skills` field) |

### Frontmatter fields

| Component | Field | Type | Description |
| --- | --- | --- | --- |
| Rule | `description` | string | Brief description of what the rule does |
| Rule | `alwaysApply` | boolean | If `true`, rule applies to all files. If `false`, rule is available on request. |
| Rule | `globs` | string or array | File patterns the rule applies to (e.g., `"**/*.ts"`) |
| Skill / Agent / Command | `name` | string | Identifier (lowercase, kebab-case) |
| Skill / Agent / Command | `description` | string | What it does (and for skills, when to use it) |

### Hook events

- Agent hooks: `sessionStart`, `sessionEnd`, `preToolUse`, `postToolUse`, `postToolUseFailure`, `subagentStart`, `subagentStop`, `beforeShellExecution`, `afterShellExecution`, `beforeMCPExecution`, `afterMCPExecution`, `beforeReadFile`, `afterFileEdit`, `beforeSubmitPrompt`, `preCompact`, `stop`, `afterAgentResponse`, `afterAgentThought`
- Tab hooks: `beforeTabFileRead`, `afterTabFileEdit`
- App lifecycle hooks: `workspaceOpen`

### Marketplace manifest fields

| Field | Type | Description |
| --- | --- | --- |
| `name` | string (required) | Marketplace identifier (kebab-case) |
| `owner` | object (required) | `name` (required), `email` (optional) |
| `plugins` | array (required) | Plugin entries. The whole manifest file must be 10 MB or smaller. |
| `metadata` | object | `description`, `version`, `pluginRoot` (prefix path for all plugin sources) |

### Marketplace plugin entry fields

| Field | Type | Description |
| --- | --- | --- |
| `name` | string (required) | Plugin identifier (kebab-case) |
| `source` | string or object | Path to plugin directory, or object with `path` and options |
| `description`, `version`, `author`, `homepage`, `repository`, `license`, `keywords`, `logo` | — | Same as manifest fields |
| `category` | string | Plugin category |
| `tags` | array | Additional tags |
| `skills`, `rules`, `agents`, `commands` | string or array | Path(s) to component files |
| `hooks` | string or object | Path to hooks config or inline config |
| `mcpServers` | string or object | Path to MCP config or inline config |
| `variables` | object | JSON Schema declaring variable names. Prefer `plugin.json`; manifest values take precedence if both are set. |

## Notes

- Grok Build plugins and the open Agent Plugins standard (https://agent-plugins.org, spec at https://github.com/agentplugins/agent-plugins-spec) load side by side. Grok Build does not expand the standard's `${PLUGIN_ROOT}` and `${PLUGIN_DATA}`; use `${CURSOR_PLUGIN_ROOT}` (it also expands `${CLAUDE_PLUGIN_ROOT}`) in `command`, `args`, `env` values and `cwd`. Starter: https://github.com/cursor/plugin-template.
- An explicit manifest field (e.g. `"skills": "./my-skills/"`) replaces folder discovery for that component.
- Variables: the plugin declares names only and never stores secret values; admins set values in the dashboard (Plugins, Configure). Use only `${VAR}` placeholders in `mcp.json` (not shell `${env:...}`); plugin-managed MCP config is read-only in the dashboard. The schema's top level must be `{ "type": "object", "properties": { ... } }`; accepted JSON Schema keywords are `type`, `title`, `description`, `default`, `enum`, `const`, `properties`, `required`, `items`, and common length/numeric constraints.
- Plugin MCP servers appear with a `plugin-` prefix followed by the plugin and server names (e.g. `plugin-my-plugin-postgres`) in approval prompts.
- Marketplace resolution for `"source": "my-plugin"`: the parser looks for `my-plugin/.cursor-plugin/plugin.json`, merges it with the marketplace entry (manifest wins), then runs component discovery inside `my-plugin/`.
- Submission: plugins are reviewed by the Grok Build team; push to a public Git repository and submit the link at https://cursor.com/marketplace/publish. Checklist: valid manifest, unique lowercase kebab-case `name`, clear `description`, valid component files and frontmatter, logo committed and referenced by relative path, `README.md`, Agent Plugins conform to https://agent-plugins.org/schemas, every `${VAR}` declared, manifest paths relative with no `..` or absolute paths, tested locally, multi-plugin repos have `.cursor-plugin/marketplace.json` at the root with unique names.
- Grok Build plugins are distinct from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex) and OpenCode plugins (opencode-usage / opencode-build). The Skills, Rules and Hooks formats shown here are Grok Build's; Agent Skills in Claude Code are covered by anthropic-claude-code-extend.
- Source: https://docs.grok.com/build/agents-window/reference/plugins (retrieved 2026-12-07)

## Related

- [Extension API (vscode.cursor)](./extension-api.md)
- [Third-party hooks](./reference-third-party-hooks.md)
