---
source: https://antigravity.google/docs/themes#antigravity-cli
---

# Custom themes: Antigravity CLI color schemes

Customize the colors in Antigravity CLI with built-in schemes, adaptive light and dark mode, or your own theme files. Import community terminal themes from GitHub or a local file, or author a native JSON theme with UI and syntax color overrides.

## Signature / Usage

Import a theme (`/theme add` is an alias):

```text
/theme import https://github.com/tinted-theming/schemes/blob/spec-0.11/base16/catppuccin-mocha.yaml
/theme import ~/Downloads/tokyonight_night.ghostty
```

Scaffold a starter JSON file in `~/.gemini/antigravity-cli/themes/` and open it in your configured editor (`editor` in `settings.json`, which defaults to `$EDITOR`):

```text
/theme new "My Tokyo Night"
```

Native JSON format:

```json
{
  "name": "My Tokyo Night",
  "base": "tokyo night",
  "paintScreen": false,
  "colors": {
    "accent": "#ff79c6",
    "userFg": "#7aa2f7",
    "addBg": "#1c2d26"
  },
  "code": {
    "comment": "#6272a4"
  }
}
```

Assign custom themes to `adaptive` mode in `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "colorScheme": "adaptive",
  "lightColorScheme": "Catppuccin Latte",
  "darkColorScheme": "My Tokyo Night"
}
```

Ask the agent to write a theme file:

```text
Create a custom dark CLI theme called "Amber Dusk" in ~/.gemini/antigravity-cli/themes/amber-dusk.json with a deep warm charcoal background, amber accents, teal links, and paintScreen enabled.
```

## Options / Props

### `/theme` commands

| Command | Alias | Description |
| --- | --- | --- |
| `/theme` | — | Open the interactive **Color Scheme** picker with live preview. |
| `/theme <name>` | — | Switch directly to any built-in or custom color scheme by name. |
| `/theme import <path-or-github-url>` | `add` | Import a theme from a local file path or GitHub file URL into `~/.gemini/antigravity-cli/themes/` and activate it. |
| `/theme new <name>` | — | Scaffold a starter native JSON theme file in `~/.gemini/antigravity-cli/themes/` and open it in `$EDITOR`. |
| `/theme delete <name>` | `remove`, `rm` | Delete a custom color scheme file and fall back to defaults if it was active. |

### Supported import formats

| Format | File extensions | Common GitHub sources |
| --- | --- | --- |
| **Base16 and Base24 YAML** | `.yaml`, `.yml` | `tinted-theming/schemes` (Solarized, Tokyo Night, Catppuccin, Gruvbox, Nord, Dracula, Rosé Pine) |
| **Ghostty** | Extensionless, `.ghostty`, `.conf` | `folke/tokyonight.nvim/extras/ghostty`, `mbadolato/iTerm2-Color-Schemes/ghostty` |
| **Windows Terminal JSON** | `.json` | `mbadolato/iTerm2-Color-Schemes/windowsterminal` |
| **iTerm2** | `.itermcolors` | `mbadolato/iTerm2-Color-Schemes/schemes` |
| **Native Antigravity JSON** | `.json` | Created with `/theme new` or `/theme import` |

### Top-level properties

| Key | Type | Description |
| --- | --- | --- |
| **`name`** | string | Display name shown in `/theme` and saved in `settings.json`. Defaults to the filename if omitted. |
| **`base`** | string | Optional built-in scheme to inherit from: `dark`, `light`, `solarized dark`, `solarized light`, `tokyo night`, `colorblind-friendly dark`, `colorblind-friendly light`, or `terminal`. |
| **`light`** | boolean | Optional light or dark polarity used by `adaptive` mode. When omitted, the CLI infers polarity from `base` or the relative luminance of `bg`. |
| **`paintScreen`** | boolean | Optional (default `false`). When `true`, sets your terminal's default background, foreground, and cursor colors using OSC 10, 11, and 12 while the scheme is active. |
| **`cursor`** | string | Optional terminal cursor color used when `paintScreen` is `true` (defaults to `accent` when omitted). |
| **`chromaStyle`** | string | Optional built-in Chroma syntax theme name (for example, `"dracula"` or `"monokai"`) used for fenced Markdown code blocks and whole-file highlighting. Inline diff lines continue to use `code` tokens. |
| **`colors`** | object | Map of UI color role keys (alias: `overrides`). |
| **`code`** | object | Map of syntax highlighting token keys. |

### `colors`

All 23 UI color keys supported under `colors` (or its alias `overrides`). Key matching is case-insensitive and ignores underscores, hyphens, and spaces; set a key to `"none"` or `""` to clear an inherited color.

