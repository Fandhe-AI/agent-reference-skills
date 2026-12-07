---
source: https://docs.grok.com/build/features/theming
---

# Theming

Run `/theme` (alias `/t`) to open the theme picker with a live preview, `/theme <name>` to switch directly, or set it in `~/.grok/config.toml`.

## Signature / Usage

```toml
[ui]
theme = "tokyonight"
```

Set `theme = "auto"` (alias `"system"`) to track your OS light/dark setting; changes apply within seconds, without a restart. Dark maps to GrokNight and light to GrokDay unless overridden:

```toml
[ui]
theme = "auto"
auto_dark_theme = "tokyonight"
auto_light_theme = "grokday"
```

## Options / Props

| Theme | Names | Truecolor required |
| ----- | ----- | ------------------ |
| GrokNight (default) | `groknight`, `dark` | No |
| GrokDay | `grokday`, `light`, `day` | No |
| TokyoNight | `tokyonight`, `tokyo` | Yes |
| RosePineMoon | `rosepine`, `rose-pine-moon` | Yes |
| OscuraMidnight | `oscura`, `oscura-midnight` | Yes |

## Notes

- On terminals without truecolor, themes are quantized to the available palette and the picker hides the truecolor-only entries. If colors look wrong, see Terminal Support (https://docs.grok.com/build/cli/terminal-support).
- For a denser layout, `/compact-mode` reduces padding and persists the choice. Finer appearance controls (scrollback layout, block styling, animations) live in `~/.grok/pager.toml`.
- Grok Build's themes are a separate product feature from Claude Code themes (anthropic-claude-code skill), OpenAI Codex (openai-codex skill), and OpenCode themes (opencode-usage skill).
- Source: https://docs.grok.com/build/features/theming (retrieved 2026-12-07)

## Related

- [Status line](./status-line.md)
