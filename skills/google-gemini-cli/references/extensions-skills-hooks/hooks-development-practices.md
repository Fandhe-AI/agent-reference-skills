---
source: https://geminicli.com/docs/hooks/best-practices#development
---

# Hooks development practices

Start simple, document hooks, parse JSON with libraries, make scripts executable, and use version control.

## Signature / Usage

Start simple:

```bash
#!/usr/bin/env bash
# Simple logging hook to understand input structure
input=$(cat)
echo "$input" >> .gemini/hook-inputs.log
# Always return valid JSON
echo "{}"

```

Use the `description` field:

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

Comments in hook scripts:

```javascript
#!/usr/bin/env node
/**
 * RAG Tool Filter Hook
 *
 * Reduces the tool space by extracting keywords from the user's request.
 *
 * Performance: ~500ms average
 * Dependencies: @google/generative-ai
 */
```

Use JSON libraries (bad vs good):

```bash
# Fragile text parsing
tool_name=$(echo "$input" | grep -oP '"tool_name":\s*"\K[^"]+')

```

```bash
# Robust JSON parsing
tool_name=$(echo "$input" | jq -r '.tool_name')

```

Make scripts executable:

```bash
chmod +x .gemini/hooks/*.sh
chmod +x .gemini/hooks/*.js

```

Version control:

```bash
git add .gemini/hooks/
git add .gemini/settings.json

```

`.gitignore` considerations:

Adapted (not in the official docs): added the files the hook examples in this skill actually write (`.gemini/memory/session.jsonl` from the complete example's `record.js`, `.gemini/hook-inputs.log` from "Start simple", `.gemini/hook-env.log` from troubleshooting, `.gemini/hooks/debug.log` from debugging); the source's `session-*.jsonl` pattern does not match `session.jsonl`.

```gitignore
# Ignore hook cache and logs
.gemini/hook-cache.json
.gemini/hook-debug.log
.gemini/memory/session-*.jsonl
.gemini/memory/session.jsonl
.gemini/hook-inputs.log
.gemini/hook-env.log
.gemini/hooks/debug.log

# Keep hook scripts
!.gemini/hooks/*.sh
!.gemini/hooks/*.js

```

## Notes

- Adapted from the official docs: the source writes `"command": "$GEMINI_PROJECT_DIR/.gemini/hooks/..."`; the command string is run by a shell, so the example quotes `$GEMINI_PROJECT_DIR` (`\"$GEMINI_PROJECT_DIR\"/...`) to keep project paths with spaces as one argument.
- The "Start simple" hook appends the raw hook input to `.gemini/hook-inputs.log`; the input can contain prompts, file contents, and secrets passed to tools. Use it only while exploring, delete the log afterwards, and do not commit it (the `.gitignore` example above lists it).
- Begin with basic logging hooks before implementing complex logic.
- The `description` field is displayed in the `/hooks panel` UI and helps diagnose issues. Add comments in hook scripts explaining performance expectations and dependencies.
- Windows note: PowerShell scripts (`.ps1`) don't use `chmod`, but you may need an execution policy that allows them to run (for example, `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser`).
- Commit hooks to share with your team.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Adapted from the official docs: the source's `.gitignore` lists `.gemini/memory/session-*.jsonl`, which does not match `.gemini/memory/session.jsonl` written by `record.js` in the writing-hooks complete example (https://geminicli.com/docs/hooks/writing-hooks); the example adds that file and the debug logs `.gemini/hook-inputs.log`, `.gemini/hook-env.log`, and `.gemini/hooks/debug.log` (inside the `.gemini/hooks/` directory this page suggests committing), which can contain prompts, tool inputs, and environment details.
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-performance.md](./hooks-performance.md)
- [hooks-security.md](./hooks-security.md)
