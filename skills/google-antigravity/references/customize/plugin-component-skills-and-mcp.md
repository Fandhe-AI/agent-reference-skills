---
source: https://antigravity.google/docs/build-plugins#authoring-plugin-components
---

# Plugin components: skills and MCP servers

Author the skills and MCP server definitions bundled in a plugin, including MCP `variables`, OAuth, and Remote Agents compatibility.

## Signature / Usage

```text
skills/
└── deploy-service/
    ├── SKILL.md           # Required: YAML frontmatter and instructions
    ├── scripts/           # Optional: helper scripts (executable 0755)
    ├── references/        # Optional: reference docs read on demand
    └── assets/            # Optional: templates or static files
```

```markdown
---
name: deploy-service
description: >-
  Deploy and verify a service on Acme Cloud. Use when the user asks to
  deploy, roll out, or promote a service to staging or production.
---

## Instructions
1. Run `node scripts/check-credentials.mjs` from this skill directory to
   verify active Acme Cloud credentials.
2. Follow the rollout checklist in `references/rollout-checklist.md`.
```

```json
{
  "mcpServers": {
    "cloud-oauth": {
      "url": "https://mcp.acme.example.com/v1/mcp",
      "oauth": {
        "clientId": "antigravity-marketplace-client"
      }
    },
    "cloud-token": {
      "url": "https://api.acme.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${ACME_API_TOKEN}"
      },
      "variables": [
        {
          "name": "ACME_API_TOKEN",
          "title": "Acme Cloud API Token",
          "description": "Personal access token with read:services and deploy scopes.",
          "link": "https://console.acme.example.com/settings/tokens"
        }
      ]
    },
    "local-helper": {
      "command": "node",
      "args": [
        "${PLUGIN_ROOT}/scripts/mcp-server.mjs",
        "--data-dir",
        "${PLUGIN_DATA}"
      ]
    }
  }
}
```

## Options / Props

Skill frontmatter:

| Frontmatter field | Required | Description |
| --- | --- | --- |
| `name` | **Yes** | Lowercase `kebab-case` identifier (`1–64` characters) that **must match the parent directory name** (`skills/<name>/SKILL.md`). Exposed as `/<name>` in chat. |
| `description` | **Yes** | Explains both **what** the skill does and **when** the agent should trigger it (`1–1,024` characters). |
| `disable-model-invocation` | No | When `true`, prevents automatic model invocation so the skill runs only when invoked explicitly via `/<name>`. Defaults to `false`. |
| `license` / `compatibility` | No | Optional license identifier or environment prerequisites (such as required CLI tools or network access). |

MCP `variables` fields:

| Variable field | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | String | **Yes** | Variable identifier (for example, `"ACME_API_TOKEN"`), interpolated as `${ACME_API_TOKEN}` in `command`, `args`, `env`, `url`, or `headers`. |
| `title` | String | No | Human-readable label shown in the credential setup prompt (defaults to `name`). |
| `description` | String | No | Help text explaining what value to provide and any required token scopes. |
| `link` | String | No | URL opened when the user clicks to create or look up the credential. |

## Notes

- Skills package domain-specific instructions, scripts, and references at `skills/<skill-name>/SKILL.md`. At session startup only each skill's `name` and `description` are loaded; the full body loads on demand or via `/<skill-name>`.
- Source contradiction (kept verbatim): here `name` is required and must match the parent directory name, while the main skills page lists `name` as optional (defaults to the folder name). See agent-skills.md.
- MCP servers: defined with the standard `mcpServers` object in `<plugin-root>/mcp_config.json`; each server key is namespaced at runtime as `<plugin-name>_<server-key>`. Prefer remote HTTPS MCP endpoints or cross-platform Node.js scripts (`"command": "node"`) so the plugin works across macOS, Linux, and Windows.
- Declare `variables` inside a server entry (`mcpServers.<server>.variables`) to prompt users for API keys in a setup dialog before enabling the plugin, or configure `oauth` for browser-based sign-in. When a plugin declares MCP `variables`, installing it via `agy plugin install` leaves it disabled (`It is disabled until its MCP servers are configured: open /plugin and turn it on to fill them in.`) and `agy plugin enable <name>` prompts for the variables; plugins that declare only `oauth` install enabled and prompt for browser sign-in when the server connects.
- Remote Agents compatibility: Remote Agents run in an isolated, headless environment and cannot complete interactive local browser logins inside a CLI or `stdio` process; ship a hosted HTTPS MCP server with OAuth or user-prompted header `variables`, or ensure any CLI tool accepts credentials via an environment variable.
- OAuth for local surfaces and Remote Agents: with open Dynamic Client Registration (RFC 7591) no manual allowlisting is needed (Antigravity registers `Google Antigravity` locally and `Google Antigravity Remote` on Remote Agents); with a redirect URI allowlist or no DCR, register both `https://antigravity.google/oauth-callback` and `https://antigravity.google.com/oauth/callback`. For public PKCE clients declare `oauth.clientId` in `mcp_config.json`; for confidential clients do not commit a plaintext `clientSecret` in a published plugin's `mcp_config.json`; share pre-registered credentials through the Antigravity Marketplace partner intake form or your Google partner contact. Client ID Metadata Documents are supported on local surfaces but not by Remote Agents (see mcp-oauth.md).
- Bundled MCP servers appear in the **MCP** tab of the plugin detail page. To attach interactive HTML views to a plugin's MCP tools, see mcp-apps.md.
- Antigravity plugin skills and MCP definitions are distinct from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli) equivalents.
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-07)

## Related

- [plugin-manifest.md](./plugin-manifest.md)
- [plugin-component-agents-rules-hooks.md](./plugin-component-agents-rules-hooks.md)
- [mcp-config.md](./mcp-config.md)
- [mcp-oauth.md](./mcp-oauth.md)
- [agent-skills.md](./agent-skills.md)
