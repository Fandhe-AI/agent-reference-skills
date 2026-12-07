---
source: https://geminicli.com/docs/hooks/best-practices#hook-security
---

# Hook security

Threat model, project hook trust, environment redaction, and secure authoring of hooks.

## Signature / Usage

Environment variable redaction:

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

Validate all inputs:

Adapted (not in the official docs): the rejections exit `2` (System Block, `stderr` is the reason) instead of `1`, which the CLI treats as a non-fatal warning and continues.

```bash
#!/usr/bin/env bash
input=$(cat)

# Validate JSON structure
if ! echo "$input" | jq empty 2>/dev/null; then
  echo "Invalid JSON input" >&2
  exit 2
fi

# Validate tool_name explicitly
tool_name=$(echo "$input" | jq -r '.tool_name // empty')
if [[ "$tool_name" != "write_file" && "$tool_name" != "read_file" ]]; then
  echo "Unexpected tool: $tool_name" >&2
  exit 2
fi
```

Use timeouts (`5000` ms = 5 seconds):

Adapted (not in the official docs): removed the `// 5 seconds` comment after `"timeout": 5000`, which is not valid JSON.

```json
{
  "hooks": {
    "BeforeTool": [
      {
        "matcher": "*",
        "hooks": [
          {
            "name": "fast-validator",
            "type": "command",
            "command": "./hooks/validate.sh",
            "timeout": 5000
          }
        ]
      }
    ]
  }
}
```

Limit permissions:

Adapted (not in the official docs): `file_path` is read from `tool_input.file_path` on `stdin` (the source never defines it), the empty `then` branch gets `:` (an `if` branch with only a comment is a bash syntax error), and the rejections exit `2` instead of the non-blocking `1`.

```bash
#!/usr/bin/env bash
input=$(cat)
file_path=$(echo "$input" | jq -r '.tool_input.file_path // empty')

# Don't run as root
if [ "$EUID" -eq 0 ]; then
  echo "Hook should not run as root" >&2
  exit 2
fi

# Check file permissions before writing
if [ -w "$file_path" ]; then
  : # Safe to write
else
  echo "Insufficient permissions" >&2
  exit 2
fi
```

Example: secret scanner:

```javascript
const SECRET_PATTERNS = [
  /api[_-]?key\s*[:=]\s*['"]?[a-zA-Z0-9_-]{20,}['"]?/i,
  /password\s*[:=]\s*['"]?[^\s'"]{8,}['"]?/i,
  /secret\s*[:=]\s*['"]?[a-zA-Z0-9_-]{20,}['"]?/i,
  /AKIA[0-9A-Z]{16}/, // AWS access key
  /ghp_[a-zA-Z0-9]{36}/, // GitHub personal access token
  /sk-[a-zA-Z0-9]{48}/, // OpenAI API key
];

function containsSecret(content) {
  return SECRET_PATTERNS.some((pattern) => pattern.test(content));
}
```

## Options / Props

Threat model (hook source):

| Hook Source | Description |
| --- | --- |
| System | Configured by system administrators (for example, `/etc/gemini-cli/settings.json`, `/Library/...`). Assumed to be the safest. |
| User (`~/.gemini/...`) | Configured by you. You are responsible for ensuring they are safe. |
| Extensions | You explicitly approve and install these. Security depends on the extension source (integrity). |
| Project (`./.gemini/...`) | Untrusted by default. Safest in trusted internal repos; higher risk in third-party/public repos. |

Risks:

| Risk | Description |
| --- | --- |
| Arbitrary Code Execution | Hooks run as your user. They can do anything you can do (delete files, install software). |
| Data Exfiltration | A hook could read your input (prompts), output (code), or environment variables (`GEMINI_API_KEY`) and send them to a remote server. |
| Prompt Injection | Malicious content in a file or web page could trick an LLM into running a tool that triggers a hook in an unexpected way. |

## Notes

- Project hook security flow: (1) Detection: the CLI detects hooks in `.gemini/settings.json`. (2) Identification: a unique identity is generated for each hook based on its `name` and `command`. (3) Warning: if this identity has not been seen before, a warning is displayed. (4) Execution: the hook is executed (unless specific security settings block it). (5) Trust: the hook is marked "trusted" for this project.
- Modification detection: if the `command` string of a project hook changes (for example, by a `git pull`), its identity changes and Gemini CLI treats it as a new, untrusted hook and warns again.
- Verify the source of any project hooks or extensions before enabling them: review open-source hook scripts, trust extension authors, be cautious with obfuscated scripts or compiled binaries.
- Sanitize environment: hooks inherit the environment of the Gemini CLI process, which may include sensitive API keys. Gemini CLI's redaction system (see reference/configuration, environment-variable-redaction) filters variables matching sensitive patterns (for example, `KEY`, `TOKEN`). Environment redaction is currently OFF by default; enabling it is strongly recommended for third-party hooks or sensitive environments. If a hook depends on a blocked variable, explicitly allow it in `settings.json`. System administrators can enforce redaction for all users in the system configuration.
- Authoring: never trust data from hooks without validation (inputs often come from the LLM or user prompts); the default timeout is 60 seconds, set stricter limits for fast hooks; run hooks with minimal permissions.
- Adapted from the official docs: the input-validation and permission examples exit `1` on rejection, but the hooks reference defines exit `2` as System Block and any other non-zero code as a non-fatal warning after which the CLI continues; the examples exit `2`. Alternatively exit `0` with `{"decision": "deny", "reason": "..."}`.
- Corrected from the official docs: the permission example uses `$file_path` without defining it and has a `then` branch containing only a comment (a bash syntax error); the example reads `file_path` from `tool_input.file_path` and adds `:`. `[ -w ]` is false for a file that does not exist yet, so this check also blocks creating new files.
- Corrected from the official docs: the timeout example has a `// 5 seconds` comment inside JSON; the comment is removed.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-configuration.md](./hooks-configuration.md)
- [hooks-privacy.md](./hooks-privacy.md)
