---
source: https://antigravity.google/docs/cli/commands/statusline
---

# /statusline

Toggle the TUI status line or configure a custom rendering command, without manually editing your settings file.

## Signature / Usage

Toggle the status line on and off:

```text
/statusline
```

Explicitly enable or disable:

```bash
/statusline off
```

Configure a custom command that receives the agent state JSON payload:

```bash
/statusline ~/.gemini/antigravity-cli/statusline.sh
```

Revert to the built-in default status line:

```bash
/statusline delete
```

Show the quick command reference:

```bash
/statusline help
```

## Options / Props

| Argument | Description |
| --- | --- |
| (none) | Toggle the status line on and off. |
| `on` or `enable` | Enable the status line. |
| `off` or `disable` | Disable the status line. |
| `<command>` | Route the agent state JSON payload to a custom script and render its output in the status line; immediately updates your settings and starts running the script. |
| `delete` (or `reset`) | Delete your custom command configuration and revert to the built-in default status line. |
| `help` | View the quick command reference. |

## Notes

- Available on: Antigravity CLI.
- To explicitly enable or disable the status line, use `/statusline on` or `/statusline enable`, and `/statusline off` or `/statusline disable`.
- This page covers the slash command only. Writing custom status line scripts and the JSON state payload schema are covered in the conceptual guide (https://antigravity.google/docs/cli/statusline), summarized in [statusline.md](./statusline.md).
- Source: https://antigravity.google/docs/cli/commands/statusline (retrieved 2026-12-26)

## Related

- [statusline.md](./statusline.md)
- [command-title.md](./command-title.md)
- [command-effort.md](./command-effort.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
