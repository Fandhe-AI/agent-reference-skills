---
source: https://docs.grok.com/build/keyboard-shortcuts
---

# Terminal UI keyboard shortcuts

This page covers the Terminal UI. For the Agents Window, see [Keyboard shortcuts in the Agents Window](../sdk-api/reference-keyboard-shortcuts.md).

Press `Ctrl+.` (or `Ctrl+X` on Windows and in terminals without the Kitty keyboard protocol) to open this list inside the TUI; entries that do not apply in the current context are dimmed.

The tables give each key's base action; see [While a turn is running](#while-a-turn-is-running) for what changes mid-turn, and [Terminal differences](#terminal-differences) for chords that differ by terminal. To change a key, see [Custom keys](#custom-keys).

## Signature / Usage

### Essentials

| Keys | Action |
| ---- | ------ |
| `Enter` | Send the prompt |
| `Tab` | Move focus between prompt and scrollback |
| `Esc` | Close a menu, overlay, or search |
| `Esc Esc` | Clear the prompt, or open rewind when it is empty |
| `Ctrl+C` | Cancel the running turn. When the prompt is focused and has text, the first press clears the text instead |
| `Shift+Tab` | Cycle mode (Agent / Plan / Ask / Auto when available / Always-approve) |
| `Ctrl+P`, or `?` outside the prompt | Command palette |
| `Ctrl+.` / `Ctrl+X` | Keyboard shortcuts |
| `F2` or `Ctrl+,` | Settings |
| `Ctrl+Q` / `Ctrl+D` | Quit (press twice) |

### While a turn is running

- `Enter` queues the prompt. With `follow_up_behavior` set to `steer` instead of the default `queue` (under `[ui]` in `config.toml`, or Follow-up behavior in `/settings`):
  - The turn picks up the prompt at its next tool or model step.
  - While the turn waits on a subagent or a background command and nothing else is queued, `Enter` acts as send now instead.
