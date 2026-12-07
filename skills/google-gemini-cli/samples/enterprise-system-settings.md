---
source: https://geminicli.com/docs/cli/enterprise
---

# Enterprise System Settings

Enforce a managed baseline with a system `settings.json`: sandbox, tool allowlist, MCP allowlist, telemetry and enforced auth.

## Signature / Usage

System `settings.json` combining several controls:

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

Enforce Google login and block YOLO mode:

```json
{
  "security": {
    "auth": {
      "enforcedType": "oauth-personal"
    }
  }
}
```

```json
{
  "security": {
    "disableYoloMode": true
  }
}
```

Force the managed settings path with a wrapper script:

```bash
#!/bin/bash

# Enforce the path to the corporate system settings file.
# This ensures that the company's configuration is always applied.
export GEMINI_CLI_SYSTEM_SETTINGS_PATH="/etc/gemini-cli/settings.json"

# Find the original gemini executable.
# This is a simple example; a more robust solution might be needed
# depending on the installation method.
REAL_GEMINI_PATH=$(type -aP gemini | grep -v "^$(type -P gemini)$" | head -n 1)

if [ -z "$REAL_GEMINI_PATH" ]; then
  echo "Error: The original 'gemini' executable was not found." >&2
  exit 1
fi

# Pass all arguments to the real Gemini CLI executable.
exec "$REAL_GEMINI_PATH" "$@"
```

## Notes

- System settings location: Linux `/etc/gemini-cli/settings.json`, macOS `/Library/Application Support/GeminiCli/settings.json`, Windows `C:\ProgramData\gemini-cli\settings.json`; override with `GEMINI_CLI_SYSTEM_SETTINGS_PATH`.
- Precedence: system defaults, user, workspace, then system overrides. Arrays and `mcpServers` objects merge.
- `mcp.allowed` must accompany system `mcpServers`, otherwise users can add their own servers. Lock down the referenced executables to root-owned, non-user-writable files.
- `tools.exclude` (blocklist) is deprecated in favor of the policy engine; allowlisting via `tools.core` is recommended.
- These controls are guardrails against accidental misuse, not a boundary against a user with local admin rights.
- Gemini CLI enterprise settings are separate from Claude Code managed settings and Codex admin config.
- Source: https://geminicli.com/docs/cli/enterprise (v0.72.1)

## Related

- [Enterprise configuration](../references/configuration/enterprise-configuration.md)
- [Enterprise security controls](../references/configuration/enterprise-security-controls.md)
- [Policy engine](../references/reference/policy-engine.md)
