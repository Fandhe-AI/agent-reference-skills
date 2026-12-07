---
source: https://geminicli.com/docs/reference/configuration
---

# policyPaths / adminPolicyPaths

Top-level settings for loading additional policy files or directories.

## Signature / Usage

`policyPaths` and `adminPolicyPaths` point at additional `.toml` policy files or directories. A policy file contains rules such as the following; snippet taken from https://geminicli.com/docs/reference/policy-engine (Quick start):

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "rm -rf"
decision = "deny"
priority = 100
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `policyPaths` | array | `[]` | Additional policy files or directories to load. Requires restart: Yes |
| `adminPolicyPaths` | array | `[]` | Additional admin policy files or directories to load. Requires restart: Yes |

## Notes

- Gemini CLI policies are unrelated to Claude Code permissions (anthropic-claude-code-admin skill), OpenAI Codex rules (openai-codex skill) and OpenCode permissions (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [Settings files](./settings-files.md)
- [security](./settings-security.md)
