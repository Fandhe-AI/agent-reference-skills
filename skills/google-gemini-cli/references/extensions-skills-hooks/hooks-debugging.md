---
source: https://geminicli.com/docs/hooks/best-practices#debugging
---

# Debugging hooks

Strict JSON rule, file logging, stderr, independent testing, exit codes, telemetry, and the hook panel.

## Signature / Usage

Good (stdout JSON only, logs to stderr):

```bash
#!/bin/bash
echo "Starting check..." >&2  # <--- Redirect to stderr
echo '{"decision": "allow"}'

```

Log to files:

```bash
#!/usr/bin/env bash
LOG_FILE=".gemini/hooks/debug.log"

# Log with timestamp
log() {
  echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG_FILE"
}

input=$(cat)
log "Received input: ${input:0:100}..."

# Hook logic here

log "Hook completed successfully"
# Always output valid JSON to stdout at the end, even if just empty
echo "{}"

```

Use stderr for errors:

```javascript
try {
  const result = dangerousOperation();
  console.log(JSON.stringify({ result }));
} catch (error) {
  // Write the error description to stderr so the user/agent sees it
  console.error(`Hook error: ${error.message}`);
  process.exit(2); // Blocking error
}
```

Test hooks independently (macOS/Linux):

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

Test hooks independently (Windows PowerShell):

```powershell
# Create test input
@"
{
  "session_id": "test-123",
  "cwd": "C:\\temp\\test",
  "hook_event_name": "BeforeTool",
  "tool_name": "write_file",
  "tool_input": {
    "file_path": "test.txt",
    "content": "Test content"
  }
}
"@ | Out-File -FilePath test-input.json -Encoding utf8

# Test the hook
Get-Content test-input.json | .\.gemini\hooks\my-hook.ps1

# Check exit code
Write-Host "Exit code: $LASTEXITCODE"
```

Check exit codes:

```bash
#!/usr/bin/env bash
set -e

# Hook logic
if process_input; then
  echo '{"decision": "allow"}'
  exit 0
else
  echo "Critical validation failure" >&2
  exit 2
fi

```

Enable telemetry:

```json
{
  "telemetry": {
    "logPrompts": true
  }
}
```

Use hook panel:

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/hooks panel
```

## Notes

- `.gemini/hooks/debug.log` records the first 100 characters of each hook input, which can include prompts or secrets, and it sits inside `.gemini/hooks/`, which the development practices page suggests committing with `git add .gemini/hooks/`. Keep the log out of version control (it is in the `.gitignore` example on that page) and delete it after debugging.
- The most common cause of hook failure is polluting standard output: stdout is for JSON only; stderr is for logs and text.
- Since hooks run in the background, writing to a dedicated log file is often the easiest way to debug complex logic.
- Run hook scripts manually with sample JSON input before hooking them up to the CLI.
- Exit 0: the CLI parses `stdout` for JSON decisions. Exit 2: critical block, `stderr` is the reason; for Agent/Model events this aborts the turn, for Tool events it blocks the tool but the agent continues, for `AfterAgent` it triggers an automatic retry turn. Use `decision: "deny"` (or Exit Code 2) to block a specific action; use `{"continue": false}` to kill the entire agent loop.
- Hook execution is logged when `telemetry.logPrompts` is enabled.
- `/hooks panel` shows execution status and recent output: execution counts, recent successes/failures, error messages, execution timing.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-troubleshooting.md](./hooks-troubleshooting.md)
- [hooks-reference-schema.md](./hooks-reference-schema.md)
