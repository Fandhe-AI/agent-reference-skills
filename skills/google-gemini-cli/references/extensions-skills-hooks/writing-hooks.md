---
source: https://geminicli.com/docs/hooks/writing-hooks
---

# Writing hooks: quick start

Create a simple hook that logs all tool executions, and choose between the two exit-code strategies.

## Signature / Usage

macOS/Linux:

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

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path ".gemini\hooks"
@"
# Read hook input from stdin
`$inputJson = `$input | Out-String | ConvertFrom-Json

# Extract tool name
`$toolName = `$inputJson.tool_name

# Log to stderr (visible in terminal if hook fails, or captured in logs)
[Console]::Error.WriteLine("Logging tool: `$toolName")

# Log to file
"[`$(Get-Date -Format 'o')] Tool executed: `$toolName" | Out-File -FilePath ".gemini\tool-log.txt" -Append -Encoding utf8

# Return success with empty JSON
"{}"
"@ | Out-File -FilePath ".gemini\hooks\log-tools.ps1" -Encoding utf8
```

## Options / Props

Exit code strategies:

| Strategy | Exit Code | Implementation | Best For |
| --- | --- | --- | --- |
| Structured (Idiomatic) | `0` | Return a JSON object like `{"decision": "deny", "reason": "..."}`. | Production hooks, custom user feedback, and complex logic. |
| Emergency Brake | `2` | Print the error message to `stderr` and exit. | Simple security gates, script errors, or rapid prototyping. |

## Notes

- Prerequisites: Gemini CLI installed and configured; basic understanding of shell scripting or JavaScript/Node.js; familiarity with JSON for hook input/output.
- Crucial rule: always write logs to `stderr`; write only the final JSON to `stdout`.
- The example uses `jq` to parse JSON; if not installed, use Node.js or Python.
- Packaging as an extension: share hooks across projects by packaging them as a Gemini CLI extension (version control, easy distribution, centralized management).
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/writing-hooks (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-examples.md](./hooks-examples.md)
- [hooks-complete-example.md](./hooks-complete-example.md)
- [hooks-debugging.md](./hooks-debugging.md)
