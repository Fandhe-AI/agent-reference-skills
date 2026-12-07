---
source: https://geminicli.com/docs/cli/enterprise
---

# Enterprise network, telemetry and authentication

Enterprise patterns for routing traffic through a proxy, sending telemetry for auditing, enforcing an authentication method, and restricting logins to corporate domains.

## Signature / Usage

Enforce the use of Google login for all users with `security.auth.enforcedType` in the system-level `settings.json`:

```json
{
  "security": {
    "auth": {
      "enforcedType": "oauth-personal"
    }
  }
}
```

## Options / Props

| Setting | Description |
| --- | --- |
| `security.auth.enforcedType` | Enforces a specific authentication method for all users. |
| `telemetry.enabled` | Enables telemetry. |
| `telemetry.target` | Telemetry destination (for example, `gcp`). |
| `telemetry.logPrompts` | Set to `false` in an enterprise setting to avoid collecting potentially sensitive prompt content. |
| `telemetry.otlpEndpoint` | OTLP endpoint; if not specified, defaults to `http://localhost:4317`. |
| `advanced.bugCommand.urlTemplate` | Redirects the `/bug` command (for example, to an internal ticketing system). |
| `privacy.usageStatisticsEnabled` | Set to `false` to disable general usage statistics collection. |

## Notes

### Authentication

If a user has a different authentication method configured, they are prompted to switch to the enforced method. In non-interactive mode, the CLI exits with an error if the configured authentication method does not match the enforced one.

### Restricting logins to corporate domains

For enterprises using Google Workspace, you can enforce that users only authenticate with corporate Google accounts. This is a network-level control configured on a proxy server, not within Gemini CLI. It prevents logging in with personal Gmail accounts or other non-corporate Google accounts. See the Google Workspace Admin Help article on blocking access to consumer accounts: https://support.google.com/a/answer/1668854?hl=en#zippy=%2Cstep-choose-a-web-proxy-server%2Cstep-configure-the-network-to-block-certain-accounts

1. Intercept Requests: configure your web proxy to intercept all requests to `google.com`.
2. Add HTTP Header: for each intercepted request, add the `X-GoogApps-Allowed-Domains` HTTP header.
3. Specify Domains: the value is a comma-separated list of your approved Google Workspace domain names.

Example header:

```
X-GoogApps-Allowed-Domains: my-corporate-domain.com, secondary-domain.com
```

When this header is present, Google's authentication service only allows logins from accounts belonging to the specified domains.

### Controlling network access via proxy

Gemini CLI can route outbound traffic through a corporate proxy. This can be set via an environment variable, and can also be enforced for custom tools via the `mcpServers` configuration. Example (for an MCP server):

```json
{
  "mcpServers": {
    "proxied-server": {
      "command": "node",
      "args": ["mcp_server.js"],
      "env": {
        "HTTP_PROXY": "http://proxy.example.com:8080",
        "HTTPS_PROXY": "http://proxy.example.com:8080"
      }
    }
  }
}
```

### Telemetry and auditing

Telemetry data can be sent to a central location to track tool usage and other events. Example: enable telemetry and send it to GCP. Ensure `logPrompts` is `false` in an enterprise setting to avoid collecting potentially sensitive information from user prompts.

```json
{
  "telemetry": {
    "enabled": true,
    "target": "gcp",
    "logPrompts": false
  }
}
```

### Putting it all together: example system `settings.json`

```json
{
  "tools": {
    "sandbox": "docker",
    "core": [
      "ReadFileTool",
      "GlobTool",
      "ShellTool(ls)",
      "ShellTool(cat)",
      "ShellTool(grep)"
    ]
  },
  "mcp": {
    "allowed": ["corp-tools"]
  },
  "mcpServers": {
    "corp-tools": {
      "command": "/opt/gemini-tools/start.sh",
      "timeout": 5000
    }
  },
  "telemetry": {
    "enabled": true,
    "target": "gcp",
    "otlpEndpoint": "https://telemetry-prod.example.com:4317",
    "logPrompts": false
  },
  "advanced": {
    "bugCommand": {
      "urlTemplate": "https://servicedesk.example.com/new-ticket?title={title}&details={info}"
    }
  },
  "privacy": {
    "usageStatisticsEnabled": false
  }
}
```

This configuration:

- Forces all tool execution into a Docker sandbox.
- Strictly uses an allowlist for a small set of safe shell commands and file tools.
- Defines and allows a single corporate MCP server for custom tools.
- Enables telemetry for auditing, without logging prompt content.
- Redirects the `/bug` command to an internal ticketing system.
- Disables general usage statistics collection.

- Gemini CLI telemetry and authentication settings are its own; they are not shared with Claude Code (anthropic-claude-code-admin skill), OpenAI Codex (openai-codex skill) or OpenCode (opencode-usage skill).
- Source: https://geminicli.com/docs/cli/enterprise (v0.72.1)

## Related

- [Enterprise configuration: system settings](./enterprise-configuration.md)
- [Enterprise security controls](./enterprise-security-controls.md)
- [Enterprise admin controls](./enterprise-admin-controls.md)
