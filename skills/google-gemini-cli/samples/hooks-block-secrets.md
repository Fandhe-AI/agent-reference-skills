---
source: https://geminicli.com/docs/hooks/writing-hooks
---

# Hooks: Block Secrets and Filter Tools

Register command hooks in `.gemini/settings.json` that deny writes containing secrets and narrow tool selection by intent.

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

`.gemini/settings.json` registration for a `BeforeToolSelection` hook:

```json
{
  "hooks": {
    "BeforeToolSelection": [
      {
        "matcher": "*",
        "hooks": [
          {
            "name": "intent-filter",
            "type": "command",
            "command": "node .gemini/hooks/filter-tools.js"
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
- `BeforeToolSelection` combines matching hooks by union; only `mode: "NONE"` overrides others.
- The `grep` pattern is a naive example and will miss many secrets; the script requires `jq`.
- The `filter-tools.js` script and the `BeforeTool` / `write_file` registration with `security.js` are in the official guide.
- Gemini CLI hooks (events like `BeforeTool`, `AfterAgent`) are a different system from Claude Code hooks, Codex hooks and git hooks.
- Source: https://geminicli.com/docs/hooks/writing-hooks (v0.72.1)

## Related

- [Writing hooks](../references/extensions-skills-hooks/writing-hooks.md)
- [Hooks examples](../references/extensions-skills-hooks/hooks-examples.md)
- [Hooks configuration](../references/extensions-skills-hooks/hooks-configuration.md)
