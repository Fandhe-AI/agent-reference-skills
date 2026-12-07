---
source: https://geminicli.com/docs/reference/configuration
---

# admin

The `admin` category lets administrators restrict YOLO mode, extensions, MCP servers and agent skills.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (settings key names, inline code).

```text
admin.secureModeEnabled
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `admin.secureModeEnabled` | boolean | `false` | If true, disallows YOLO mode and "Always allow" options from being used. |
| `admin.extensions.enabled` | boolean | `true` | If false, disallows extensions from being installed or used. |
| `admin.mcp.enabled` | boolean | `true` | If false, disallows MCP servers from being used. |
| `admin.mcp.config` | object | `{}` | Admin-configured MCP servers (allowlist). |
| `admin.mcp.requiredConfig` | object | `{}` | Admin-required MCP servers that are always injected. |
| `admin.skills.enabled` | boolean | `true` | If false, disallows agent skills from being used. |

## Notes

- Gemini CLI `admin.*` settings are separate from Claude Code managed settings (anthropic-claude-code-admin skill) and OpenAI Codex administration (openai-codex skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [security](https://geminicli.com/docs/reference/configuration)
- [skills](https://geminicli.com/docs/reference/configuration)
- [mcpServers](./settings-mcp-servers.md)
