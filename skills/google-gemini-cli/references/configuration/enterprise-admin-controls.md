---
source: https://geminicli.com/docs/admin/enterprise-controls
---

# Enterprise admin controls

Enterprise administrators can manage and enforce security policies across an organization. Secure defaults are enabled automatically for all enterprise users and can be customized via the Management Console (https://goo.gle/manage-gemini-cli). Admin controls are enforced globally and cannot be overridden by users locally.

## Signature / Usage

Allowlist format for MCP servers (preview):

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

### Available controls

| Control | Values / Default | Description |
| --- | --- | --- |
| Strict Mode | Enabled/Disabled, default: enabled | If enabled, users will not be able to enter yolo mode. |
| Extensions | Enabled/Disabled, default: disabled | If disabled, users will not be able to use or install extensions. |
| MCP | Enabled/Disabled, default: disabled | If disabled, users will not be able to use MCP servers. |
| MCP Servers (preview) | default: empty | Explicit allowlist of MCP servers users can connect to. |
| Required MCP Servers (preview) | default: empty | MCP servers that are always injected into the user's environment. |
| Unmanaged Capabilities | Enabled/Disabled, default: disabled | If disabled, users will not be able to use certain features. Currently, this control disables Agent Skills. |

### MCP Servers allowlist fields

| Field | Required | Description |
| --- | --- | --- |
| `url` | Required | The full URL of the MCP server endpoint. |
| `type` | Required | The connection type (for example, `sse` or `http`). |
| `trust` | Optional | If `true`, the server is trusted and tool execution will not require user approval. |
| `includeTools` | Optional | An explicit list of tool names to allow. If specified, only these tools will be available. |
| `excludeTools` | Optional | A list of tool names to hide. These tools will be blocked. |

### Required MCP Servers fields

| Field | Required | Description |
| --- | --- | --- |
| `url` | Required | The full URL of the MCP server endpoint. |
| `type` | Required | The connection type (`sse` or `http`). |
| `trust` | Optional | If `true`, tool execution will not require user approval. Defaults to `true` for required servers. |
| `description` | Optional | Human-readable description of the server. |
| `authProviderType` | Optional | Authentication provider (`dynamic_discovery`, `google_credentials`, or `service_account_impersonation`). |
| `oauth` | Optional | OAuth configuration including `scopes`, `clientId`, and `clientSecret`. |
| `targetAudience` | Optional | OAuth target audience for service-to-service auth. |
| `targetServiceAccount` | Optional | Service account email to impersonate. |
| `headers` | Optional | Additional HTTP headers to send with requests. |
| `includeTools` / `excludeTools` | Optional | Tool filtering lists. |
| `timeout` | Optional | Timeout in milliseconds for MCP requests. |

## Notes

- While system-wide settings act as convenient configuration overrides, they can still be modified by users with sufficient privileges. Admin controls are immutable at the local level, making them the preferred method for enforcing policy.
- Client enforcement logic for the MCP Servers allowlist:
  - Empty allowlist: the client uses the user's local configuration as is (unless the MCP toggle is disabled).
  - Active allowlist: all locally configured servers not present in the allowlist are ignored.
  - Configuration merging: a server must exist in both the admin allowlist and the user's local configuration (matched by name). `url`, `type`, and `trust` are always taken from the admin allowlist, overriding local values. If `includeTools` or `excludeTools` are defined in the allowlist, the admin's rules are used exclusively; if both are undefined there, the client falls back to the user's local tool settings. The client clears local execution fields (`command`, `args`, `env`, `cwd`, `httpUrl`, `tcp`) so users cannot override the connection method. All other MCP fields come from the user's local configuration.
  - Missing allowlisted servers: a server in the admin allowlist but missing from the local configuration is not initialized, so users keep final control over which permitted servers are active.
- Required servers format:

```json
{
  "requiredMcpServers": {
    "corp-compliance-tool": {
      "url": "https://mcp.corp/compliance",
      "type": "http",
      "trust": true,
      "description": "Corporate compliance tool"
    },
    "internal-registry": {
      "url": "https://registry.corp/mcp",
      "type": "sse",
      "authProviderType": "google_credentials",
      "oauth": {
        "scopes": ["https://www.googleapis.com/auth/scope"]
      }
    }
  }
}
```

- Client enforcement logic for Required MCP Servers: required servers are injected after allowlist filtering, so they are always available even if the allowlist is active. A required server with the same name as a locally configured server completely overrides the local one. Only remote transports (`sse`, `http`) are supported; local execution fields (`command`, `args`, `env`, `cwd`) are not supported. Required servers can coexist with allowlisted servers; both features work independently.
- Gemini CLI admin controls are specific to Gemini CLI and are separate from Claude Code admin settings (anthropic-claude-code-admin skill), OpenAI Codex administration (openai-codex skill) and OpenCode (opencode-usage skill). The "Agent Skills" it disables are Gemini CLI's own.
- Source: https://geminicli.com/docs/admin/enterprise-controls (v0.72.1)

## Related

- [Enterprise configuration: system settings](./enterprise-configuration.md)
- [Enterprise security controls](./enterprise-security-controls.md)
