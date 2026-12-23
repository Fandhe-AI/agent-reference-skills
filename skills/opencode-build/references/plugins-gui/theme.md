---
source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands
---

# Theme

Add a color theme, read the current one, and color UI with semantic tokens.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands

```ts
const Theme = ctx.GetService("Theme")
const Sessions = ctx.GetService("Sessions")
const Commands = ctx.GetService("Commands")

Theme.SetScheme("dark")
Sessions.SetOwner(sessionId, { badge: "Acme", hideFromList: false })
Commands.Run("settings")
```

Use semantic color tokens such as `surface-1` or `status-danger` so your UI follows the theme. Keep `ui.hex("#RRGGBB")`
for literal colors.

## Options / Props

### ThemeSpec

A color theme, listed in Settings › Appearance as `<plugin>:<id>`. Desktop's plugin API calls it `Theme`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `name` | `string` | The name the theme list shows. |
| `light` | `ThemeVariant` | The light scheme. |
| `dark` | `ThemeVariant` | The dark scheme. |

### ThemeVariant

One color scheme of a theme.

| Field | Type | Description |
| --- | --- | --- |
| `seeds` | `ThemeSeeds \| undefined` | The seed colors. |
| `palette` | `ThemePalette \| undefined` | Direct palette colors (alternative or complement to `seeds`). Since 1.15. |
| `overrides` | `Record<string, string> \| undefined` | Exact values for single tokens of the app's theme file format. |
| `v2Overrides` | `Record<string, string> \| undefined` | Exact values for v2 theme tokens. Since 1.15. |

### ThemeSeeds

The seed colors a theme variant generates its scales from, as `#RRGGBB` strings.

| Field | Type | Description |
| --- | --- | --- |
| `neutral` | `string` | The gray scale's base. |
| `primary` | `string` | The brand and accent color. |
| `success` | `string` | Success states. |
| `warning` | `string` | Warning states. |
| `error` | `string` | Error states. |
| `info` | `string` | Informational states. |
| `interactive` | `string` | Links and interactive elements. |
| `diffAdd` | `string` | Added lines. |
| `diffDelete` | `string` | Deleted lines. |

### ThemePalette

Direct v2 palette colors for a theme variant, as `#RRGGBB` or `#RRGGBBAA` strings.

| Field | Type | Description |
| --- | --- | --- |
| `neutral` | `string` | Base neutral surface color. Since 1.15. |
| `ink` | `string` | Primary foreground text and icon ink. Since 1.15. |
| `primary` | `string` | Primary brand and accent color. Since 1.15. |
| `success` | `string` | Success status color. Since 1.15. |
| `warning` | `string` | Warning status color. Since 1.15. |
| `error` | `string` | Error and danger status color. Since 1.15. |
| `info` | `string` | Informational status color. Since 1.15. |
| `accent` | `string \| undefined` | Optional accent override. Since 1.15. |
| `interactive` | `string \| undefined` | Optional interactive/link ink override. Since 1.15. |
| `diffAdd` | `string \| undefined` | Optional diff addition color. Since 1.15. |
| `diffDelete` | `string \| undefined` | Optional diff deletion color. Since 1.15. |

### Theme service

The theme and the user's appearance settings. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Current` | `() => ThemeInfo` | The theme in use. |
| `.IsDark` | `() => boolean` | The dark scheme is in use. |
| `.Resolve` | `(color: Color) => string` | A color as `#RRGGBBAA` for the current theme. |
| `.Font` | `(family: FontFamily) => string` | The user's font family name. |
| `.Scheme` | `() => ThemeScheme` | The configured color scheme preference (`"light"`, `"dark"`, or `"system"`). Since 1.22. |
| `.SetScheme` | `(scheme: ThemeScheme) => void` | Updates and persists the app's color scheme preference across windows. Since 1.22. |
| `.Changed` | `Signal<[ThemeInfo]>` | Fires when the theme or scheme changes. |

### Semantic tokens

A `Color` is one of these tokens, or `ui.hex("#RRGGBB")`. The host resolves tokens for the current theme and color scheme.

