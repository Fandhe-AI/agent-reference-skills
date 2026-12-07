---
source: https://docs.grok.com/build/features/status-line
---

# Status line

The status line is an optional row that shows live session values: the model, context-window usage, cost, or the output of a script you provide. It is off by default.

## Signature / Usage

Add a `[ui.status_line]` section to `~/.grok/config.toml`, then restart Grok. The `type` key selects the mode: `builtin` shows values Grok renders, `command` runs your script, `disabled` shows nothing.

```toml
[ui.status_line]
type = "builtin"
items = ["cwd", "model", "context"]   # default when omitted
```

A command script. Save `~/.grok/statusline.sh`; the script reads JSON from standard input and prints a line (this example uses jq):

```bash
#!/bin/sh
payload=$(cat)
model=$(printf '%s' "$payload" | jq -r '.model.display_name // "?"')
ctx=$(printf '%s' "$payload" | jq -r '.context_window.used_percentage // 0')
printf '%s │ %s%% ctx\n' "$model" "$ctx"
```

Run `chmod +x ~/.grok/statusline.sh`, then set the command:

```toml
[ui.status_line]
type = "command"
command = "~/.grok/statusline.sh"
```

Test the script before you configure it:

```bash
~/.grok/statusline.sh <<'JSON'
{"workspace": {"current_dir": "/tmp/demo", "branch": "main"}, "model": {"display_name": "Grok 4.5"}}
JSON
```

## Options / Props

Built-in items (appear in the order you list them; long values shorten with an ellipsis):

| Item | Description |
| --- | --- |
| `cwd` | The name of the current directory. |
| `model` | The model's display name. |
| `context` | Context-window usage, as a percentage. The value turns amber at the auto-compaction threshold, or at 80 percent when the agent reports none. |
| `cost` | Cost for this Grok process. Hidden below $0.005. A resumed session counts from the resume. |
| `turn-timer` | Elapsed time of the current turn, after one second. |
| `session-name` | The session name, if set. |

## Notes

- In the full-screen view the row sits above the shortcuts bar. In minimal mode it sits under the prompt info row. It is hidden on the welcome screen and while a fullscreen subagent view is open.
- Grok reads this section only from your own configuration, or from configuration your administrator manages. A cloned repository cannot set a status line.
- The default set renders as, for example, `my-project │ Grok 4.5 │ 12% ctx`.
- For `command`, point `command` at a script path or an inline shell command. A leading `~/` expands to your home directory. The recipes are POSIX shell, tested on macOS and Linux; a `command` status line is untested on Windows.
- A file without the execute bit shows `[status line: could not start the script: …]`. The script receives one JSON object on standard input. Common fields are `model.display_name`, `context_window.used_percentage`, `workspace.branch`, and `cwd`. Grok omits a field it cannot determine; guard missing keys (`// "?"` in jq).
- An idle session does not re-run the script. Set `refresh_interval` (seconds) on a `command` row to also run it on a timer. The key does nothing under `builtin` or `disabled`; `grok inspect` still reports it there.
- Disable: set `type` to `disabled` (`off`, `none`, and `hidden` mean the same), or remove the `[ui.status_line]` section.
- Troubleshooting: Grok reads `[ui.status_line]` at startup, so restart after editing `config.toml`. `grok inspect` lists problems; a row beginning with `[ui.status_line]` names the key Grok could not read. A script that prints nothing and fails shows `[status line: exit N]`; a timeout shows `[status line: timed out]`; a kill shows `[status line: killed by signal]`. Standard error is never shown; run Grok with `--debug` to read it.
- Grok Build's status line is a separate product feature from Claude Code statusLine (anthropic-claude-code skill), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill); the stdin JSON payload differs.
- Source: https://docs.grok.com/build/features/status-line (retrieved 2026-12-07)

## Related

- [Theming](./theming.md)
- [Sessions](./sessions.md)
