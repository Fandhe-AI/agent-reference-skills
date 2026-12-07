---
source: https://geminicli.com/docs/hooks/writing-hooks
---

# Hooks: Block Secrets

Register a command hook in `.gemini/settings.json` that denies `write_file` / `replace` calls whose content looks like a secret.

## Signature / Usage

`.gemini/hooks/block-secrets.sh` (exit 0 with a structured denial):

```bash
#!/usr/bin/env bash
input=$(cat)

# Extract content being written
content=$(echo "$input" | jq -r '.tool_input.content // .tool_input.new_string // ""')

# Check for secrets
if echo "$content" | grep -qE 'api[_-]?key|password|secret'; then
  # Log to stderr
  echo "Blocked potential secret" >&2

  # Return structured denial to stdout
  cat <<EOF
{
  "decision": "deny",
  "reason": "Security Policy: Potential secret detected in content.",
  "systemMessage": "🔒 Security scanner blocked operation"
}
EOF
  exit 0
fi

# Allow
echo '{"decision": "allow"}'
exit 0
```

Make the script executable (snippet taken from https://geminicli.com/docs/hooks/best-practices):

```bash
chmod +x .gemini/hooks/*.sh
```

`.gemini/settings.json` registration as a `BeforeTool` hook for `write_file` and `replace` (snippet taken from https://geminicli.com/docs/hooks/best-practices):

Adapted (not in the official docs): `$GEMINI_PROJECT_DIR` is wrapped in escaped double quotes so the command still runs when the project path contains spaces.

```json
{
  "hooks": {
    "BeforeTool": [
      {
        "matcher": "write_file|replace",
        "hooks": [
          {
            "name": "secret-scanner",
            "type": "command",
            "command": "\"$GEMINI_PROJECT_DIR\"/.gemini/hooks/block-secrets.sh",
            "description": "Scans code changes for API keys and secrets before writing"
          }
        ]
      }
    ]
  }
}
```

## Notes

- Write logs to `stderr` and only the final JSON to `stdout`.
- Two control strategies: exit `0` with `{"decision": "deny", "reason": "..."}` (structured, recommended), or exit `2` with the message on `stderr` (emergency brake).
- The `grep` pattern is a naive example and will miss many secrets; the script requires `jq`.
- The writing-hooks guide registers its `BeforeToolSelection` intent filter (`filter-tools.js`) in this place; this sample registers `block-secrets.sh` instead, with the `BeforeTool` entry for `write_file|replace` from the hooks best-practices page, so the script above actually runs. The intent filter and its `filter-tools.js` are in the official guide.
- Adapted from the official docs: the best-practices page writes `"command": "$GEMINI_PROJECT_DIR/.gemini/hooks/block-secrets.sh"`; the command string is run by a shell, so the example quotes `$GEMINI_PROJECT_DIR` to keep project paths with spaces as one argument.
- Gemini CLI hooks (events like `BeforeTool`, `AfterAgent`) are a different system from Claude Code hooks, Codex hooks and git hooks.
- Source: https://geminicli.com/docs/hooks/writing-hooks (v0.72.1)
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [Writing hooks](../references/extensions-skills-hooks/writing-hooks.md)
- [Hooks examples](../references/extensions-skills-hooks/hooks-examples.md)
- [Hooks configuration](../references/extensions-skills-hooks/hooks-configuration.md)
