---
source: https://geminicli.com/docs/reference/configuration
---

# security

Settings under the top-level `security` category of `settings.json`: YOLO mode, "Always allow" options, extension restrictions, folder trust, environment variable redaction and auth.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/hooks/best-practices (Sanitize environment).

```json
{
  "security": {
    "environmentVariableRedaction": {
      "enabled": true,
      "allowed": ["MY_REQUIRED_TOOL_KEY"]
    }
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `security.toolSandboxing` | boolean | `false` | Tool-level sandboxing. Isolates individual tools instead of the entire CLI process. Requires restart: Yes |
| `security.disableYoloMode` | boolean | `false` | Disable YOLO mode, even if enabled by a flag. Requires restart: Yes |
| `security.disableAlwaysAllow` | boolean | `false` | Disable "Always allow" options in tool confirmation dialogs. Requires restart: Yes |
| `security.enablePermanentToolApproval` | boolean | `false` | Enable the "Allow for all future sessions" option in tool confirmation dialogs. |
| `security.autoAddToPolicyByDefault` | boolean | `false` | When enabled, the "Allow for all future sessions" option becomes the default choice for low-risk tools in trusted workspaces. |
| `security.blockGitExtensions` | boolean | `false` | Blocks installing and loading extensions from Git. Requires restart: Yes |
| `security.allowedExtensions` | array | `[]` | List of Regex patterns for allowed extensions. If nonempty, only extensions that match the patterns in this list are allowed. Overrides the blockGitExtensions setting. Requires restart: Yes |
| `security.folderTrust.enabled` | boolean | `true` | Setting to track whether Folder trust is enabled. Requires restart: Yes |
| `security.environmentVariableRedaction.allowed` | array | `[]` | Environment variables to always allow (bypass redaction). Requires restart: Yes |
| `security.environmentVariableRedaction.blocked` | array | `[]` | Environment variables to always redact. Requires restart: Yes |
| `security.environmentVariableRedaction.enabled` | boolean | `false` | Enable redaction of environment variables that may contain secrets. Requires restart: Yes |
| `security.auth.selectedType` | string | `undefined` | The currently selected authentication type. Requires restart: Yes |
| `security.auth.enforcedType` | string | `undefined` | The required auth type. If this does not match the selected auth type, the user will be prompted to re-authenticate. Requires restart: Yes |
| `security.auth.useExternal` | boolean | `undefined` | Whether to use an external authentication flow. Requires restart: Yes |
| `security.enableConseca` | boolean | `false` | Enable the context-aware security checker. This feature uses an LLM to dynamically generate and enforce security policies for tool use based on your prompt, providing an additional layer of protection against unintended actions. Requires restart: Yes |

## Notes

- Source inconsistency: the settings table lists `security.environmentVariableRedaction.allowed` / `.blocked` / `.enabled` (`enabled` defaults to `false`, and the hooks best practices page says environment redaction is currently off by default), while the Environment variable redaction section of the same document says the CLI "automatically redacts" potential secrets and refers to `security.allowedEnvironmentVariables` and `security.blockedEnvironmentVariables`. Both are reproduced as written in the source.
- Source inconsistency: the settings table gives `security.folderTrust.enabled` a default of `true`, while the Trusted Folders page (https://geminicli.com/docs/cli/trusted-folders) says the feature is "**disabled by default**" and must be enabled in user settings. Both are reproduced as written in the source.
- Gemini CLI's security settings are separate from Claude Code permissions (anthropic-claude-code-admin skill), OpenAI Codex approvals / sandbox (openai-codex skill) and OpenCode permissions (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [environment-variable-redaction](./environment-variable-redaction.md)
- [tools](./settings-tools.md)
- [sandboxing](./sandboxing.md)
