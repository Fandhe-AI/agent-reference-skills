---
source: https://antigravity.google/docs/cli/reference#default-keybindings
---

# Default keybindings

Keyboard shortcut commands mapping global, prompt, navigation, and approval operations.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/cli/vim-editor-mode (remappable actions in `~/.gemini/antigravity-cli/keybindings.json`):

```json
{
    "vim.insert.insert_newline": ["alt+enter", "ctrl+j", "enter", "shift+enter"],
    "vim.insert.submit": ["ctrl+enter", "ctrl+s"],
    "vim.normal.submit": ["ctrl+enter", "ctrl+s"]
}
```

## Options / Props

The following tables list the keyboard shortcut commands mapping global, prompt, navigation, and approval operations. On macOS, Ctrl shortcuts stay Ctrl, and Alt shortcuts use the Option key out of the box without changing terminal Option-as-Meta settings (set `AGY_CLI_MAC_OPTION_AS_ALT=0` to disable).

### Global controls

These hotkeys are always active regardless of which panel, overlay, or prompt is currently focused.

| Key | TUI Command | Action Behavior |
| --- | --- | --- |
| Esc | `cli.escape` | Closes active panels, halts active streams, or clears empty prompts. |
| Esc twice | `cli.escape` | On an empty prompt while the agent is idle, opens transcript mode in full-screen mode, or the chat-only rewind picker in inline mode. |
| Ctrl + C | `cli.escape` | Interrupts the agent’s current turn. When nothing is running, press it twice to exit the CLI. |
| Ctrl + D | `cli.exit` | Exits the CLI session (only when the prompt box is empty). |
| Ctrl + Z | `cli.suspend` | Suspends the CLI session to the terminal background. |
| Ctrl + L | `cli.clear_screen` | Refreshes and clears the visual terminal buffer. |
| Alt + \[ | `agent_view.focus_left` | Opens Agent View or steps one layout left toward the list-only view (`v1.6.0+`). See Agent View keyboard shortcuts for list actions. |
| Alt + \] | `agent_view.focus_right` | Steps one Agent View layout right toward the single-conversation view (`v1.6.0+`). |

### Prompt focus keys

These keys are active when writing instructions inside the prompt box.

| Key | TUI Command | Action Behavior |
| --- | --- | --- |
| Enter | `cli.enter` | Submits your prompt or active menu selection to the agent. |
| Alt + M | `prompt.submit_alternate` | Sends one message the opposite way from your **Queued Messages** setting: after the current step instead of queued until the turn ends, or queued instead of mid-turn. |
| Alt + Enter / Ctrl + J / Shift + Enter | `prompt.insert_newline` | Inserts a clean newline without submitting. |
| Shift + Tab | `cli.cycle_mode` | Cycles between execution modes (`default` > `accept-edits` > `auto` > `plan`; `auto` only where available). |
| Ctrl + V / Alt + V | `edit.paste` | Pastes text, graphic media files, or clipboard blocks into the prompt. |
| Ctrl + O | `view.toggle_trajectory` | Expands or collapses detailed tool reasoning outputs. |
| Ctrl + R | `view.review_artifact` | Opens the Artifact Review panel. |
| Ctrl + G | `edit.open_editor` | Opens your prompt in your external editor (the `editor` setting; defaults to `$EDITOR`). |
| Alt + J | `subagent.jump_to_waiting` | Instantly switches focus to the next subagent awaiting confirmation. |
| Ctrl + K | `subagent.approve_fast` | Instantly approves the pending subagent action listed in the status alert. |
| Alt + S | `swarm.board` | Opens the live swarm board full screen. |
| Alt + X | `swarm.dismiss` | Dismisses a finished swarm’s status row. |
| Ctrl + A | `—` | Moves the prompt insertion cursor to the beginning of the line. |
| Ctrl + E | `—` | Moves the prompt insertion cursor to the end of the line. |
| Ctrl + \_ / Ctrl + Shift + \- | `edit.undo` | Reverts the last edit. |
| Ctrl + Shift + Z | `edit.redo` | Redoes the last undone text operation. |
| Ctrl + Y | `edit.yank` | Pastes (yanks) text from the kill ring. |
| Ctrl + D | `—` | Forward delete (only when the prompt box is non-empty). |
| F5 | `voice.start_dictation` | Starts or stops voice dictation. |
| F6 | `live.toggle` | Starts a live voice call, or toggles mute during an active call. |
| Shift + F6 | `live.mute` | Mutes or unmutes an active live voice call. |
| F7 | `live.stop` | Ends an active live voice call. |

### Navigation and scrolling

These keys are active inside select panels, menus, and scrollable text boxes.

| Key | TUI Command | Action Behavior |
| --- | --- | --- |
| ↑ / ↓ | `navigation.up` / `navigation.down` | Scrolls highlighted selections up or down by one item. |
| PgUp / Shift + ↑ | `navigation.page_up` / `navigation.half_page_up` | PgUp scrolls the active text viewport up one page; Shift + ↑ scrolls up half a page. |
| PgDn / Shift + ↓ | `navigation.page_down` / `navigation.half_page_down` | PgDn scrolls the active text viewport down one page; Shift + ↓ scrolls down half a page. |
| Ctrl + Home / Ctrl + End | `navigation.go_to_top` / `navigation.go_to_bottom` | Jumps the active viewport directly to the top or bottom. |
| ← / → | `navigation.left` / `navigation.right` | Swaps pages inside multipage structures (like the Session Picker). |
| Tab | `navigation.tab` | Confirms the highlighted slash-command autofill option. |
| F2 | `item.rename` | Renames the highlighted conversation in the conversation picker. |
| F4 | `item.delete` | Deletes the highlighted conversation in the conversation picker. |

### Tool confirmations

These keys are active during confirmation prompts.

| Key | TUI Command | Action Behavior |
| --- | --- | --- |
| y | `confirm.yes` | Authorizes the proposed tool, command, or active artifact. |
| n | `confirm.no` | Rejects the proposed tool, command, or active artifact. |
| Ctrl + G | `—` | Expands a pending shell command into a full-screen editor inside the CLI so you can edit it before approving (fixed shortcut; doesn’t open your external editor). |
| Shift + A | `—` | (Inside Review panel) Approves all generated artifacts in one action (built-in shortcut). |

## Notes

- Available on: Antigravity CLI. A fuller table of defaults is in settings-and-tips.md.
- Source: https://antigravity.google/docs/cli/reference (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.
- Tables with added or changed rows re-synced with https://antigravity.google/docs/cli/reference (retrieved 2026-12-26).
- The chat-only rewind picker in inline mode (`Esc` twice) was added in `v1.5.19+`; the official table no longer carries that annotation.

## Related

- [settings-and-tips.md](./settings-and-tips.md)
- [vim-editor-mode.md](./vim-editor-mode.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
