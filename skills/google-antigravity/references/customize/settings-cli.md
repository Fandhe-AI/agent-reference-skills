---
source: https://antigravity.google/docs/settings
---

# Antigravity CLI settings file, panel, and rendering modes

Where the CLI stores preferences (`settings.json`), how it reads and saves them, the interactive `/config` panel, command-line overrides, and rendering modes.

## Signature / Usage

```text
~/.gemini/antigravity-cli/settings.json
```

```json
{
  "$schema": "https://antigravity.google/schemas/v1/settings.json",
  "agentMode": "accept-edits",
  "colorScheme": "tokyo night",
  "notifications": true
}
```

```bash
agy --sandbox --model="Gemini 4 Hydrogen"
```

```text
Sandbox Mode                 on (overridden by --sandbox)
```

## Options / Props

| Other configuration file | Location |
| --- | --- |
| Keyboard shortcuts | `~/.gemini/antigravity-cli/keybindings.json` (`/keybindings` opens the file in your editor) |
| Hooks | `~/.gemini/config/hooks.json` for all workspaces, or `<workspace>/.agents/hooks.json` for one workspace (`/hooks` adds, edits, and turns hooks on or off, and saves new hooks to the global file) |
| MCP servers | `~/.gemini/config/mcp_config.json` for all workspaces (manage with `/mcp`), or `<workspace>/.agents/mcp_config.json` for one workspace |
| Plugins | `~/.gemini/config/plugins/<plugin>/`, or `<workspace>/.agents/plugins/<plugin>/` for one workspace (each plugin can have a `plugin.json` manifest) |

| Rendering Mode (`altScreenMode`) | Behavior |
| --- | --- |
| `default` (**native terminal (inline)**) | Renders the conversation inline in your terminal's scrollback and opens full-screen views, such as the diff viewer, the artifact viewer, and `/help`, in the alternate screen. |
| `always` (**full screen (altscreen)**) | Runs the whole TUI in the alternate screen, with its own scrollback, mouse-wheel scrolling, custom rendered scrollbar, and clean terminal state restoration on exit. Best for local sessions in advanced terminal emulators (such as iTerm2, Ghostty, or WezTerm). |
| `never` (`settings.json` only) | Never uses the alternate screen, even for full-screen views; output is rendered sequentially in your terminal's stdout, preserving session history in the native scrollback and not capturing mouse input. Best for remote SSH terminals, `tmux` or `screen`, and low-bandwidth sessions. |

## Notes

- Available on: Antigravity CLI.
- Settings are persisted as plain JSON using sparse persistence: only values that differ from system defaults are written. Antigravity publishes a JSON Schema for `settings.json` (`https://antigravity.google/schemas/v1/settings.json`; the page links it as `/schemas/v1/settings.json`) so editors such as VS Code and JetBrains IDEs offer autocomplete, hover descriptions, and validation when you add a `$schema` key at the top. The CLI ignores `$schema` and keeps it when it saves the file.
- Hooks don't go in `settings.json`: the CLI keeps a `hooks` key there but never loads it. When two MCP files use the same server name, the server that is already running keeps it, so use names that differ from your global servers.
- Reading and saving: only non-default values are saved when you change a setting with `/config`, `/model`, `/effort`, `/thinking`, `/statusline`, `/title`, or `/permissions`, or choose to always allow or deny an action at a permission prompt; setting an option back to its default removes its key. The CLI replaces the file in one step and makes it readable only by your user (`0600`). When the CLI starts with a valid file it rewrites it in its own format, which also removes keys set to their defaults. Unknown keys (such as `$schema` or a setting from a newer version) are ignored and kept when saving.
- Problems are reported before your session starts: if a key has the wrong type or an unrecognized value, or the file isn't valid JSON, the CLI opens a **Settings Error** screen naming the file and problem, with three choices: **Exit and fix manually**; **Continue with defaults this session** (for an invalid value, uses the default for that key and drops the invalid value the next time a setting is saved; if the file isn't valid JSON, uses all defaults and doesn't save any setting changes until you fix the file); **Overwrite the file with defaults** (after confirmation, saves a copy next to it as `settings.json.corrupted.<timestamp>` and resets every setting to its default, including the permission rules in the file).
- Interactive panel: type `/config` (alias `/settings`) to open the **Settings** panel below the prompt; navigate with ↑/↓ or type to filter in **Search**; press ←/→ to change the highlighted setting, or Enter to open its options and Enter again to save (changes are saved right away); Esc closes the panel (the first Esc clears a typed search; in an open option list, Esc cancels).
- Command-line flags override persistent preferences for the current session only and aren't saved to `settings.json`; when a flag overrides a setting, `/config` names the flag after that setting's value.
- Setting `altScreenMode` to `never` keeps full-screen views inline too; if your terminal doesn't support the alternate screen, the CLI always renders inline.
- See settings-cli-options.md for the option reference, settings-cli-object-settings.md for object-valued keys, and the CLI reference (cli/reference-settings.md) for one table of every key.
- The CLI `settings.json` is Antigravity-specific; it is not the Claude Code settings file (anthropic-claude-code), Codex `config.toml` (openai-codex), OpenCode config (opencode-usage), or Gemini CLI `settings.json` (google-gemini-cli), even though the file names can coincide.
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-23)

## Related

- [settings-cli-options.md](./settings-cli-options.md)
- [settings-cli-object-settings.md](./settings-cli-object-settings.md)
- [keybindings.md](./keybindings.md)
- [../cli/reference-settings.md](../cli/reference-settings.md)
