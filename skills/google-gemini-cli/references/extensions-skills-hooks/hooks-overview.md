---
source: https://geminicli.com/docs/hooks
---

# Gemini CLI hooks overview

Hooks are scripts or programs that Gemini CLI executes at specific points in the agentic loop, letting you intercept and customize behavior without modifying the CLI's source code.

## Signature / Usage

Adapted (not in the official docs): `$GEMINI_PROJECT_DIR` is wrapped in escaped double quotes so the command still runs when the project path contains spaces.

```json
{
  "hooks": {
    "BeforeTool": [
      {
        "matcher": "write_file|replace",
        "hooks": [
          {
            "name": "security-check",
            "type": "command",
            "command": "\"$GEMINI_PROJECT_DIR\"/.gemini/hooks/security.sh",
            "timeout": 5000
          }
        ]
      }
    ]
  }
}
```

## Options / Props

Hook events:

| Event | When It Fires | Impact | Common Use Cases |
| --- | --- | --- | --- |
| `SessionStart` | When a session begins (startup, resume, clear) | Inject Context | Initialize resources, load context |
| `SessionEnd` | When a session ends (exit, clear) | Advisory | Clean up, save state |
| `BeforeAgent` | After user submits prompt, before planning | Block Turn / Context | Add context, validate prompts, block turns |
| `AfterAgent` | When agent loop ends | Retry / Halt | Review output, force retry or halt execution |
| `BeforeModel` | Before sending request to LLM | Block Turn / Mock | Modify prompts, swap models, mock responses |
| `AfterModel` | After receiving LLM response | Block Turn / Redact | Filter/redact responses, log interactions |
| `BeforeToolSelection` | Before LLM selects tools | Filter Tools | Filter available tools, optimize selection |
| `BeforeTool` | Before a tool executes | Block Tool / Rewrite | Validate arguments, block dangerous ops |
| `AfterTool` | After a tool executes | Block Result / Context | Process results, run tests, hide results |
| `PreCompress` | Before context compression | Advisory | Save state, notify user |
| `Notification` | When a system notification occurs | Advisory | Forward to desktop alerts, logging |

Matchers:

| Event kind | Matcher type |
| --- | --- |
| Tool events (`BeforeTool`, `AfterTool`) | Regular Expressions (for example, `"write_.*"`) |
| Lifecycle events | Exact Strings (for example, `"startup"`) |
| Wildcards | `"*"` or `""` (empty string) matches all occurrences |

Exit codes:

| Exit Code | Label | Behavioral Impact |
| --- | --- | --- |
| 0 | Success | The `stdout` is parsed as JSON. Preferred code for all logic, including intentional blocks (for example, `{"decision": "deny"}`). |
| 2 | System Block | Critical Block. The target action (tool, turn, or stop) is aborted. `stderr` is used as the rejection reason. High severity; used for security stops or script failures. |
| Other | Warning | Non-fatal failure. A warning is shown, but the interaction proceeds using original parameters. |

## Notes

- Adapted from the official docs: the source writes `"command": "$GEMINI_PROJECT_DIR/.gemini/hooks/..."`; the command string is run by a shell, so the example quotes `$GEMINI_PROJECT_DIR` (`\"$GEMINI_PROJECT_DIR\"/...`) to keep project paths with spaces as one argument.
- Hooks run synchronously as part of the agent loop: when a hook event fires, Gemini CLI waits for all matching hooks to complete before continuing.
- Uses: add context (e.g., git history), validate actions, enforce policies, log interactions, optimize behavior (filter tools or adjust model parameters).
- Strict JSON ("Golden Rule"): hooks communicate via `stdin` (input) and `stdout` (output). (1) Silence is mandatory: the script must not print any plain text to `stdout` other than the final JSON object; even a single `echo` or `print` before the JSON breaks parsing. (2) Pollution = failure: if `stdout` contains non-JSON text, parsing fails; the CLI defaults to "Allow" and treats the entire output as a `systemMessage`. (3) Debug via stderr: use `stderr` for all logging; Gemini CLI captures it but never parses it as JSON.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage); event names, config location (`settings.json`) and I/O schemas differ.
- Source: https://geminicli.com/docs/hooks (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-configuration.md](./hooks-configuration.md)
- [hooks-reference-schema.md](./hooks-reference-schema.md)
- [writing-hooks.md](./writing-hooks.md)
- [hooks-security.md](./hooks-security.md)
