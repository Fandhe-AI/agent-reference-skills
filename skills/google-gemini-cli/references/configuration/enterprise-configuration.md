---
source: https://geminicli.com/docs/cli/enterprise
---

# Enterprise configuration: system settings

Administrators can enforce a baseline configuration with system-wide settings files (`system-defaults.json` and an overrides `settings.json`) that apply to all users on a machine.

## Signature / Usage

```json
{
  "ui": {
    "theme": "system-enforced-theme"
  },
  "mcpServers": {
    "corp-server": {
      "command": "/usr/local/bin/corp-server-prod"
    }
  },
  "context": {
    "includeDirectories": ["/etc/gemini-cli/global-context"]
  }
}
```

## Options / Props

### Precedence (single-value settings, such as `theme`)

| Order | File | Location |
| --- | --- | --- |
| 1 | System Defaults | `system-defaults.json` |
| 2 | User Settings | `~/.gemini/settings.json` |
| 3 | Workspace Settings | `<project>/.gemini/settings.json` |
| 4 | System Overrides | `settings.json` (final say) |

### System settings file location

| OS | Path |
| --- | --- |
| Linux | `/etc/gemini-cli/settings.json` |
| Windows | `C:\ProgramData\gemini-cli\settings.json` |
| macOS | `/Library/Application Support/GeminiCli/settings.json` |

### Environment variables

| Variable | Description |
| --- | --- |
| `GEMINI_CLI_SYSTEM_SETTINGS_PATH` | Overrides the system settings file path. |
| `GEMINI_CLI_HOME` | Points to a unique directory for a user or job; the CLI creates a `.gemini` folder inside it. |

## Notes

- The patterns in this guide help administrators create a more controlled environment but are not a foolproof security boundary. A determined user with sufficient privileges on their local machine may still circumvent them. They prevent accidental misuse and enforce corporate policy, not defend against a malicious actor with local administrative rights.
- For arrays (`includeDirectories`) and objects (`mcpServers`), values are merged. The system overrides file has the final say for single-value settings. This file should be managed by system administrators and protected with appropriate file permissions.

### Merging example

System defaults `system-defaults.json`:

```json
{
  "ui": {
    "theme": "default-corporate-theme"
  },
  "context": {
    "includeDirectories": ["/etc/gemini-cli/common-context"]
  }
}
```

User `settings.json` (`~/.gemini/settings.json`):

```json
{
  "ui": {
    "theme": "user-preferred-dark-theme"
  },
  "mcpServers": {
    "corp-server": {
      "command": "/usr/local/bin/corp-server-dev"
    },
    "user-tool": {
      "command": "npm start --prefix ~/tools/my-tool"
    }
  },
  "context": {
    "includeDirectories": ["~/gemini-context"]
  }
}
```

Workspace `settings.json` (`<project>/.gemini/settings.json`):

```json
{
  "ui": {
    "theme": "project-specific-light-theme"
  },
  "mcpServers": {
    "project-tool": {
      "command": "npm start"
    }
  },
  "context": {
    "includeDirectories": ["./project-context"]
  }
}
```

System overrides `settings.json` is shown under Signature / Usage (with `theme` `system-enforced-theme`). The final merged configuration:

```json
{
  "ui": {
    "theme": "system-enforced-theme"
  },
  "mcpServers": {
    "corp-server": {
      "command": "/usr/local/bin/corp-server-prod"
    },
    "user-tool": {
      "command": "npm start --prefix ~/tools/my-tool"
    },
    "project-tool": {
      "command": "npm start"
    }
  },
  "context": {
    "includeDirectories": [
      "/etc/gemini-cli/common-context",
      "~/gemini-context",
      "./project-context",
      "/etc/gemini-cli/global-context"
    ]
  }
}
```

- `theme`: the system overrides value is used as it has the highest precedence.
- `mcpServers`: objects are merged. The `corp-server` definition from the system overrides takes precedence over the user's definition. The unique `user-tool` and `project-tool` are included.
- `includeDirectories`: arrays are concatenated in the order System Defaults, User, Workspace, then System Overrides.

### Enforcing system settings with a wrapper script

A user could override `GEMINI_CLI_SYSTEM_SETTINGS_PATH` to point to a different settings file. Enterprises can deploy a wrapper script or alias that always sets the variable to the corporate-controlled path. Create a script named `gemini` in a directory that appears earlier in the user's `PATH` than the actual Gemini CLI binary (for example, `/usr/local/bin/gemini`):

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

The `exec` command replaces the script process with the actual Gemini CLI process, which inherits the environment variable. On Windows, add the variable to the system-wide or user-specific PowerShell profile:

```powershell
Add-Content -Path $PROFILE -Value '$env:GEMINI_CLI_SYSTEM_SETTINGS_PATH="C:\ProgramData\gemini-cli\settings.json"'
```

### User isolation in shared environments

In shared compute environments (like ML experiment runners or shared build servers), isolate Gemini CLI state by overriding the user's home directory. By default configuration and history are stored in `~/.gemini`.

```bash
# Isolate state for a specific job
export GEMINI_CLI_HOME="/tmp/gemini-job-123"
gemini
```

Windows (PowerShell):

```powershell
# Isolate state for a specific job
$env:GEMINI_CLI_HOME="C:\temp\gemini-job-123"
gemini
```

- These system settings apply to Gemini CLI only and are separate from Claude Code managed settings (anthropic-claude-code-admin skill), OpenAI Codex administration (openai-codex skill) and OpenCode policies (opencode-usage skill).
- Source: https://geminicli.com/docs/cli/enterprise (v0.72.1)

## Related

- [Enterprise security controls](./enterprise-security-controls.md)
- [Enterprise network, telemetry and authentication](./enterprise-network-auth.md)
- [Enterprise admin controls](./enterprise-admin-controls.md)
- [Settings command (/settings)](./settings-command.md)
