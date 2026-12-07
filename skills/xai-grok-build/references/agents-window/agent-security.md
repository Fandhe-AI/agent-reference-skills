---
source: https://docs.grok.com/build/agents-window/agent/security
---

# Agent security

Grok Build protects users with guardrails that limit what agents can do. By default, sensitive actions require your manual approval; these defaults are recommended to stay enabled.

## Signature / Usage

To enable workspace trust, open your user settings.json file and add:

```json
"security.workspace.trust.enabled": true
```

## Options / Props

### Defaults

| Area | Behavior |
| --- | --- |
| First-party tools | Reading files and searching code don't require approval. Actions that could expose sensitive data require explicit approval. |
| File edits | Agents can modify workspace files without approval, except configuration files (like workspace settings), which need your approval first. Changes save immediately to disk. |
| Terminal commands | Need your approval by default. Configure Run Modes to let trusted calls run. |
| Third-party tools (MCP) | All MCP connections need approval; after approval each tool call still needs individual approval unless pre-approved with an MCP allowlist. |
| Network requests | Tools only make requests to GitHub, direct link retrieval, and web search providers. Agents cannot make arbitrary network requests with default settings. |
| Workspace trust | Supported but disabled by default. When enabled, prompts for normal or restricted mode for new workspaces; restricted mode breaks AI features. |

## Notes

- Use `.cursorignore` (https://docs.grok.com/build/agents-window/reference/ignore-file) to block agent access to specific files. The source text still contains Cursor names.
- Always use version control so you can revert changes. If auto-reload is enabled, agent changes might execute before you can review them.
- Run Modes range from a simple allowlist to the **Auto-review** classifier and are best-effort guardrails rather than a hard security boundary.
- Organizations can enforce workspace trust through MDM solutions.
- Responsible disclosure: email security-reports@cursor.com with details and steps to reproduce. Reports are acknowledged within 5 business days; for critical incidents all users are notified via email.
- Distinct from Claude Code, OpenAI Codex, and OpenCode permission and sandbox models; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/security (retrieved 2026-12-07)
- See also: Run modes (https://docs.grok.com/build/agents-window/agent/security/run-modes)
- See also: MCP (https://docs.grok.com/build/agents-window/mcp)
