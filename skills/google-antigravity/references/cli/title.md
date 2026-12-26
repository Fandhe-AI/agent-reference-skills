---
source: https://antigravity.google/docs/cli/title
---

# Terminal title customization

Configure dynamic terminal window titles from a script so you can follow the agent when the window is minimized or unfocused.

## Signature / Usage

Add a `title` block to `~/.gemini/antigravity-cli/settings.json`:

```json
{
    "title": {
        "type": "command",
        "command": "~/.gemini/antigravity-cli/title.sh"
    }
}
```

Make the example script executable:

```bash
chmod +x ~/.gemini/antigravity-cli/title.sh
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `command` | string | Shell command that prints the window title. |
| `type` | string (default `"command"`) | Optional. `"command"` is the only supported type. |
| `enabled` | boolean (default `true`) | Set to `false` to stop updating the title. The command stays in `settings.json`. |

## Notes

- Without a `title` command the CLI doesn't change the window title.
- Whenever agent state changes, the CLI runs the command with `sh -c` (`cmd /c` on Windows), pipes session state as JSON to `stdin`, and sets the title from `stdout`. Multiple lines are joined with spaces; control characters (including tabs and escape) are removed; ANSI colors are not interpreted, so print one line of plain text.
- Set `title` to an object, not `true` or `false`.
- The JSON payload is the same as the status line payload (see statusline.md).
- The official title.sh example is at https://github.com/google-antigravity/antigravity-cli/blob/main/examples/title/title.sh (agent state with a matching emoji, then the workspace folder name). Save it to `~/.gemini/antigravity-cli/title.sh`.
- Toggle the custom title from the TUI with the `/title [on/off]` command.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/title (retrieved 2026-12-07)
- CLI 1.6.4: `model.id` in the JSON passed to custom status line and terminal title scripts reports the model ID instead of the display label (still available as `model.display_name`), falling back to the display label when no ID is available. Source: https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.4 (retrieved 2026-12-26).

## Related

- [statusline.md](./statusline.md)
- [reference-settings.md](./reference-settings.md)
