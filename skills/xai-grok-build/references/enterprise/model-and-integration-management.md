---
source: https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management
---

# Model and integration management

Control which AI models your team can use, manage MCP server trust, and set up integrations with Slack, GitHub, and Linear.

## Signature / Usage

Command-based (stdio) MCP server config; the allowlist matches the full command string, `npx -y @acme/mcp-tool@latest`:

```json
{
  "mcpServers": {
    "my-tool": {
      "command": "npx",
      "args": ["-y", "@acme/mcp-tool@latest"]
    }
  }
}
```

URL-based (HTTP/SSE) MCP server config; the allowlist matches the full URL `https://mcp.acme.com/sse`:

```json
{
  "mcpServers": {
    "acme-tools": {
      "url": "https://mcp.acme.com/sse"
    }
  }
}
```

## Options / Props

### `mcpAllowlist` entries (`~/.cursor/permissions.json`)

`mcpAllowlist` must be a JSON array of strings using `server:tool` syntax.

| Entry | Meaning |
| :---- | :------ |
| `server:tool` | One specific tool on one specific MCP server |
| `server:*` | All tools from one MCP server |
| `*:tool` | One tool name from any MCP server |
| `*:*` | All MCP tools |

### Command-based allowlist patterns

| Allowlist entry | Matches |
|:----------------|:--------|
| `*npx -y @acme/mcp-tool@latest` | `npx` at any path, with these exact arguments |
| `/usr/local/bin/npx -y @acme/mcp-tool@latest` | Only this exact path |
| `*npx -y @acme/*` | Any `@acme`-scoped MCP package |
| `*python */scripts/mcp-server.py*` | A Python server at any matching path, with any trailing arguments |

### URL-based allowlist patterns

| Allowlist entry | Matches |
|:----------------|:--------|
| `https://mcp.acme.com/sse` | This exact URL |
| `https://*.acme.com/*` | Any subdomain and path under `acme.com` |
| `https://mcp.acme.com/*` | Any path on this host |

### Network modes for local command-based (`stdio`) servers

| Network mode | Behavior |
| :----------- | :------- |
| **Allow all** | No egress restrictions. |
| **Allowlist** | Only listed destinations are reachable. |
| **Deny all** | Run the server locally with no outbound network access. |
| **No sandbox** | Run without command or network sandboxing. |

## Notes

