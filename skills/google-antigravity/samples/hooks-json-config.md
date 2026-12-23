---
source: https://antigravity.google/docs/hooks
---

# hooks.json Command Hooks

Run shell commands before or after tool calls with a `hooks.json` file, and return a gating decision on stdout.

## Signature / Usage

`.agents/hooks.json` (workspace) or `~/.gemini/config/hooks.json` (global):

```json
{
  "my-linter-hook": {
    "PostToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "./scripts/lint.sh",
            "timeout": 10
          }
        ]
      }
    ]
  },
  "safety-gate": {
    "enabled": false,
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "command": "./scripts/safety-check.sh"
          }
        ]
      }
    ]
  },
  "reminder": {
    "PreInvocation": [
      {
        "type": "command",
        "command": "./scripts/reminder.sh"
      }
    ]
  },
  "session-init": {
    "SessionStart": [
      {
        "type": "command",
        "command": "./scripts/init-env.sh"
      }
    ]
  }
}
```

A `PreToolUse` hook receives JSON on stdin:

```json
{
  "toolCall": {
    "id": "toolu_01",
    "name": "run_command",
    "args": {
      "CommandLine": "npm test",
      "WaitMsBeforeAsync": 5000
    }
  },
  "stepIdx": 19,
  "hookEventName": "PreToolUse",
  "cwd": "/workspace/project",
  "conversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "workspacePaths": ["/workspace/project"],
  "transcriptPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587/.system_generated/logs/transcript.jsonl",
  "artifactDirectoryPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587",
  "modelName": "gemini-3.6-flash-medium"
}
```

and answers on stdout:

```json
{
  "decision": "ask",
  "reason": "Requires confirmation for test execution.",
  "permissionOverrides": ["command(npm test)"]
}
```

## Notes

- Events: `SessionStart`, `PreToolUse`, `PostToolUse`, `PreInvocation`, `PostInvocation`, `Stop`; matchers apply only to the two tool events and are regular expressions on the tool name.
- Matchers compare the active tool name verbatim (`read_file`, `write_file`, `edit_file`); retired names such as `view_file` are not rewritten.
- Handlers default to `type: "command"` and a 30-second `timeout`; hooks in `~/.gemini/antigravity-cli/settings.json` are not loaded.
- The `PreToolUse` stdout `decision` is optional and defaults to `allow` when omitted (values: `allow`, `auto_approve`, `deny`, `ask`, `force_ask`, `deny_unless_prior_grant`). User and workspace hooks fail open on execution failures (non-zero exit, timeout, invalid JSON), so to block a call a hook must exit `0` and print `{"decision": "deny"}`, including on its own internal errors.
- These are Antigravity `hooks.json` hooks, not Claude Code hooks, Gemini CLI hooks, or OpenAI Codex hooks (see the anthropic-claude-code-extend, google-gemini-cli, and openai-codex skills).
- Source: https://antigravity.google/docs/hooks (retrieved 2026-12-23)

## Related

- [Hooks](../references/customize/hooks.md)
- [Hook matchers and tools](../references/customize/hook-matchers-and-tools.md)
- [Hook input and output](../references/customize/hook-input-output.md)
