---
source: https://antigravity.google/docs/cli/vim-editor-mode
---

# Vim editor mode

Edit prompts with modal Vim keybindings instead of the default flat text editor.

## Signature / Usage

Enable in `~/.gemini/antigravity-cli/settings.json`:

```json
{
    "editorMode": "vim",
    "vimInsertFirst": false
}
```

Start each prompt in INSERT mode with a bare Enter that submits:

```json
{
    "editorMode": "vim",
    "vimInsertFirst": true
}
```

Remap submit and newline keys in `~/.gemini/antigravity-cli/keybindings.json` (defaults):

```json
{
    "vim.insert.insert_newline": ["alt+enter", "ctrl+j", "enter", "shift+enter"],
    "vim.insert.submit": ["ctrl+enter", "ctrl+s"],
    "vim.normal.submit": ["ctrl+enter", "ctrl+s"]
}
```

Submit with Enter in INSERT mode too:

```json
{
    "vim.insert.insert_newline": ["alt+enter", "ctrl+j", "shift+enter"],
    "vim.insert.submit": ["ctrl+enter", "ctrl+s", "enter"]
}
```

Show the mode in a custom status line:

```json
{
    "statusLine": {
        "type": "command",
        "command": "~/.gemini/antigravity-cli/statusline.sh",
        "stack_with_default": true
    }
}
```

```bash
#!/bin/bash
input=$(cat)
mode=$(echo "$input" | jq -r '.vim.mode // empty')
[ -n "$mode" ] && printf -- '-- %s -- ' "$mode"
echo "$input" | jq -r '.model.display_name'
```

Count examples in NORMAL mode:

```text
3w     Move forward three words
5j     Move down five lines
2fx    Jump to the second "x" on the line
3dd    Delete three lines
3dw    Delete three words
2d3w   Multiply operator and motion counts (deletes six words)
3x     Delete three characters
3rX    Replace three characters with "X"
3p     Paste three times
3u     Undo three changes
2di(   Delete inside the second enclosing (or next) parenthesized pair
```

## Options / Props

Surfaces affected:

| Surface | What you edit there |
| --- | --- |
| The prompt box | Your message to the agent, including multi-line prompts and slash commands. |
| The comment editor in [`/diff`](https://antigravity.google/docs/cli/commands/diff) | Review comments you leave on a changed file. |
| The comment editor in the artifact review panel | Feedback on a generated [artifact](https://antigravity.google/docs/cli/artifacts) before you accept it. |

Mode switching:

| Command | Action | From mode |
| --- | --- | --- |
| Esc / Ctrl + C | Enter NORMAL mode | INSERT, VISUAL |
| `i` | Insert before the cursor | NORMAL |
| `I` | Insert at the first non-blank character | NORMAL |
| `a` | Insert after the cursor | NORMAL |
| `A` | Insert at the end of the line | NORMAL |
| `o` | Open a line below and insert | NORMAL |
| `O` | Open a line above and insert | NORMAL |
| `v` | Start a character-wise selection | NORMAL |
| `V` | Start a line-wise selection | NORMAL |

Mode badge:

| Mode | Badge |
| --- | --- |
| NORMAL | none |
| INSERT | `-- INSERT --` |
| VISUAL | `-- VISUAL --` |
| VISUAL LINE | `-- V-LINE --` |

Submit behavior:

| Context | Enter | Ctrl + S / Ctrl + Enter | `ZZ` |
| --- | --- | --- | --- |
| NORMAL mode | Submit | Submit | Submit |
| INSERT mode | Insert a newline | Submit | — |
| INSERT mode, insert-first on | Submit | Submit | — |

Motions:

| Key | Motion |
| --- | --- |
| `h` `l` | Left, right |
| `j` `k` | Down, up |
| `0` `$` | Start of line, end of line |
| `^` | First non-blank character on the line |
| `w` `b` `e` | Next word, previous word, end of word |
| `W` `B` `E` | Same, treating whitespace-delimited chunks as words |
| `gg` `G` | Start of input, end of input |
| `f{char}` `F{char}` | Jump onto the next or previous `{char}` |
| `t{char}` `T{char}` | Stop one character short of the next or previous `{char}` |
| `;` `,` | Repeat the last `f`/`F`/`t`/`T` forward, backward |

Single-key commands:

| Key | Action |
| --- | --- |
| `x` | Delete the character under the cursor |
| `r{char}` | Replace the character under the cursor with `{char}` |
| `D` `C` | Delete or change from the cursor to the end of the line |
| `o` `O` | Open a new line below or above and enter INSERT mode |
| `p` `P` | Paste after or before the cursor |
| `u` `U` | Undo, redo. Ctrl + R does not redo; it opens artifact review |

Operators:

| Operator | Action | Word forms | Whole line |
| --- | --- | --- | --- |
| `d` | Delete | `dw` `de` `db` | `dd` |
| `c` | Change (delete, then enter INSERT mode) | `cw` `ce` `cb` | `cc` |
| `y` | Yank | `yw` `ye` `yb` | `yy` |

Text objects:

| Object | Selects |
| --- | --- |
| `iw` `aw` | A word, with or without surrounding whitespace |
| `iW` `aW` | A whitespace-delimited chunk |
| `i"` `a"` `i'` `a'` | Text in single or double quotes |
| `i(` `a(` `i)` `a)` | Text in parentheses |
| `i[` `a[` `i]` `a]` | Text in square brackets |
| `i{` `a{` `i}` `a}` | Text in braces |

Selections (VISUAL):

| Key | Action on the selection |
| --- | --- |
| `d` `x` | Delete |
| `c` | Change |
| `y` | Yank |
| `r{char}` | Replace every selected character with `{char}` |
| `~` | Toggle case |
| `u` `U` | Lowercase, uppercase |

## Notes

- Off by default. Enable via `/settings` > **Editor Mode** > `vim`, and optionally **Insert First**, or via `settings.json`. **Insert First** appears only when Editor Mode is `vim`. Vim mode also adds a `vim` tab to the help overlay and a mode badge to the status line; press ? in NORMAL mode or run `/help` > `vim` for a cheat sheet.
- `editorMode` is unrelated to the `editor` setting: `editor` picks the external program Ctrl + G launches; `editorMode` controls modal editing in the prompt.
- Starts in NORMAL; `i` to type, Esc to return. `ZZ` submits from NORMAL and VISUAL mode. Enter always submits in NORMAL mode; remapping `vim.normal.submit` adds keys and never removes Enter. Motions, operators, and text objects are fixed and can't be remapped.
- Counts (up to `9999`) prefix motions, operators, single-key actions, and text objects; `3G` / `3gg` jump to line 3; Esc cancels a pending count. Repeating with `.` isn't supported. There is a single unnamed register; deletes fill it. Paste is linewise-aware (`dd`/`yy` text pastes on a new line). `cw` changes to the end of the current word. Backticks work as text-object delimiters for inline code.
- In VISUAL mode `~`, `u`, `U` change case; in NORMAL mode `u`/`U` are undo/redo.
- Pressing / or ! in NORMAL mode inserts the character and enters INSERT mode (for example `/settings` or `!ls -la`).
- A custom status line replaces the built-in badge unless `stack_with_default` is `true`. The payload's `vim` object (`mode`: `NORMAL`, `INSERT`, `VISUAL`, `VISUAL LINE`) is absent when Vim mode is off; `vim.mode` reports `NORMAL` where the built-in badge shows nothing.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/vim-editor-mode (retrieved 2026-12-07)

## Related

- [statusline.md](./statusline.md)
- [reference-settings.md](./reference-settings.md)
- [reference-keybindings.md](./reference-keybindings.md)
