---
source: https://docs.grok.com/build/settings/reference#toml-values
---

# config.toml: UI

`[ui]`, `[ui.status_line]`, `[ui.display_refresh]` and `[ui.contextual_hints]` keys. Most are also available in `/settings`.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/settings

```toml
[ui]
compact_mode = false
theme = "auto"
show_thinking_blocks = true
```

## Options / Props

| Setting | Section | Values / default | Description |
| --- | --- | --- | --- |
| `compact_mode` | `[ui]` | `true` / `false` (default `false`) | Denser message padding. Also `/compact-mode`. |
| `screen_mode` | `[ui]` | `fullscreen` (default when unset) \| `minimal` | Default render mode for plain `grok`. Restart required. |
| `timestamps` | `[ui]` | `off` \| `minimal` \| `on` (default `on`) | Clock time on messages. `minimal` shows it only on prompts and `Worked for` lines. Also `/timestamps`. |
| `show_timestamps` | `[ui]` | `true` / `false` | Legacy on/off form of `timestamps` (`true` is `on`, `false` is `off`). Use `timestamps`. |
| `show_timeline` | `[ui]` | `true` / `false` (default `false`) | Per-turn tick rail instead of the scrollbar. |
| `page_flip_on_send` | `[ui]` | `true` / `false` (default `true`) | Snap the sent prompt to the top of the viewport. |
| `max_thoughts_width` | `[ui]` | `40`–`500` (default `120`) | Column width for the thoughts panel. |
| `combine_queued_prompts` | `[ui]` | `true` / `false` (default `false`) | Merge consecutive plain follow-ups into one turn. |
| `theme` | `[ui]` | theme name or `auto` / `system` (default Grok Night) | Color theme. `auto` follows OS light/dark. Also `/theme`. |
| `auto_dark_theme` | `[ui]` | theme name (default `groknight`) | Theme when `theme = "auto"` and the OS is dark. |
| `auto_light_theme` | `[ui]` | theme name (default `grokday`) | Theme when `theme = "auto"` and the OS is light. |
| `simple_mode` | `[ui]` | `true` / `false` (default `true`) | Readline prompt editing when `true`; experimental vim prompt keys when `false`. |
| `vim_mode` | `[ui]` | `true` / `false` (default `false`) | Vim keys in the scrollback (not the prompt). Also `/vim-mode`. |
| `prompt_suggestions` | `[ui]` | `true` / `false` (default `true`) | Next-prompt ghost text after each turn (Tab to accept). |
| `mouse_reporting_toggle` | `[ui]` | `true` / `false` (default `false`) | `Ctrl+R` in scrollback toggles terminal mouse capture. |
| `keep_text_selection` | `[ui]` | `flash` (default) \| `hold` \| `word_select` | In-app selection: brief flash, hold, or double-click word / triple-click paragraph select. |
| `cursor_blink` | `[ui]` | `true` / `false` (unset inherits terminal) | Force blinking (`true`) or steady (`false`) block cursor. |
| `show_thinking_blocks` | `[ui]` | `true` / `false` (default `true`) | Show thinking/reasoning blocks while streaming. |
| `tool_call_density` | `[ui]` | `detailed` \| `compact-shells` \| `compact-ungrouped` \| `compact-grouped` \| `compact-all-grouped` (default) | How much of each tool call shows, from full edit diffs and shell output to folded summary rows. Also `/density`. |
| `render_mermaid` | `[ui]` | `auto` (default) \| `on` \| `off` | Mermaid diagrams: clickable open row (`auto`/`on`) or raw source (`off`). |
| `scroll_speed` | `[ui]` | `1`–`100` (default `50`) | Mouse/trackpad scroll speed multiplier. |
| `scroll_mode` | `[ui]` | `auto` (default) \| `wheel` \| `trackpad` | Force wheel vs trackpad when auto-detection is wrong. |
| `scroll_lines` | `[ui]` | `1`–`10` (unset uses terminal profile) | Lines per scroll tick for wheel and trackpad. |
| `invert_scroll` | `[ui]` | `true` / `false` (default `false`) | Reverse vertical scroll direction. |
| `permission_mode` | `[ui]` | `default` \| `ask` \| `auto` \| `always-approve` | Default tool-permission behavior. Enterprise locks use `requirements.toml`. |
| `default_selected_permission` | `[ui]` | `always_allow_all_sessions` \| `allow_command_always` \| `allow_once` (default) \| `reject` | Preselected approval row on the first approval prompt after Grok starts. |
| `remember_tool_approvals` | `[ui]` | `true` / `false` (default `true`) | Show per-tool "Always allow …" options. Restart required. |
| `cancel_subagents_on_turn_cancel` | `[ui]` | `ask` (default when unset) \| `always_stop` \| `always_continue` | When cancelling a turn with running subagents. |
| `hunk_tracker_mode` | `[ui]` | `agent_only` (default) \| `all_dirty` \| `off` | File-change hunk tracking. Restart required. |
| `fork_secondary_model` | `[ui]` | model id (default: main default) | Model for the secondary agent when forking. |
| `voice_keybind_enabled` | `[ui]` | `true` / `false` (default `true`) | Enable Ctrl+Space / F8 for voice dictation (`/voice` still works when off). |
| `voice_capture_mode` | `[ui]` | `hold` (default) \| `toggle` | Hold-to-talk or press-to-toggle voice capture. |
| `voice_stt_language` | `[ui]` | language code or `auto` (default `en` / `[voice].language`) | Speech-to-text language for dictation. |
| `status_line` | `[ui.status_line]` | `builtin` \| `command` \| `disabled` (default) | Live session values, or the output of your own script, in a row at the bottom. Sub-keys: `type`, `items`, `command`, `padding`, `refresh_interval`. See Status line (`/build/features/status-line`). |
| `auto_cadence_enabled` | `[ui.display_refresh]` | `true` / `false` (default `false`) | Match stream/scroll cadence to display refresh rate. Restart required. |
| `undo` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | Ctrl+Z restores a wiped prompt draft. |
| `plan_mode` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | Suggest plan mode (Shift+Tab) for planning-style prompts. |
| `image_input` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | Clipboard image paste tip when the model accepts images. |
| `send_now` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | After queuing a mid-turn follow-up, Enter on empty prompt sends now. |
| `small_screen` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | Suggest `/compact-mode` on short terminals. |
| `word_select` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | After double-click with fold/nav selection, point at Word select in settings. |
| `ssh_wrap` | `[ui.contextual_hints]` | `true` / `false` (default `true`) | Recommend `grok wrap` when SSH lacks a clipboard sink. |

## Notes

- `disable_bypass_permissions_mode` (a `[ui]` key used for enterprise lock) is documented on the Enterprise security controls page.
- Source: https://docs.grok.com/build/settings/reference (retrieved 2026-12-07)

## Related

- [Settings and config scopes](./settings.md)
- [Environment variables](./settings-environment-variables.md)
- [Keyboard shortcuts](./keyboard-shortcuts.md)
- [Enterprise security controls](./enterprise-security-controls.md)