- Model access control (Enterprise): configure at **Team Settings → Models** in the team dashboard (turn models on or off under First-party models and Other Models, defaults under Model Defaults, Personal API Keys (BYOK)), and at **Organization → Groups → [group] → Models** to widen access for cohorts. The team baseline can also be managed through the Admin API model access routes and the Organization API.
- Team and group model access combine as a most-permissive union: a model is allowed if the team or any of the user's Organization Groups allows it; a group can't make a model more restrictive. Put strictest defaults on the team. BYOK controls remain on Team Settings → Models only.
- Enterprise model rollout: new models are not immediately enabled for all enterprise teams; Enterprise teams opt in.
- Auto-review uses a background classifier on Gemini 3.5 Flash Lite, with Haiku as fallback. Keep Claude 4.5 Haiku allowed; blocking it can disable Auto-review in the IDE even when team Run Modes includes it. Gemini 3.5 Flash Lite is only available as a model for Auto-review, not for coding agents.
- Bugbot reviews only with models your team allows; if settings block every model Bugbot can use, the review stops and the Bugbot check finishes as `neutral`.
- Voice chat uses the **Enable voice chat** setting in Team Settings rather than the text model allowlist.
- Restrict personal API keys (BYOK): Enterprise teams can prevent members from using their own keys with OpenAI, Anthropic, Azure, AWS Bedrock; all usage goes through Grok Build's included models and usage pool (**Team Settings → Models**).
- MCP trust: servers are designed and implemented by external vendors; review each server's capabilities and permissions (vetted marketplace: https://cursor.com/marketplace). The MCP allowlist is configured under "MCP Configuration" (Enterprise); add each approved server as a command or URL entry with tool controls and network policy. `~/.cursor/permissions.json` can be distributed through MDM for the per-user MCP auto-run allowlist.
- Effective MCP allowlist resolution order: (1) team dashboard or other admin-controlled settings, (2) `~/.cursor/permissions.json`, (3) the MCP allowlist in editor settings and inline **Add to allowlist**. Higher-priority sources replace lower ones; they do not merge. When active, only matching servers can run. A group's rules (Members → Groups) add servers to the team's allowlist for its members; a rule for a server the team already has a rule for, or denies or sets to **Off**, has no effect (except an organization group's rule for that exact server). A Cloud list with no rules allows no MCP server, and group rules don't add to it. Adding a server to the allowlist does not push it to users' machines; distribute through a team marketplace. All entries support `*` wildcards.
- Source inconsistency: the source lists `~/.cursor/permissions.json` in the effective MCP allowlist order and then says "When an allowlist is active, only servers matching an allowlist entry can run." These are two controls with different targets. The admin MCP allowlist (team dashboard "MCP Configuration": command or URL entries, per-server tool controls, network policy, and group rules that add servers) restricts which servers can run. The `mcpAllowlist` in `~/.cursor/permissions.json`, the editor MCP allowlist, and inline **Add to allowlist** are auto-run lists of `server:tool` entries, which the same page and the permissions reference ([MDM deployment](./mdm-deployment.md): "MCP tools that may run without approval") describe as tools that run without an approval prompt. Neither reference describes the auto-run list as blocking unlisted servers, so do not rely on `permissions.json` to keep a server from running: block servers with the admin MCP allowlist, and treat `permissions.json` as the list of tools that skip approval.
- Local list covers local agents in the Agents Window and CLI; Cloud list covers Cloud Agents and Grok Bot. Each rule applies to Local only, Cloud only, or Local and Cloud; **Use one list** makes Cloud Agents follow the Local list. The allowlist doesn't check MCP servers a self-hosted worker loads from its own `mcp.json`. Cloud-run agents (including Agent SDK hosted) follow the Cloud list's tool controls; a tool outside them isn't offered and fails with an error naming the list.
- Per-server tool controls: set per server in the Tools field; leave empty to allow all tools from that server. Remote (URL) servers are restricted to the configured URL entry pattern. Grok Bot's **Apply to MCP servers** switch (Network on the Grok Bot page) is off by default and separate.
- Repository blocklist / allowlist (Enterprise, team **Security** page under **Blocklist / allowlist**): the **Repository list** runs in one mode at a time. Blocklist mode indexes every repository except blocked files; allowlist mode indexes only files matching an allowed repository's patterns (also blocking repositories with no Git remote, unlisted nested clones, and files outside any Git repository; an allowlist with no repositories enforces nothing). Switching modes removes every listed repository and pattern and can't be undone. Entries are repository URLs or URL globs (`*` matches every repository in blocklist mode) with **Block all files** / **Allow all files** or file globs relative to the root (`secrets/**`); a blocked repository with no patterns blocks nothing. Applies to the editor and CLI, not to Cloud Agents, automations, or Bugbot.
- Protected Git scopes: lock a Git organization, group, or namespace to your Grok Build organization so only your teams can use its repositories with Cloud Agents, automations, and Bugbot. Manage from the Integrations tab (https://grok.com/dashboard/integrations); claiming a scope requires a team admin who is also a Git provider admin. Works with cloud and self-hosted GitHub and GitLab.
- Integrations: Slack (mention `@Build` for Cloud Agents; requires permissions to read messages, post responses, access channel metadata), GitHub / GHES / GitLab (read access to repositories and write access to create PRs), Linear (read access to issues and write access to update issue status). Setup pages: https://docs.grok.com/build/agents-window/integrations/slack, `/github`, `/linear`.
- MCP servers, hooks and allowlists here are Grok Build features, distinct from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage). MCP protocol specification: mcp-spec.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/model-and-integration-management (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [Organization groups](./organization-groups.md)
- [Organizations](./organizations.md)
- [Privacy and data governance](./privacy-and-data-governance.md)
- [Security and privacy hardening](./security-hardening.md)
