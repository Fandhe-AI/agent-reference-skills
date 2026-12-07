---
source: https://geminicli.com/docs/reference/configuration
---

# tools

Settings under the top-level `tools` category of `settings.json`: sandbox, shell tool behavior, tool allowlists / exclusions, custom discovery and call commands.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "tools": {
    "sandbox": "docker",
    "discoveryCommand": "bin/get_tools",
    "callCommand": "bin/call_tool",
    "exclude": ["write_file"]
  },
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `tools.sandbox` | string | `undefined` | Legacy full-process sandbox execution environment. Set to a boolean to enable or disable the sandbox, provide a string path to a sandbox profile, or specify an explicit sandbox command (e.g., "docker", "podman", "lxc", "windows-native"). Requires restart: Yes |
| `tools.sandboxAllowedPaths` | array | `[]` | List of additional paths that the sandbox is allowed to access. Requires restart: Yes |
| `tools.sandboxNetworkAccess` | boolean | `false` | Whether the sandbox is allowed to access the network. Requires restart: Yes |
| `tools.shell.enableInteractiveShell` | boolean | `true` | Use node-pty for an interactive shell experience. Fallback to child_process still applies. Requires restart: Yes |
| `tools.shell.backgroundCompletionBehavior` | enum | `"silent"` | Controls what happens when a background shell command finishes. 'silent' (default): quietly exits in background. 'inject': automatically returns output to agent. 'notify': shows brief message in chat. Values: `"silent"`, `"inject"`, `"notify"` |
| `tools.shell.pager` | string | `"cat"` | The pager command to use for shell output. Defaults to `cat`. |
| `tools.shell.showColor` | boolean | `true` | Show color in shell output. |
| `tools.shell.inactivityTimeout` | number | `300` | The maximum time in seconds allowed without output from the shell command. Defaults to 5 minutes. |
| `tools.shell.enableShellOutputEfficiency` | boolean | `true` | Enable shell output efficiency optimizations for better performance. |
| `tools.core` | array | `undefined` | Restrict the set of built-in tools with an allowlist. Match semantics mirror tools.allowed; see the built-in tools documentation for available names. Requires restart: Yes |
| `tools.allowed` | array | `undefined` | Tool names that bypass the confirmation dialog. Useful for trusted commands (for example ["run_shell_command(git)", "run_shell_command(npm test)"]). See shell tool command restrictions for matching details. Requires restart: Yes |
| `tools.confirmationRequired` | array | `undefined` | Tool names that always require user confirmation. Takes precedence over allowed tools and core tool allowlists. Requires restart: Yes |
| `tools.exclude` | array | `undefined` | Tool names to exclude from discovery. Requires restart: Yes |
| `tools.discoveryCommand` | string | `undefined` | Command to run for tool discovery. Requires restart: Yes |
| `tools.callCommand` | string | `undefined` | Defines a custom shell command for invoking discovered tools. The command must take the tool name as the first argument, read JSON arguments from stdin, and emit JSON results on stdout. Requires restart: Yes |
| `tools.useRipgrep` | boolean | `true` | Use ripgrep for file content search instead of the fallback implementation. Provides faster search performance. |
| `tools.truncateToolOutputThreshold` | number | `40000` | Maximum characters to show when truncating large tool outputs. Set to 0 or negative to disable truncation. Requires restart: Yes |
| `tools.disableLLMCorrection` | boolean | `true` | Disable LLM-based error correction for edit tools. When enabled, tools will fail immediately if exact string matches are not found, instead of attempting to self-correct. Requires restart: Yes |

## Notes

- Gemini CLI's tool allowlists and sandbox settings are separate from Claude Code permissions / sandboxing (anthropic-claude-code-admin skill), OpenAI Codex approvals and sandbox (openai-codex skill) and OpenCode permissions (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [sandboxing](./sandboxing.md)
- [security](./settings-security.md)
- [mcp](./settings-mcp.md)
