---
source: https://docs.grok.com/build/cli/terminal-support
---

# Terminal support

Grok draws its interface with terminal escape sequences for color, clipboard, mouse, and full-screen control, and some terminals, multiplexers, and SSH sessions handle these differently. Run `/terminal-setup` inside Grok to see what was detected, which clipboard routes are active, and any issues with fixes.

## Signature / Usage

Colors look wrong: set `COLORTERM=truecolor` in your shell profile. Inside tmux, also enable 24-bit RGB:

```text
# ~/.tmux.conf
set -g default-terminal "tmux-256color"
set -as terminal-features ",*:RGB"
set -g set-clipboard on
set -g allow-passthrough on
```

The last two lines also fix clipboard and notification passthrough; reload with `tmux source-file ~/.tmux.conf`.

## Notes

### Copy does not reach my clipboard

- Grok writes to the native OS clipboard, to the tmux paste buffer inside tmux, and emits OSC 52 for remote cases (SSH, containers, Linux). Two common blockers:
  - iTerm2 ignores OSC 52 until you enable Settings → General → Selection → "Applications in terminal may access clipboard".
  - Apple Terminal ignores OSC 52 entirely, so copies over SSH cannot reach your local clipboard. Wrap the remote command instead: `grok wrap ssh user@host` runs it in a local PTY that intercepts OSC 52 and writes to your clipboard. The same works for `grok wrap docker exec ...` and `grok wrap kubectl exec ...`. `grok wrap` is experimental.

### Keyboard chords do not work

- WezTerm: add `config.enable_kitty_keyboard = true` to `wezterm.lua`, then restart; this fixes `Ctrl+Enter` (send now) and `Shift+Enter` (newline).
- Terminals in VS Code, the Grok Build editor, Windsurf, and Zed cannot distinguish `Shift+Enter` from `Enter`; use `Alt+Enter` for newlines. The same applies to VS Code over SSH.
- Zellij intercepts many Ctrl chords. On Zellij 0.41+, switch to the "Unlock-First (non-colliding)" preset (`Ctrl+O` → `c` → Change Mode Behavior), then `Ctrl+G` temporarily unlocks Zellij when you need it.
- Apple Terminal lacks the Kitty keyboard protocol, so it cannot send `Ctrl+Enter` or `Ctrl+I` as distinct keys. For its send-now chord, see the Terminal differences section of the keyboard shortcuts page.
- tmux holds each `Esc` for its `escape-time`; above 50 ms, `Esc` arrives late, a key pressed in that time merges with it into an `Alt` chord, and a quick `Esc Esc` counts as one press. Add `set -sg escape-time 10` to the tmux config and reload (`/doctor`, the same check as `/terminal-setup`, reports it).
- Keys set in `keybindings.toml` do nothing: run `/doctor`, which names problems in a refused file. Otherwise restart if the file changed, or the build may be older than 2.0.15, custom keys may be off, the action may not exist in this session, vim mode may be off for a letter bound without `Ctrl`/`Alt`/`Super` in `scrollback_focused` or `dashboard_focused`, or a key in `always` may give way to the same key in another table.

### No fullscreen, or mouse scrolling stops

- Grok intentionally runs inline under Zellij and tmux control mode (`tmux -CC`); force fullscreen with `alt_screen = "always"` under `[terminal]` in `~/.grok/pager.toml`, or disable it anywhere with `--no-alt-screen`.
- If your terminal's native scrollbar takes over, mouse reporting is off: Apple Terminal re-enables it under View → Allow Mouse Reporting (`Cmd+R`); iTerm2 under Settings → Profiles → Terminal → "Enable mouse reporting".
- Still stuck? Run `/feedback`.
- Source: https://docs.grok.com/build/cli/terminal-support (retrieved 2026-12-24)

## Related

- [Keyboard shortcuts](./keyboard-shortcuts.md)
- [CLI reference](./cli-reference.md)
