---
source: https://geminicli.com/docs/reference/keyboard-shortcuts
---

# Customizing keybindings

Add alternative keybindings or remove default keybindings with a `keybindings.json` file in the home gemini directory (typically `~/.gemini/keybindings.json`).

## Signature / Usage

The configuration uses a JSON array of objects, similar to VS Code's keybinding schema. Each object must specify a `command` from the keyboard shortcuts reference tables and a `key` combination or an array of `keys`.

Adapted (not in the official docs): the fence is labelled `jsonc` instead of `json` because the block keeps the source's `//` comments; Gemini CLI parses `keybindings.json` with a comment-aware parser, so the block is valid as written.

```jsonc
[
  {
    "command": "edit.clear",
    "key": "cmd+l"
  },
  {
    // prefix "-" to unbind a key
    "command": "-app.toggleYolo",
    "key": "ctrl+y"
  },
  {
    // unbind multiple keys in a single entry
    "command": "-input.newline",
    "keys": ["alt+enter", "ctrl+enter", "shift+enter", "ctrl+j"]
  },
  {
    // bind multiple keys in a single entry
    "command": "input.newline",
    "keys": ["enter", "shift+enter"]
  },
  {
    "command": "input.submit",
    "key": "ctrl+y"
  },
  {
    // multiple modifiers
    "command": "cursor.right",
    "key": "shift+alt+a"
  },
  {
    // Some mac keyboards send "Å" instead of "shift+option+a"
    "command": "cursor.right",
    "key": "Å"
  },
  {
    // some base keys have special multi-char names
    "command": "cursor.right",
    "key": "shift+pageup"
  }
]
```

## Options / Props

| Name | Description |
| --- | --- |
| `command` | A command from the reference tables. Prefix a minus sign (`-`) to the command name to unbind. |
| `key` | A single key combination. |
| `keys` | An array of key combinations. The first key in `keys` acts as the primary shortcut displayed in the UI. |

### Key modifiers

- `ctrl`
- `shift`
- `alt` (synonyms: `opt`, `option`)
- `cmd` (synonym: `meta`)

### Base keys

The base key can be any single unicode code point or any of the following special keys:

- **Navigation**: `up`, `down`, `left`, `right`, `home`, `end`, `pageup`, `pagedown`
- **Actions**: `enter`, `escape`, `tab`, `space`, `backspace`, `delete`, `clear`, `insert`, `printscreen`
- **Toggles**: `capslock`, `numlock`, `scrolllock`, `pausebreak`
- **Function Keys**: `f1` through `f35`
- **Numpad**: `numpad0` through `numpad9`, `numpad_add`, `numpad_subtract`, `numpad_multiply`, `numpad_divide`, `numpad_decimal`, `numpad_separator`

## Notes

- **Unbinding**: To remove an existing or default keybinding, prefix a minus sign (`-`) to the `command` name. You can unbind multiple keys in a single entry using `keys`.
- **Multiple Keys**: You can provide an array of key combinations using `keys` instead of (or in addition to) `key`.
- **No Auto-unbinding**: The same key can be bound to multiple commands in different contexts at the same time. Therefore, creating a binding does not automatically unbind the key from other commands.
- **Explicit Modifiers**: Key matching is explicit. For example, a binding for `ctrl+f` will only trigger on exactly `ctrl+f`, not `ctrl+shift+f` or `alt+ctrl+f`.
- **Literal Characters**: Terminals often translate complex key combinations (especially on macOS with the `Option` key) into special characters, losing modifier and keystroke information along the way. For example, `shift+5` might be sent as `%`. In these cases, you must bind to the literal character `%` as bindings to `shift+5` will never fire. To see precisely what is being sent, enable `Debug Keystroke Logging` and hit f12 to open the debug log console.
- Adapted from the official docs: the example block is labelled `jsonc` because it keeps the source's `//` comments; Gemini CLI v0.72.1 loads `keybindings.json` with `parse` from the `comment-json` package (`packages/cli/src/ui/key/keyBindings.ts`), so comments are accepted in that file.
- Gemini CLI's `keybindings.json` is distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) keybinding configuration.
- Source: https://geminicli.com/docs/reference/keyboard-shortcuts (v0.72.1, retrieved 2026-12-07)

## Related

- [keyboard-shortcuts.md](./keyboard-shortcuts.md)
- [keyboard-vi-mode.md](./keyboard-vi-mode.md)
