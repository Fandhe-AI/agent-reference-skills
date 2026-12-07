---
source: https://geminicli.com/docs/hooks/writing-hooks/
---

# Hooks

Commands for creating and testing hook scripts under `.gemini/hooks/`.

## Signature / Usage

### Create a logging hook script

```bash
mkdir -p .gemini/hooks
cat > .gemini/hooks/log-tools.sh << 'EOF'
#!/usr/bin/env bash
# Read hook input from stdin
input=$(cat)

# Extract tool name (requires jq)
tool_name=$(echo "$input" | jq -r '.tool_name')

# Log to stderr (visible in terminal if hook fails, or captured in logs)
echo "Logging tool: $tool_name" >&2

# Log to file
echo "[$(date)] Tool executed: $tool_name" >> .gemini/tool-log.txt

# Return success (exit 0) with empty JSON
echo "{}"
exit 0
EOF

chmod +x .gemini/hooks/log-tools.sh
```

### Make hook scripts executable

```bash
chmod +x .gemini/hooks/*.sh
chmod +x .gemini/hooks/*.js
```

### Test a hook with sample input

```bash
# Create test input
cat > test-input.json << 'EOF'
{
  "session_id": "test-123",
  "cwd": "/tmp/test",
  "hook_event_name": "BeforeTool",
  "tool_name": "write_file",
  "tool_input": {
    "file_path": "test.txt",
    "content": "Test content"
  }
}
EOF

# Test the hook
cat test-input.json | .gemini/hooks/my-hook.sh

# Check exit code
echo "Exit code: $?"
```

## Notes

- Exit code `0` with a JSON object (for example `{"decision": "deny", "reason": "..."}`) is the structured strategy; exit code `2` with the message on `stderr` is the emergency brake.
- The examples require `jq`. Hooks run arbitrary scripts with your privileges; review them before enabling.
- Hooks in extensions are defined in `hooks/hooks.json`, not in `gemini-extension.json`.
- Gemini CLI hooks differ from Claude Code hooks, OpenAI Codex hooks, OpenCode plugins, and git hooks.
- Source: https://geminicli.com/docs/hooks/writing-hooks/ (v0.72.1); https://geminicli.com/docs/hooks/best-practices/ (v0.72.1)

## Related

- [extensions.md](./extensions.md)
