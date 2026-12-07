---
source: https://geminicli.com/docs/reference/configuration
---

# admin

The `admin` category lets administrators restrict YOLO mode, extensions, MCP servers and agent skills.

## Signature / Usage

`admin.mcp.config` is described as "Admin-configured MCP servers (allowlist)". Enterprise Admin Controls, which administrators manage in the Management Console, document this allowlist format for MCP servers; snippet taken from https://geminicli.com/docs/admin/enterprise-controls (Allowlist Format):

```json
{
  "mcpServers": {
    "external-provider": {
      "url": "https://api.mcp-provider.com",
      "type": "sse",
      "trust": true,
      "includeTools": ["toolA", "toolB"],
      "excludeTools": []
    },
    "internal-corp-tool": {
      "url": "https://mcp.internal-tool.corp",
      "type": "http",
      "includeTools": [],
      "excludeTools": ["adminTool"]
    }
  }
}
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
- The configuration reference does not state the object shape of `admin.mcp.config`; the allowlist example above comes from the Enterprise Admin Controls page. In that allowlist, `trust: true` means the server is trusted and tool execution will not require user approval.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [security](./settings-security.md)
- [skills](./settings-skills.md)
- [mcpServers](./settings-mcp-servers.md)
