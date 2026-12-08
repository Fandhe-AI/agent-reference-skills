---
source: https://docs.grok.com/build/features/hooks
---

# Terminal UI hooks configuration

Block or observe lifecycle events with a hook JSON file in `~/.grok/hooks/` or `<project>/.grok/hooks/`.

## Signature / Usage

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "bin/safety-check.sh", "timeout": 10 }]
      }
    ]
  }
}
```

A `PreToolUse` hook decides by writing JSON to stdout:

```json
{ "decision": "deny", "reason": "Unsafe command detected" }
```

## Options / Props

| Event | Default timeout |
| --- | --- |
| `PostToolUse`, `Stop`, `SubagentStop` | 600 seconds |
| `UserPromptSubmit` | 30 seconds |
| `SessionEnd` | 1.5 seconds |
| Everything else, `PreToolUse` included | 5 seconds |

## Notes

- The event arrives as JSON on stdin (including `hookEventName`, `sessionId`, `cwd`, `workspaceRoot`, and for tool events `toolName` and `toolInput`).
- Exit code 0 allows, exit code 2 denies. Timeouts, crashes, and malformed output are fail-open unless `"failClosed": true` is set (applies to `PreToolUse` and `UserPromptSubmit`).
- Project hooks require trust: grant it with `/hooks-trust` or launch with `--trust`.
- `matcher` is a regular expression tested against the tool name; omit it to match everything.
- Grok Build hooks are separate from Claude Code hooks and OpenCode plugins, though it also reads `.claude/settings.json` and `.cursor/hooks.json` hook files. The Agents Window uses a different `.cursor/hooks.json` format.
- Source: https://docs.grok.com/build/features/hooks (retrieved 2026-12-07)

## Related

- [Sandbox and permissions config](./sandbox-permissions-config.md)
- [hooks reference](../references/terminal-features/hooks.md)
