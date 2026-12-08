---
source: https://docs.grok.com/build/agents-window/reference/keyboard-shortcuts
---

# Agents Window Keyboard Shortcuts

Keyboard shortcuts in the Grok Build Agents Window. For the Terminal UI see Keyboard shortcuts in the Terminal UI.

## Signature / Usage

Show all shortcuts with `Cmd R` / `Ctrl R` then `Cmd S` / `Ctrl S`, or open the command palette with `Cmd Shift P` / `Ctrl Shift P` and search for `Keyboard Shortcuts`.

```text
Cmd Shift P
```

## Options / Props

### General

| Shortcut | Action |
| --- | --- |
| `Cmd I` / `Ctrl I` | Toggle Sidepanel (unless bound to mode) |
| `Cmd L` / `Ctrl L` or `Cmd K` / `Ctrl K` | Toggle Sidepanel (unless bound to mode) |
| `Cmd E` / `Ctrl E` | Toggle Agent layout |
| `Cmd .` / `Ctrl .` | Mode Menu |
| `Cmd /` / `Ctrl /` | Loop between AI models |
| `Cmd Shift J` / `Ctrl Shift J` | Grok Build settings |
| `Cmd Shift Space` / `Ctrl Shift Space` | Toggle Voice Mode (dictation) |
| `Cmd ,` / `Ctrl ,` | General settings |
| `Cmd Shift P` / `Ctrl Shift P` | Command palette |

### Chat

| Shortcut | Action |
| --- | --- |
| `Return` / `Enter` | Queue message (default) |
| `Cmd Return` / `Ctrl Enter` when typing | Force send message |
| `Cmd Shift Backspace` / `Ctrl Shift Backspace` | Cancel generation |
| `Cmd Shift L` / `Ctrl Shift L` with code selected | Add selected code as context |
| `Cmd V` / `Ctrl V` with code or log in clipboard | Add clipboard as context |
| `Cmd Shift V` / `Ctrl Shift V` with code or log in clipboard | Add clipboard to input box |
| `Cmd Return` / `Ctrl Enter` with suggested changes | Accept all changes |
| `Cmd Shift Backspace` / `Ctrl Shift Backspace` with suggested changes | Reject all changes |
| `Tab` | Cycle to next message |
| `Shift Tab` | Rotate between Agent modes |
| `Cmd Opt /` / `Ctrl Alt /` | Model toggle |
| `Cmd N` / `Ctrl N` / `Cmd R` / `Ctrl R` | New chat |
| `Cmd T` / `Ctrl T` | New chat tab |
| `Cmd [` / `Ctrl [` | Previous chat |
| `Cmd ]` / `Ctrl ]` | Next chat |
| `Cmd W` / `Ctrl W` | Close chat |
| `Escape` / `Esc` | Unfocus field |

### Code selection and context

| Shortcut | Action |
| --- | --- |
| `@` | @-mentions |
| `/` | Shortcut Commands |
| `Cmd Shift L` / `Ctrl Shift L` | Add selection to Chat |
| `Cmd L` / `Ctrl L` or `Cmd K` / `Ctrl K` | Add selection to new chat |
| `Cmd →` / `Ctrl →` | Accept next word of suggestion |
| `Cmd Return` / `Ctrl Enter` | Search codebase in chat |
| Select code, `Cmd C` / `Ctrl C`, `Cmd V` / `Ctrl V` | Add copied reference code as context |
| Select code, `Cmd C` / `Ctrl C`, `Cmd Shift V` / `Ctrl Shift V` | Add copied code as text context |

### Tab

| Shortcut | Action |
| --- | --- |
| `Tab` | Accept suggestion |
| `Cmd →` / `Ctrl →` | Accept next word |

## Notes

- Grok Build's keybindings use VS Code Key Bindings (https://code.visualstudio.com/docs/getstarted/keybindings) as a baseline, and all of them, including Grok Build-specific features, can be remapped in Keyboard Shortcuts settings.
- Source: https://docs.grok.com/build/agents-window/reference/keyboard-shortcuts (retrieved 2026-12-07)

## Related

- [Extension API (vscode.cursor)](./extension-api.md)
