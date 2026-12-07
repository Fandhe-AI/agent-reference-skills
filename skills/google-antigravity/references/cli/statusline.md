---
source: https://antigravity.google/docs/cli/statusline
---

# Status line customization

Route active agent metadata as JSON into a custom script to customize the TUI status line at the bottom of the prompt panel.

## Signature / Usage

Add a `statusLine` block to `~/.gemini/antigravity-cli/settings.json`:

```json
{
    "statusLine": {
        "type": "command",
        "command": "~/.gemini/antigravity-cli/statusline.sh"
    }
}
```

Make the example script executable:

```bash
chmod +x ~/.gemini/antigravity-cli/statusline.sh
```

Sanitized JSON payload piped to the script on stdin:

```json
{
    "cwd": "/home/user/my-project",
    "session_id": "12345678-abcd-ef01-2345-6789abcdef01",
    "conversation_id": "12345678-abcd-ef01-2345-6789abcdef01",
    "transcript_path": "/home/user/.gemini/antigravity/brain/12345678-abcd-ef01-2345-6789abcdef01/.system_generated/logs/transcript.jsonl",
    "conversation_title": "Explain the factorial function",
    "model": {
        "id": "Gemini 4 Argon (Medium)",
        "display_name": "Gemini 4 Argon (Medium)",
        "effort": "medium"
    },
    "workspace": {
        "current_dir": "/home/user/my-project",
        "project_dir": "/home/user/my-project"
    },
    "version": "1.4.5",
    "context_window": {
        "total_input_tokens": 88244,
        "total_output_tokens": 61074,
        "context_window_size": 1048576,
        "used_percentage": 14.24,
        "remaining_percentage": 85.76,
        "current_usage": {
            "input_tokens": 63382,
            "output_tokens": 346,
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens": 20857
        }
    },
    "exceeds_200k_tokens": false,
    "product": "antigravity",
    "quota": {
        "gemini-weekly": {
            "remaining_fraction": 0.9378,
            "reset_time": "2026-07-06T07:50:32Z",
            "reset_in_seconds": 560580
        }
    },
    "agent_state": "idle",
    "vcs": {
        "type": "git"
    },
    "cycle_mode": "plan",
    "sandbox": {
        "enabled": false
    },
    "artifact_count": 2,
    "plan_tier": "Pro",
    "email": "developer@example.com",
    "task_count": 1,
    "terminal_width": 111,
    "cost": {
        "total_usd": 0.4213,
        "subagent_usd": 0,
        "estimated": false
    }
}
```

## Options / Props

`statusLine` block properties:

| Name | Type | Description |
| --- | --- | --- |
| `command` | string | Shell command that prints the status line. |
| `type` | string (default `"command"`) | Optional. `"command"` is the only supported type. |
| `padding` | integer (default `0`) | Number of blank lines above the status line. |
| `enabled` | boolean (default `true`) | Set to `false` to stop running `command` and show the built-in status line instead. The command stays in `settings.json`. |
| `stack_with_default` | boolean (default `false`) | When `true`, shows your status line below the built-in one instead of replacing it. |

JSON payload fields:

| Field | Type | Description |
| --- | --- | --- |
| `cwd` | string | Directory the CLI was started in. |
| `session_id` | string | Same value as `conversation_id`, kept for compatibility. |
| `conversation_id` | string | ID of the active conversation (empty before the first one starts). |
| `conversation_title` | string | Title of the active conversation (omitted until it has one). |
| `transcript_path` | string | Path where the conversation transcript is written (the file may not exist yet). |
| `model` | object | Contains `id`, `display_name`, and `effort` (`low` through `max`, only for models with several effort levels). `null` until a model is selected. |
| `workspace` | object | Contains `current_dir` and `project_dir` paths. |
| `version` | string | CLI version string. |
| `context_window` | object | Contains token usage details: `total_input_tokens`, `total_output_tokens`, `context_window_size` (`0` if unknown), `used_percentage`, `remaining_percentage`, and `current_usage` (`null` before the first model response). |
| `exceeds_200k_tokens` | bool | True if the conversation context has exceeded 200,000 tokens (`null` before the first model response). |
| `agent` | object | Contains the `name` of the active agent (omitted for the default agent). |
| `product` | string | Application name (`antigravity`). |
| `quota` | object | Maps quota bucket IDs to their status: `remaining_fraction` or `remaining_amount`, `reset_time`, `reset_in_seconds`, and `disabled` (optional). |
| `agent_state` | string | Current state: `idle`, `working`, `tool_use`, `reviewing`, `authenticating`, `initializing`, or `error`. |
| `vcs` | object | Version control `type`: `git`, `jj`, or `hg` (omitted outside a repository). |
| `cycle_mode` | string | Mode selected with Shift + Tab: `accept-edits`, `auto`, or `plan` (omitted in the default mode). |
| `sandbox` | object | Contains `enabled`, which is `true` while the terminal sandbox is on. |
| `subagents` | array | Running and finished subagents, each with `name`, `role`, and `status` (`running` or `completed`). |
| `artifact_count` | int | Number of artifacts produced in the conversation (omitted when 0). |
| `plan_tier` | string | Subscription tier of the authenticated user (optional). |
| `email` | string | Email address of the signed-in account. |
| `pending_input_count` | int | Number of queued user messages (omitted when 0). |
| `tool_confirmation_pending` | bool | True when a tool confirmation dialog is showing (omitted otherwise). |
| `task_count` | int | Number of running background tasks (omitted when 0). |
| `terminal_width` | int | Live width of the interactive terminal. |
| `vim` | object | Vim editing state: `mode` is `NORMAL`, `INSERT`, `VISUAL`, or `VISUAL LINE`. Present only when [Vim editor mode](https://antigravity.google/docs/cli/vim-editor-mode) is enabled. |
| `cost` | object | Estimated spend in US dollars: `total_usd` (including subagents), `subagent_usd`, and `estimated`. These are estimates based on list prices, not billed amounts (omitted until a cost is reported). |

## Notes

- Whenever agent state changes, the CLI runs your command with `sh -c` (`cmd /c` on Windows), pipes the JSON to `stdin`, and shows `stdout`. Multi-line output and ANSI colors are supported; a leading `~` in `command` expands to your home directory.
- Set `statusLine` to an object, not `true` or `false`; a boolean is read as an object without a `command`, so no script runs.
- The script runs at most once every 300 ms; runs over 5 seconds are stopped. After 30 failed runs in a row it stops for the session and shows `⚠ Statusline disabled after 30 consecutive failures.` Run `/statusline enable` to retry or `/statusline delete` to remove the command.
- A complete example script is the official statusline.sh at https://github.com/google-antigravity/antigravity-cli/blob/main/examples/statusline/statusline.sh (agent state, model, context usage bar, artifact/subagent/task counts). Save it to `~/.gemini/antigravity-cli/statusline.sh`.
- To toggle the status line from the TUI use the `/statusline` command.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/statusline (retrieved 2026-12-07)

## Related

- [title.md](./title.md)
- [vim-editor-mode.md](./vim-editor-mode.md)
- [reference-settings.md](./reference-settings.md)
