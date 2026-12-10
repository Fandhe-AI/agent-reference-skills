---
source: https://docs.grok.com/build/features/hooks
---

# Terminal UI hooks

A hook is a shell command or HTTP endpoint that Grok calls when a lifecycle event occurs: block a dangerous command before it runs, log tool use, run a formatter after edits, or send a notification when a turn ends. This page covers the Terminal UI; the Agents Window has its own hooks page.

## Signature / Usage

Hooks are JSON files. Personal hooks live in `~/.grok/hooks/*.json`; project hooks live in `<project>/.grok/hooks/*.json`. Hook files from Claude Code (`.claude/settings.json`) and the Grok Build desktop app (`.cursor/hooks.json`) are read as well, including the desktop app's camelCase event names.

Adapted (not in the official docs): the safety-check hook adds `"failClosed": true` so a timeout, crash, or malformed output denies the Bash command instead of letting it through.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{ "type": "command", "command": "bin/safety-check.sh", "timeout": 10, "failClosed": true }]
      }
    ]
  }
}
```

`matcher` is a regular expression tested against the tool name (Claude tool names such as `Bash`, `Read`, and `Edit` are mapped to Grok's automatically); omit it to match everything. `type` is `"command"` or `"http"` (with a `url` to POST the event to). Manage and inspect loaded hooks in the `/hooks` tab of the extensions modal.

A `PreToolUse` hook decides by writing JSON to stdout:

```json
{ "decision": "deny", "reason": "Unsafe command detected" }
```

## Options / Props

### Events

| Event | Fires when |
| ----- | ---------- |
| `SessionStart`, `SessionEnd` | A session starts or ends |
| `UserPromptSubmit` | You submit a prompt |
| `PreToolUse` | A tool is about to run |
| `PostToolUse`, `PostToolUseFailure` | A tool completes or fails |
| `PermissionDenied` | The permission system denies a tool call |
| `Stop`, `StopFailure` | A turn ends, or ends with an API error |
| `Notification` | The agent sends a notification |
| `SubagentStart`, `SubagentStop` | A subagent starts or finishes |
| `PreCompact`, `PostCompact` | Conversation compaction runs |

### Default timeouts

`timeout` is in seconds, and its default depends on the event.

| Event | Default timeout |
| ----- | --------------- |
| `PostToolUse`, `Stop`, `SubagentStop` | 600 seconds |
| `UserPromptSubmit` | 30 seconds |
| `SessionEnd` | 1.5 seconds |
| Everything else, `PreToolUse` included | 5 seconds |

## Notes

- Set `timeout` yourself whenever the default does not fit; the value you give is used as-is. `SessionEnd` is the exception: anything above 60 seconds is clipped to 60.
- Project hooks require trust before they run: the first time you open a repo with hooks, grant it with `/hooks-trust` or by launching with `--trust`. The decision is stored in `~/.grok/trusted_folders.toml` and covers project MCP and LSP servers too.
- Script contract: the event arrives as JSON on stdin, including `hookEventName`, `sessionId`, `cwd`, `workspaceRoot`, and for tool events `toolName` and `toolInput`. Every hook process also receives `GROK_HOOK_EVENT`, `GROK_HOOK_NAME`, `GROK_SESSION_ID`, and `GROK_WORKSPACE_ROOT` in its environment.
- Exit code 0 allows, exit code 2 denies. Everything else (timeouts, crashes, malformed output) is fail-open: the failure is recorded in the session but the tool call proceeds. Only an explicit `deny` blocks.
- Adapted from the official docs: the source registers `bin/safety-check.sh` without `failClosed`, so with the default fail-open behavior a timeout or crash of the safety check allows the command; the example adds `"failClosed": true`.
- To block on failure instead, set `"failClosed": true` on the hook; a run that times out, crashes, or returns unreadable output then denies the action. It applies to `PreToolUse` and `UserPromptSubmit`; on any other event it is ignored and logged. A Claude settings file spells it `"onFailure": "block"`. Hooks read from a Cursor `.cursor/hooks.json` follow these rules too, so set `failClosed` there as well.
- A `UserPromptSubmit` hook gates the prompt rather than a tool call, and stops it before the model sees it. Exit code 2 blocks, as does `{ "decision": "block", "reason": "..." }` on stdout; the reason is shown to you and is not added to the model's context. For passive events, stdout is ignored; exit 0 on success.
- Grok Build hooks are a separate product feature from Claude Code hooks (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill), although Grok reads Claude Code and Grok Build desktop app (`.cursor/hooks.json`) hook files for compatibility.
- Source: https://docs.grok.com/build/features/hooks (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Permissions](./permissions.md)
- [Skills](./skills.md)
- [Plugins and marketplaces](./plugins-marketplaces.md)