| Key | Aliases | Controls |
| --- | --- | --- |
| **`bg`** | `background` | Primary surface background (also used for OSC 11 screen painting when `paintScreen` is `true`, and to infer light or dark polarity when `light` is omitted). |
| **`fg`** | `foreground`, `text` | Primary body text foreground (and OSC 10 fallback when `paintScreen` is `true`). |
| **`accent`** | `primary` | Highlights, active selections, prompt chevron, active tabs, and cursor fallback. |
| **`border`** | — | Panel borders and horizontal separators. |
| **`userFg`** | `user` | User prompt messages and inline artifact comments. |
| **`agentFg`** | `agent`, `success` | Agent and success indicators (completed tool or subagent status, approval buttons). |
| **`addFg`** | `diffAddFg` | Added lines foreground and `+` marker in diffs (also low effort indicator). |
| **`addBg`** | `diffAdded`, `diffAddBg` | Background tint for added lines in diffs. |
| **`addWordBg`** | `diffAddWordBg` | Stronger background highlight for intra-line added words in diffs. |
| **`removeFg`** | `diffRemoveFg` | Removed lines foreground and `-` marker in diffs. |
| **`removeBg`** | `diffRemoved`, `diffRemoveBg` | Background tint for removed lines in diffs. |
| **`removeWordBg`** | `diffRemoveWordBg` | Stronger background highlight for intra-line removed words in diffs. |
| **`lineNumFg`** | `lineNum` | Line numbers in diffs and file or artifact viewers. |
| **`toolFg`** | `tool` | Tool names and active working or running indicators. |
| **`taskFg`** | `task` | Task headers. |
| **`errorFg`** | `error` | Error messages, failed status, and reject buttons. |
| **`warningFg`** | `warning` | Warnings, medium effort, and auto-mode indicators. |
| **`linkFg`** | `link` | Hyperlinks and open-file buttons. |
| **`mutedFg`** | `muted` | Secondary text (tool arguments, picker descriptions, compaction markers). |
| **`dimFg`** | `dim` | Tertiary or subtle text (hints, paths, scroll thumbs, inactive labels). |
| **`hoverBg`** | `hover` | Background highlight for the row under the mouse cursor. |
| **`searchBg`** | `search` | Background highlight for search matches. |
| **`searchActiveBg`** | `searchActive` | Background highlight for the focused search match. |

### `code`

All 13 syntax token keys supported under `code`:

| Key | Aliases | Controls |
| --- | --- | --- |
| **`keyword`** | — | Language keywords (`func`, `return`, `if`). |
| **`string`** | — | String literals. |
| **`comment`** | — | Code comments (rendered italic). |
| **`number`** | — | Numeric literals. |
| **`type`** | — | Built-in and declared types. |
| **`func`** | `function` | Function declarations and calls. |
| **`atom`** | `constant` | Language constants (`true`, `false`, `nil`). |
| **`variable`** | — | Plain identifiers and variables. |
| **`builtin`** | — | Built-in functions (`len`, `make`). |
| **`operator`** | — | Operators (`:=`, `+`, `<=`). |
| **`meta`** | `decorator` | Decorators and annotations. |
| **`property`** | `attribute` | Object properties and attributes. |
| **`tag`** | — | Markup tags (HTML and XML). |

### Color values

| Format | Example |
| --- | --- |
| 6-digit or 3-digit hex | `#rrggbb` or `#rgb` |
| RGB functional notation | `rgb(r,g,b)` |
| ANSI 256-color index | `"0"`–`"255"` or `ansi256(n)` |
| Named ANSI color | `ansi:red` |

## Notes

- Available on: Antigravity CLI. Custom color schemes and `/theme import`, `/theme new`, and `/theme delete` require `v1.6.1+`. The changelog lists the `/theme` command itself from `v1.5.24`, and `adaptive` works from `v1.5.23+`. For App theme plugins, see [themes-app.md](./themes-app.md); the two use different files.
- Theme directory: store one file per custom color scheme in `~/.gemini/antigravity-cli/themes/`. Your active choice is saved by name in `~/.gemini/antigravity-cli/settings.json` (`colorScheme`, `lightColorScheme`, and `darkColorScheme`).
- Picker: `/theme` opens the **Color Scheme** picker with a live preview. Select **+ New custom theme…** to import from a GitHub URL or local file (**Import from local file or GitHub URL**) or to create a starter file in `$EDITOR`. Press d or Delete on a custom scheme to remove its file from the themes directory. Typing `/theme` in the prompt box shows an inline hint with Tab completion for subcommands and loaded scheme names.
- Remote imports: `github.com/.../blob/...` and `github.com/.../raw/...` links are rewritten to `raw.githubusercontent.com`; direct `raw.githubusercontent.com/...` and `gist.githubusercontent.com/...` URLs are also accepted. Only `https://` URLs on GitHub hosts are allowed, with a 256 KiB file size limit and a 10-second timeout.
- `/theme import` converts the source into a self-contained native JSON file and activates it immediately. To keep a sparse `"base"` override file intact rather than expanding it, place the file directly in the themes directory or create it with `/theme new`.
- When inheriting from a non-`terminal` scheme (or specifying `bg`), missing diff tints (`addBg`, `addWordBg`, `removeBg`, `removeWordBg`), `hoverBg`, and `searchBg` are derived automatically by blending foreground and accent colors onto `bg`.
- Live auto-reload: interactive sessions scan the themes directory at startup and watch it (including symlinked theme directories, and the parent directory if `themes/` is created after startup) for additions, edits, renames, and removals. Edits to `colors` apply right away in the active session and the `/theme` picker.
- If an active or previewed theme file becomes invalid (for example, incomplete JSON while saving), the CLI falls back to `terminal`, logs a warning, and restores the custom theme once the file is valid again.
- New or edited `code.*` tokens apply immediately to whole-file highlighting and inline diffs. Fenced Markdown code blocks pick them up after you restart the CLI (unless an explicit built-in `chromaStyle` is set).
- Adaptive mode: each custom theme has a light or dark polarity (set with `"light": true` or `"light": false`, or inferred from `base` or `bg`), so it appears in the matching **Light** or **Dark** picker under `/config` > **Color Scheme** when `colorScheme` is `"adaptive"`.
- Antigravity CLI themes are separate from the themes of Claude Code (anthropic-claude-code), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli).
- Source: https://antigravity.google/docs/themes (retrieved 2026-12-23)

## Related

- [themes-app.md](./themes-app.md)
- [settings-cli-options.md](./settings-cli-options.md)
- [../cli/reference-settings.md](../cli/reference-settings.md)
- [../cli/statusline.md](../cli/statusline.md)