| Token | Group | Meaning |
| --- | --- | --- |
| `bg-base` | background | The window's base background. |
| `bg-weak` | background | A background one step quieter than `bg-base`, such as a sidebar. |
| `bg-strong` | background | A background one step stronger than `bg-base`, such as a title bar. |
| `surface-1` | surface | The first raised layer: cards and grouped lists. |
| `surface-2` | surface | The second raised layer: controls on a card. |
| `surface-3` | surface | The third raised layer: a control's track, such as an off switch. |
| `surface-4` | surface | The fourth raised layer: the strongest fill a control uses. |
| `surface-hover` | surface | The fill of a row or button under the pointer. |
| `surface-press` | surface | The fill of a row or button while it is pressed. |
| `surface-selected` | surface | The fill of a selected row or tab. |
| `surface-inverse` | surface | A high-contrast inverse fill, such as a progress bar fill or solid contrast indicator. Falls back to `text-strong` on older hosts. Since 1.5. |
| `text-strong` | text | Headings and the most important text. |
| `text-base` | text | Body text. |
| `text-weak` | text | Secondary text: descriptions and labels. |
| `text-weaker` | text | Tertiary text: hints, placeholders and timestamps. |
| `text-muted` | text | Secondary text in the app's chrome: header figures' labels, menu row names, tab titles. Hosts without a separate chrome scale use `text-weak`. |
| `text-faint` | text | Quiet figures and hints in the app's chrome, such as a header's counts. Hosts without a separate chrome scale use `text-weaker`. |
| `text-chrome` | text | Text in the app's chrome at full strength: menu and popover rows, header titles, list items. Hosts without a separate chrome scale use `text-strong`. |
| `text-on-accent` | text | Text on an `accent` fill. |
| `text-interactive` | text | Links and other interactive text. |
| `icon-strong` | icon | An icon that needs emphasis. |
| `icon-base` | icon | The default icon color. |
| `icon-weak` | icon | A secondary icon. |
| `icon-weaker` | icon | A decorative or disabled icon. |
| `icon-on-accent` | icon | An icon on an `accent` fill. |
| `border-strong` | border | A strong border, such as a focused field's outline. |
| `border-base` | border | The default border. |
| `border-weak` | border | A hairline divider or a card's border. |
| `border-focus` | border | The keyboard focus ring. |
| `accent` | accent | The brand accent: primary buttons and switches that are on. |
| `accent-hover` | accent | An `accent` fill under the pointer. |
| `accent-subtle` | accent | A quiet accent tint, such as a selected chip's fill. |
| `status-success` | status | Done or passing. |
| `status-warning` | status | Needs attention. |
| `status-danger` | status | Failed, blocked or destructive. |
| `status-info` | status | Neutral information. |
| `status-success-bg` | status | A tinted background for success callouts and banners. Falls back to `surface-2` on older hosts. Since 1.5. |
| `status-warning-bg` | status | A tinted background for warning callouts and banners. Falls back to `surface-2` on older hosts. Since 1.5. |
| `status-danger-bg` | status | A tinted background for danger callouts and banners. Falls back to `surface-2` on older hosts. Since 1.5. |
| `status-info-bg` | status | A tinted background for informational callouts and banners. Falls back to `surface-2` on older hosts. Since 1.5. |
| `status-danger-strong` | status | High-contrast danger ink for text and indicators on light or tinted danger surfaces. Falls back to `status-danger` on older hosts. Since 1.5. |
| `avatar-orange` | avatar | A letter tile's fill, as the app's project avatars draw: the first of eight a name hashes to. |
| `avatar-yellow` | avatar | A letter tile's fill, the second of eight. |
| `avatar-cyan` | avatar | A letter tile's fill, the third of eight. |
| `avatar-green` | avatar | A letter tile's fill, the fourth of eight. |
| `avatar-red` | avatar | A letter tile's fill, the fifth of eight. |
| `avatar-pink` | avatar | A letter tile's fill, the sixth of eight. |
| `avatar-blue` | avatar | A letter tile's fill, the seventh of eight. |
| `avatar-purple` | avatar | A letter tile's fill, the eighth of eight. |
| `avatar-text` | avatar | The letter on a tile. |
| `avatar-ring` | avatar | The hairline inside a tile's edge. |
| `markdown-heading` | markdown | Markdown heading text color. Falls back to `text-strong` on older hosts. Since 1.15. |
| `markdown-strong` | markdown | Markdown bold/strong text color. Falls back to `text-strong` on older hosts. Since 1.15. |
| `markdown-emph` | markdown | Markdown italic/emphasis text color. Falls back to `text-base` on older hosts. Since 1.15. |
| `markdown-quote` | markdown | Markdown blockquote text color. Falls back to `text-weak` on older hosts. Since 1.15. |
| `markdown-code` | markdown | Markdown inline code text color. Falls back to `text-interactive` on older hosts. Since 1.15. |

## Notes

- There is no CSS injection. Semantic tokens, `ui.frame`, `ui.canvas`, `ColorMatrix` filters and shaders replace the former `Style` registry.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Build UI](./build-ui.md)
- [Shaders and filters](./shaders.md)
- [Contributions](./registries.md)
