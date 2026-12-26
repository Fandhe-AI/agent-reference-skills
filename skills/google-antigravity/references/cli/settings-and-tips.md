---
source: https://antigravity.google/docs/cli/using
---

# CLI settings and tips

Where settings and keybindings live, and quick tips.

## Signature / Usage

Settings file and panel:

```text
/config
```

Keybindings file location: `~/.gemini/antigravity-cli/keybindings.json` (edit with `/keybindings`).

## Options / Props

Quick tips:

| Action or feature | Tip or command |
| --- | --- |
| **Auto-complete file paths** | `@` triggers path suggestions |
| **Clear prompt or open transcript** | Press Esc twice to clear your prompt box (when no streaming is active). On an empty prompt while the agent is idle, this opens transcript mode in full-screen mode, or the chat-only rewind picker in inline mode |
| **Terminal commands** | Use `!` at the start of your prompt to run terminal commands directly |
| **Help** | Type `?` in an empty prompt box to list active keyboard shortcuts and slash commands |
| **Reduce noise from tool calls** | Set `verbosity` to **low** in `/config` to minimize outputs from tool calls |
| **Manage permissions** | Control permissions using `/config` or `/permissions` |
| **Go back in conversation** | Use `/rewind` or `/undo` to rewind conversation history and files, or press Esc twice on an empty prompt to rewind only the conversation |
| **Fork conversation** | Use `/fork` to branch the conversation at the current point while keeping the existing workspace |
| **Clear conversation** | Use `/clear` to clear the prompt and start a new conversation session |
| **Resume conversation** | Use `/resume` to list and resume previous conversation logs |
| **Monitor parallel sessions** | Run `agy agentview` to open Agent View and triage, search, and approve conversations side by side (`v1.6.0+`) |
| **Open the browser workspace** | Run `agy --hub` to launch the Browser web UI (`--hub`) on `localhost:4400` (`v1.6.0+`) |
| **Detach from shared server** | Run `/detach` when attached to the shared local CLI server to leave active turns running in the background (`v1.6.0+`) |
| **Auto-save resume** | When you close the CLI, it prints the exact command needed to resume that session |

Default keybindings (Antigravity CLI only; they don't work in the Antigravity App) are listed in [reference-keybindings.md](./reference-keybindings.md).

## Notes

- Configuration file: plain JSON at `~/.gemini/antigravity-cli/settings.json`. `/config` or `/settings` opens a full-screen panel; each selection is saved to disk immediately.
- Flag overrides (such as `--sandbox` or `--dangerously-skip-permissions`) are shown in the settings menu (for example, _Sandbox Mode on overridden by `--sandbox`_). You can still edit the persisted setting, but the current session enforces the flag until restart.
- Keybindings: delete `keybindings.json` to reset. One action can map to many keys; set a list to `[]` to disable. A malformed file uses valid parts and falls back to defaults for broken actions. `cli.exit`, `cli.escape`, and `cli.enter` can't be disabled.
- Available on: Antigravity CLI.
- The chat-only rewind picker in inline mode (`Esc` twice) was added in `v1.5.19+`; the current table no longer carries that annotation.
- Source: https://antigravity.google/docs/cli/using (retrieved 2026-12-26)

## Related

- [reference-settings.md](./reference-settings.md)
- [reference-keybindings.md](./reference-keybindings.md)
- [vim-editor-mode.md](./vim-editor-mode.md)
