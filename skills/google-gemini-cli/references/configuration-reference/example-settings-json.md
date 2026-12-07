---
source: https://geminicli.com/docs/reference/configuration
---

# Example settings.json

An example of a `settings.json` file with the nested structure, new as of v0.3.0.

## Signature / Usage

```json
{
  "general": {
    "vimMode": true,
    "preferredEditor": "code",
    "sessionRetention": {
      "enabled": true,
      "maxAge": "30d",
      "maxCount": 100
    }
  },
  "ui": {
    "theme": "GitHub",
    "hideBanner": true,
    "hideTips": false,
    "customWittyPhrases": [
      "You forget a thousand things every day. Make sure this is one of ’em",
      "Connecting to AGI"
    ]
  },
  "tools": {
    "sandbox": "docker",
    "discoveryCommand": "bin/get_tools",
    "callCommand": "bin/call_tool",
    "exclude": ["write_file"]
  },
  "mcpServers": {
    "mainServer": {
      "command": "bin/mcp_server.py"
    },
    "anotherServer": {
      "command": "node",
      "args": ["mcp_server.js", "--verbose"]
    }
  },
  "telemetry": {
    "enabled": true,
    "target": "local",
    "otlpEndpoint": "http://localhost:4317",
    "logPrompts": true
  },
  "privacy": {
    "usageStatisticsEnabled": true
  },
  "model": {
    "name": "gemini-1.5-pro-latest",
    "maxSessionTurns": 10,
    "summarizeToolOutput": {
      "run_shell_command": {
        "tokenBudget": 100
      }
    }
  },
  "context": {
    "fileName": ["CONTEXT.md", "GEMINI.md"],
    "includeDirectories": ["path/to/dir1", "~/path/to/dir2", "../path/to/dir3"],
    "loadFromIncludeDirectories": true,
    "fileFiltering": {
      "respectGitIgnore": false
    }
  },
  "advanced": {
    "excludedEnvVars": ["DEBUG", "DEBUG_MODE", "NODE_ENV"]
  }
}
```

## Notes

- Source inconsistency: the Example `settings.json` sets `"preferredEditor": "code"`, but the settings table lists the allowed values of `general.preferredEditor` as `"vscode"`, `"vscodium"`, `"windsurf"`, `"cursor"`, `"zed"`, `"antigravity"`, `"sublimetext"`, `"lapce"`, `"nova"`, `"bbedit"`, `"vim"`, `"neovim"`, `"emacs"`, `"hx"`, `"emacsclient"` and `"micro"`. The example is reproduced as written in the source.
- Source inconsistency: the Example `settings.json` uses `context.loadFromIncludeDirectories`, but the settings table defines the key as `context.loadMemoryFromIncludeDirectories` (default `false`). The example is reproduced as written in the source.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [settings-files](./settings-files.md)
- [general](./settings-general.md)
- [tools](https://geminicli.com/docs/reference/configuration)
