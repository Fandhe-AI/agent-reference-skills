---
source: https://geminicli.com/docs/hooks/writing-hooks#practical-examples
---

# Practical hook examples

Block secrets in writes, inject git history as context, and filter tools with BeforeToolSelection.

## Signature / Usage

Security: block secrets (`.gemini/hooks/block-secrets.sh`):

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

Dynamic context injection (`.gemini/hooks/inject-context.sh`):

Adapted (not in the official docs): the JSON is built with `jq -n --arg` instead of a heredoc that expands `$context` unescaped, so quotes, backslashes, and newlines in commit subjects cannot produce invalid JSON.

```bash
#!/usr/bin/env bash

# Get recent git commits for context
context=$(git log -5 --oneline 2>/dev/null || echo "No git history")

# Return as JSON
jq -n --arg context "$context" '{
  hookSpecificOutput: {
    hookEventName: "BeforeAgent",
    additionalContext: ("Recent commits:\n" + $context)
  }
}'
```

RAG-based tool filtering (`.gemini/hooks/filter-tools.js`):

```javascript
#!/usr/bin/env node
const fs = require('fs');

async function main() {
  const input = JSON.parse(fs.readFileSync(0, 'utf-8'));
  const { llm_request } = input;

  // Decoupled API: Access messages from llm_request
  const messages = llm_request.messages || [];
  const lastUserMessage = messages
    .slice()
    .reverse()
    .find((m) => m.role === 'user');

  if (!lastUserMessage) {
    console.log(JSON.stringify({})); // Do nothing
    return;
  }

  const text = lastUserMessage.content;
  const allowed = ['write_todos']; // Always allow memory

  // Simple keyword matching
  if (text.includes('read') || text.includes('check')) {
    allowed.push('read_file', 'list_directory');
  }
  if (text.includes('test')) {
    allowed.push('run_shell_command');
  }

  // If we found specific intent, filter tools. Otherwise allow all.
  if (allowed.length > 1) {
    console.log(
      JSON.stringify({
        hookSpecificOutput: {
          hookEventName: 'BeforeToolSelection',
          toolConfig: {
            mode: 'ANY', // Force usage of one of these tools (or AUTO)
            allowedFunctionNames: allowed,
          },
        },
      }),
    );
  } else {
    console.log(JSON.stringify({}));
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
```

`.gemini/settings.json`:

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

- In `filter-tools.js`, `process.exit(1)` on an unexpected error is a non-fatal warning (exit codes other than `0` and `2`), so the CLI continues; it does not block the request.
- The secret-blocking example uses Exit Code 0 to provide a structured denial message to the agent.
- Union Aggregation Strategy: `BeforeToolSelection` combines the results of all matching hooks. With multiple filtering hooks, the agent receives the union of all whitelisted tools. Only `mode: "NONE"` overrides other hooks to disable all tools.
- Adapted from the official docs: the context-injection example expands the `git log` output into a heredoc JSON string without escaping, so a commit subject containing `"` or `\` (and the line breaks of the multi-line output) makes the hook print invalid JSON; the example builds the JSON with `jq -n --arg` (requires `jq`).
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/writing-hooks (v0.72.1, retrieved 2026-12-07)

## Related

- [writing-hooks.md](./writing-hooks.md)
- [hooks-model-events.md](./hooks-model-events.md)