- Send now (`Ctrl+Enter` or `Ctrl+I`; see [Terminal differences](#terminal-differences)) cancels the turn and sends the prompt.
  - With send now or `Enter`, a built-in slash command does not cancel the turn: most run right away, and those the agent runs, such as `/compact`, are queued. Send now on `/goal`, `/deep-research`, a skill such as `/create-workflow`, or a saved workflow run as `/<name>` cancels the turn like any other prompt.
  - If the prompt is empty and a follow-up is queued, `Enter` or send now cancels the turn and sends the top one. If the top one is `/compact`, `/flush`, `/dream`, `/loop` or another follow-up that can't be sent now, the turn keeps running and that follow-up waits for it to end. With nothing queued, neither cancels the turn.
  - During `/goal`, the prompt or follow-up steers the goal instead of cancelling the turn.
- `Esc` never cancels the turn; it shows a hint to press `Ctrl+C`. `Esc Esc` does not clear the prompt or open rewind.

### Input

| Keys | Action |
| ---- | ------ |
| `Ctrl+Enter` or `Ctrl+I` | Send now, while a turn is running |
| `Shift+Enter` | Newline—or send, in multiline mode (`Alt+Enter` where `Shift+Enter` is unsupported) |
| `Ctrl+M` | Toggle multiline input |
| `Ctrl+S` or `Alt+S` | Stash the prompt, or restore the stash on an empty prompt |
| `↑` | On an empty prompt, focus the prompt queue if it has entries, or browse prompt history if it has none. Search the history with `/history` |
| `!` | Shell mode, on an empty prompt |

### Scrollback

Focus the scrollback with `Tab`, then navigate. Letter keys, with or without `Shift`, require [vim mode](#vim-mode) (`/vim-mode nav`, or `vim = "nav"` under `[keys]` in `config.toml`); `Ctrl` chords and the arrow-key equivalents always work.

| Keys | Action |
| ---- | ------ |
| `j` / `↓`, `k` / `↑` | Select next / previous entry |
| `Shift+L` / `Shift+→`, `Shift+H` / `Shift+←` | Next / previous turn |
| `Shift+J`, `Shift+K` | Next / previous turn, counted from the top of the view rather than the selection |
| `g`, `Shift+G` | Go to top / bottom |
| `Ctrl+U`, `Ctrl+D` | Scroll half page up / down |
| `Page Up`, `Page Down` | Scroll one page up / down |
| `h` / `←`, `l` / `→` | Collapse / expand the selected entry |
| `e`, `Shift+E` | Expand or collapse one entry / all entries |
| `Ctrl+E` | Toggle all thinking blocks |
| `r` | Toggle raw markdown |
| `y`, `Shift+Y` | Copy content / copy command or path |
| `Enter` or `Ctrl+F` | Open the selected block in the fullscreen viewer |
| `/` | Search scrollback (vim mode) |
| `x` | Kill the selected background task |

### Panels and session

| Keys | Action |
| ---- | ------ |
| `Ctrl+T` | Toggle the [todo pane](../terminal-features/sessions.md) (agent screen) |
| `Ctrl+B` | Send the running command to the background |
| `Ctrl+;` or `Ctrl+'` | Toggle prompt queue |
| `Ctrl+R` | Open sessions (same as `/resume`). When the scrollback is focused and `[ui] mouse_reporting_toggle` is on, it toggles mouse capture instead |
| `Ctrl+L` | Open extensions |
| `Ctrl+G` | Toggle the [tasks pane](../terminal-features/background-tasks.md) |
| `Ctrl+O` | Toggle always-approve |
| `Ctrl+N` | New session (press twice) |
| `Ctrl+M` | Pick model, when the prompt is not focused |
| `Ctrl+\` | Open the [Agent Dashboard](../terminal-features/dashboard.md) |

### Prompt queue

Focus the prompt queue with `Ctrl+;`, or with `↑` on an empty prompt, then act on the selected prompt.

| Keys | Action |
| ---- | ------ |
| `j` / `↓`, `k` / `↑` | Select next / previous queued prompt |
| `e` or `Enter` | Edit the selected prompt; `Enter` saves the edit and `Esc` cancels it |
| `Shift+J`, `Shift+K` | Move the selected prompt down / up |
| `x`, `Delete`, or `Backspace` | Delete the selected prompt |
| `Ctrl+Enter` or `Ctrl+I` | Send now: cancel the running turn and send the selected prompt |

### Vim mode

Vim keys are off by default. The `vim` setting under `[keys]` in `~/.grok/config.toml` says where they work:

| Value | Vim keys work in |
| ----- | ---------------- |
| `off` | Nowhere (default) |
| `nav` | The scrollback, the [Agent Dashboard](../terminal-features/dashboard.md), and pickers |
| `all` | The same places, and the prompt, which then edits as vim does |

`/vim-mode off`, `/vim-mode nav`, and `/vim-mode all` set it from a session, as does **Vim keys** in `/settings`. `/vim-mode` alone turns vim keys off when they are on, and sets `all` when they are off.

#### Normal mode

With `all`, each draft starts in Insert mode, where keys type as usual. `Esc` enters Normal mode, where keys are commands. The prompt's info line shows `INSERT`, `NORMAL`, `VISUAL`, or `VISUAL LINE`, and the cursor is a block outside Insert mode.

| Keys | Action |
| ---- | ------ |
| `h`, `j`, `k`, `l` | Move left, down, up, right |
| `Backspace`, `Space` | Move left or right, going on to the previous or next line |
| `0`, `^`, `$` | Go to the line start, the first non-blank character, the line end |
| `g` `g`, `Shift+G` | Go to the first line, the last line; after a count, to that line |
| `w`, `b`, `e` | Go to the next word, the previous word, the word end. With `Shift`, a word is any run of non-blank characters |
| `f`, `t`, then a character | Go to that character's next match on the line, or just before it. `Shift+F` and `Shift+T` search backward |
| `;`, `,` | Repeat the last find, the same way or the other way |
| `i`, `a`, `Shift+I`, `Shift+A` | Insert before the cursor, after it, before the first non-blank character, at the line end |
| `o`, `Shift+O` | Open a line below or above, and insert there |
| `d`, `c`, `y`, then a motion or text object | Delete, change, or yank (copy). `dd`, `cc`, and `yy` take the line, as `Shift+Y` does for yank |
| `x` or `Delete`, `Shift+X`, `Shift+D` | Delete the character under the cursor, the one before it, or to the line end |
| `s`, `Shift+S`, `Shift+C` | Change the character under the cursor, the line, or to the line end |
| `r`, then a character | Replace the character under the cursor |
| `~`, `Shift+J` | Switch the case of the character under the cursor; join the line below to this one |
| `p`, `Shift+P` | Put what was last deleted or yanked after or before the cursor |
| `u`, `Ctrl+R`, `.` | Undo, redo, repeat the last change |
| `v`, `Shift+V` | Start [Visual mode](#visual-mode), selecting characters or whole lines |

A count before a command repeats it, as in `3w`, or takes that many lines, as in `2dd`. A text object is `i` (inside) or `a` (around), then `w` for a word, a quote character for a quoted string, or a bracket for a bracketed block, as in `ciw` or `da(`. Any other character does nothing in Normal mode.

Normal mode changes what a few of the keys above do:

- `Enter` still sends the prompt.
- `Ctrl+R` redoes instead of opening sessions.
- `Esc` on a draft does nothing, so clear a draft with `Ctrl+C`. On an empty prompt, `Esc Esc` still opens rewind.
- `/`, `@`, and `!` open the slash menu, the file picker, and shell mode from Insert mode only.
- Deleted and yanked text goes to the prompt's own register, not the system clipboard.

#### Visual mode

In Normal mode, `v` selects the characters from where it started to the cursor, and `Shift+V` selects whole lines.

| Keys | Action |
| ---- | ------ |
| `Esc`, `Enter` | Leave Visual mode; `Enter` sends nothing |
| Normal-mode motions, arrow keys, `Home`, `End` | Move the cursor, which is one end of the selection |
| `o`, `Shift+O` | Go to the other end of the selection |
| `d`, `x`, `Delete` | Delete the selection |
| `c`, `s` | Change the selection: delete it and start Insert mode |
| `y` | Yank the selection |
| `Shift+D`, `Shift+C`, `Shift+Y` | Delete, change, or yank the whole lines the selection touches |
| `p`, `Shift+P` | Put in place of the selection. `Shift+P` keeps the register as it was |
| `~`, `u`, `Shift+U` | Switch the selection's case, or make it lowercase or uppercase |
| `r`, then a character | Replace each selected character with it |
| `Shift+J` | Join the selected lines |
| `i` or `a`, then a text object | Select that object, or widen the selection by it |
| `v`, `Shift+V` | Switch between characters and lines; the current mode's own key leaves Visual mode |

A paste replaces the selection. `Ctrl+V` pastes, so there is no block Visual mode.

### Custom keys

To change which keys run an action, write `keybindings.toml` in the Grok home folder: `~/.grok/keybindings.toml`, or `$GROK_HOME/keybindings.toml`. Grok reads the file when it starts, so restart Grok after you change it.

Custom keys are on by default from Grok Build 2.0.15; your build is the first number `grok --version` prints. To turn them off, set `keybindings = false` under `[features]` in `~/.grok/config.toml`, or start Grok with `GROK_KEYBINDINGS=0`. On 2.0.15 or later, where Grok can't load its remote settings, turn them on with `keybindings = true` or `GROK_KEYBINDINGS=1`. On an earlier build, [update Grok](./whats-new.md).

```toml
[agent_screen]
open_sessions = "F7"
copy_last_reply = []

[scrollback_focused]
goto_top = ["Home", "g"]
```

With this file, `F7` opens sessions in place of `Ctrl+R`, copying the last reply has no key, and `Home` goes to the top of the scrollback, as `g` still does in vim mode. A table is a place where keys work, and an entry sets every key of one action; actions the file leaves out keep their defaults. The shortcuts list (`Ctrl+.`) shows the keys in effect.

Write a key as its modifiers, each followed by `+`, and then the key itself. The modifiers are `Ctrl`, `Alt`, `Shift`, and `Super`. The key is one character, `F1` to `F35`, or a name: `Space`, `Enter`, `Esc`, `Tab`, `Backspace`, `Delete`, `Insert`, `Up`, `Down`, `Left`, `Right`, `Home`, `End`, `PageUp`, or `PageDown`. Grok reads `g` and `G` as the same key, so a capital G is `Shift+G`. For a backslash, write `'Ctrl+\'` or `"Ctrl+\\"`. On macOS, `Super` is Cmd, and `Alt` is Option where the terminal sends Option as Alt (Meta).

| Table | Actions |
| ----- | ------- |
| `always` | `open_dashboard` |
| `prompt_focused` | `stash_prompt` |
| `agent_screen` | `copy_last_reply`, `edit_prompt_external`, `model_picker`, `open_sessions`, `open_settings`, `toggle_queue`, `toggle_tasks` |
| `scrollback_focused` | `add_to_chat`, `collapse`, `copy_block_content`, `copy_block_meta`, `expand`, `expand_all_thinking`, `goto_bottom`, `goto_top`, `half_page_down`, `half_page_up`, `next_response`, `next_turn`, `open_block_viewer`, `open_next_link`, `open_prev_link`, `prev_response`, `prev_turn`, `scroll_down`, `scroll_up`, `select_next`, `select_prev`, `toggle_expand_all`, `toggle_fold`, `toggle_mouse_capture`, `toggle_raw` |
| `dashboard_focused` | `dashboard_begin_rename`, `dashboard_open_location_picker`, `dashboard_reorder_down`, `dashboard_reorder_up`, `dashboard_shortcuts_help`, `dashboard_stop`, `dashboard_toggle_grouping`, `dashboard_toggle_pin`, `dashboard_toggle_worktree` |
| `dashboard_overlay` | `dashboard_overlay_stop` |

`always` applies on every screen, `agent_screen` in a session whichever pane has focus, and `dashboard_overlay` in a session opened from the Agent Dashboard. Where `always` and another table that applies both have a key, the other table's action runs; in a session opened from the Agent Dashboard, though, `open_dashboard`'s keys run ahead of `agent_screen`, `prompt_focused`, and `scrollback_focused`. The focused pane can keep a key you give an `agent_screen` action: in the full-screen view, `Tab` never runs such an action from the prompt, and runs it from the scrollback only while the search bar there takes a query.

Some keys give up a built-in use to the action you give them. For example:

| Key | Given to | Built-in use it gives up |
| --- | -------- | ------------------------ |
| `Ctrl+/` | A `dashboard_focused` action | Starting search on the Agent Dashboard; search has no other key |
| `Ctrl+O` | A `dashboard_focused` action | Opening an upgrade offer shown on the Agent Dashboard |
| `Right` | `stash_prompt` | Accepting a prompt suggestion, while there is a draft to stash or a stashed draft to bring back |
| `Ctrl+B` | `stash_prompt` or a `scrollback_focused` action | Sending the running command to the background from that action's pane, when the action runs |

The table of actions above lists the actions of released features; an action of a feature that is still rolling out isn't listed. No other action can be rebound: sending the prompt and quitting, for example, keep their keys. An entry for one of them is a problem with the file, with the three exceptions in the last rule below.

Three actions exist only in some sessions: `edit_prompt_external` in minimal mode, `toggle_tasks` in the full-screen view, and `toggle_mouse_capture` where Grok started with `mouse_reporting_toggle` on under `[ui]`. In minimal mode, only the `prompt_focused` and `agent_screen` tables apply. Grok skips an entry for an action the session doesn't have, and shows no notice for it.

In the full-screen view, `Ctrl+]` [moves to the next session](../terminal-features/dashboard.md) and can't be rebound. Where `Ctrl+]` arrives as `Ctrl+5`, `Ctrl+5` moves to the next session too, until your file gives `Ctrl+5` or `Ctrl+]` to an action the session has. From then on, `Ctrl+5` moves to no session on any screen, and runs that action where its table applies. A `Ctrl+]` that arrives as itself still moves to the next session, whatever the file gives it in `always`, `agent_screen`, `prompt_focused`, or `scrollback_focused`.

Grok checks the whole file before it uses any of it:

- A key that types a character needs `Ctrl`, `Alt`, or `Super`. In `scrollback_focused` and `dashboard_focused`, a letter needs none, with or without `Shift`, and works only while [vim mode](#vim-mode) is on.
- Two actions in one table can't share a key. Keys that arrive alike without the Kitty keyboard protocol count as one key: `Ctrl+\`, `Ctrl+]`, `Ctrl+^`, and `Ctrl+_` with `Ctrl+4` to `Ctrl+7`, and `Ctrl+/` with `Ctrl+7`.
- Without that protocol, a terminal also can't tell `Ctrl+I` from `Tab`, `Ctrl+M` from `Enter`, `Ctrl+[` or `Ctrl+3` from `Esc`, `Ctrl+@` or `Ctrl+2` from `Ctrl+Space`, or `Ctrl+8` from `Backspace`. Only an action that has one of these `Ctrl` keys by default can have it.
- An `agent_screen` or `always` action can't take a key the prompt edits text with, such as `Ctrl+A` or `Ctrl+E`. A key that an `agent_screen` action has by default, such as `Ctrl+R`, is allowed while an `agent_screen` action still has it.
- `open_sessions` can't take a key the welcome screen uses, such as `Ctrl+W`, because it works there too. For the same reason, `open_settings` can't take a key the settings modal uses, such as `PageDown` or `Alt+J`: it closes the modal.
- Four actions can't be given keys. Two of them change Grok's permission mode: `cycle_mode` (`Shift+Tab`) takes no entry of any kind, and `dashboard_cycle_mode` takes only an empty value, `""` or `[]`, under `[dashboard_focused]`. That empty value stops `Shift+Tab` from stepping the mode on the Agent Dashboard; in a session, `Shift+Tab` still cycles it. The other two, `toggle_yolo` under `[agent_screen]` and `dashboard_toggle_auto_approve` under `[dashboard_focused]`, have no key, and nothing runs them. An empty value for either one is accepted and changes nothing, so a file that has such an entry still loads.

A file with any problem in it changes no keys. Grok keeps its defaults and shows a notice with the first problem and its line, at startup or after a switch between the full-screen view and minimal mode. For an `[agent_screen]` table whose second line is `model_picker = "Ctrl+P"`, the command palette's key, the notice reads ``keybindings.toml line 2: `model_picker` and `command_palette` both use Ctrl+P in [agent_screen]. Grok is using the default keys.``

`/doctor` in a session and `grok doctor` in a shell report the same notice, followed by up to five more problems with a key, each with its line, and a count of the rest. If Grok can't read the file, because of a bad table, action, value, or key string, or the file has an entry for an action it can't set, that is the only problem they report.

`grok doctor` can't see your session, so where it and `/doctor` disagree about a key, go by `/doctor`. It also can't always tell whether custom keys are on. It reads `config.toml` and `GROK_KEYBINDINGS`, and of the remote settings at most what this version of Grok last cached for your login. When what it read doesn't turn custom keys on, it still checks the file, and when the file has a problem, adds that the file applies only with the feature on. Then run `/doctor` in a session: it reports the file's problems only when that session reads the file.

## Options / Props

### Terminal differences

- VS Code-family terminals (VS Code, the Grok Build editor, Windsurf, Zed):
  - Quit is `Ctrl+D` only.
  - Send now is `Ctrl+L`.
  - `Ctrl+L` does not open extensions; use `/plugins`.
  - Half-page down is `Shift+D`, in vim mode only.
  - On a local Mac, `Ctrl+;` and `Ctrl+'` often don't arrive, so `Ctrl+4` toggles the prompt queue. `Ctrl+\` arrives as `Ctrl+4` and toggles it as well, so open the Agent Dashboard with `/dashboard`.
  - Use `Alt+Enter` for newlines.
- Apple Terminal:
  - Send now is `Ctrl+O` in the prompt and the prompt queue, since the terminal cannot send `Ctrl+Enter` or `Ctrl+I` as distinct keys.
  - `Ctrl+O` toggles always-approve in other panes, and in the prompt when there is nothing to send now: no turn is running, or the prompt and the prompt queue are both empty. In the prompt queue with no turn running, it does nothing.
- WezTerm needs `enable_kitty_keyboard = true` for `Ctrl+Enter` and `Shift+Enter`.
- Warp on Windows outside WSL, and WSL without the Kitty keyboard protocol in Windows Terminal, in the Windows console, or in a local terminal Grok doesn't recognize: `Ctrl+;` doesn't arrive, so `Ctrl+Y` toggles the prompt queue.

See [Terminal Support](./terminal-support.md) for fixes and diagnostics.

## Notes

- `Ctrl+O` toggles always-approve. The custom keys section says `toggle_yolo` (under `[agent_screen]`) has no key and nothing runs it, so `toggle_yolo` is not the action behind `Ctrl+O`; the source does not give a `keybindings.toml` action name for it.
- Source: https://docs.grok.com/build/keyboard-shortcuts (retrieved 2026-12-23)

## Related

- [Terminal support](./terminal-support.md)
- [Session modes](./modes.md)
- [Slash commands](./slash-commands.md)
