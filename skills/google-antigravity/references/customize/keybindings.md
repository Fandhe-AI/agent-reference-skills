---
source: https://antigravity.google/docs/settings#keybindings-configuration
---

# CLI keybindings configuration

Customize keyboard shortcuts in the Antigravity CLI TUI by mapping command actions to hotkey sequences in `keybindings.json`.

## Signature / Usage

```text
~/.gemini/antigravity-cli/keybindings.json
```

```json
{
  "cli.clear_screen": ["ctrl+l"],
  "prompt.insert_newline": ["shift+enter", "ctrl+j"],
  "edit.open_editor": ["ctrl+g"]
}
```

Restore defaults by deleting the profile:

```bash
rm ~/.gemini/antigravity-cli/keybindings.json
```

## Notes

- Available on: Antigravity CLI. The JSON structure maps a single TUI command action to an array of hotkey sequences. To disable a default hotkey, map its action to an empty array `[]`.
- If the JSON is malformed or invalid, the CLI falls back to the system defaults for those specific actions and loads the remaining valid mappings.
- Protected keys: the system protects three navigation actions you can't disable: `cli.exit` (Ctrl + D), `cli.escape` (Esc / Ctrl + C), and `cli.enter` (Enter).
- `/keybindings` opens the file in your editor. The default key map is listed in the CLI reference (cli/reference-keybindings.md).
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-07)

## Related

- [settings-cli.md](./settings-cli.md)
- [../cli/reference-keybindings.md](../cli/reference-keybindings.md)
