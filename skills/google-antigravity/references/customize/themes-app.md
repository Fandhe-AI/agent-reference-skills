---
source: https://antigravity.google/docs/themes
---

# Custom themes: Antigravity App theme plugins

Package light and dark color palettes, Prism syntax highlighting overrides, and optional wallpapers for the Home and Chat views as a theme plugin. The App loads custom UI themes from enabled global [plugins](./plugins.md) under `~/.gemini/config/plugins/`.

## Signature / Usage

Invoke `/theme` in chat to have the agent scaffold, preview, and package a theme plugin. Tell the agent the mood, palette, light or dark mode, and whether you want Home or Chat wallpapers:

```prompt
/theme Create a paired Light and Dark theme plugin inspired by a 16-bit floating greenhouse ("Daylight" and "Starlight") with CSS-animated SVG wallpapers for Home and Chat (drifting clouds by day, fireflies by night, honoring prefers-reduced-motion), crisp syntax highlighting, and WCAG AA contrast.
```

Dark theme with an animated wallpaper:

```prompt
/theme Create a cozy rainy-night dark theme inspired by midnight Kyoto shrines, with warm amber lantern accents, soft sakura highlights, and a CSS-animated SVG wallpaper of falling rain, puddle ripples, flickering lanterns, and drifting petals for Home and Chat while keeping the reading column clear.
```

### Apply or switch a theme

After the agent writes or updates the plugin files, Antigravity refreshes the plugin automatically without switching your active theme:

1. Click the plugin link the agent returns in chat (or open the plugin under **Plugins > Installed**) and click **Apply** on the theme card under **Themes**.
2. Switch presets or revert to `Default` anytime under **Settings > Appearance > Preset**.

## Options / Props

| Item | Location | Contents |
| --- | --- | --- |
| Theme plugin | `~/.gemini/config/plugins/<plugin-dir>/` | Standard global plugin created by `/theme` |
| Theme definition | `themes/<id>.json` in the plugin | JSONC theme definition (palette, syntax, and wallpaper config) |
| Wallpapers | `assets/` in the plugin | Bundled SVG, WebP, PNG, or JPEG files |

## Notes

- Available on: Antigravity App (`v2.42.0+`, local desktop app). Custom theme plugins aren't supported in Antigravity Web yet. For the CLI, see [themes-cli.md](./themes-cli.md).
- Version differences between official pages: the themes page gives `v2.42.0+` as the minimum App version, while the changelog lists "Added custom theme plugins and `/theme` in the desktop app" under `v2.43.0` and already mentions plugin theme previews under `v2.38.0` (https://antigravity.google/docs/changelog).
- App theme files and CLI color schemes are different formats in different folders: a plugin's `themes/<id>.json` styles the App only, and the CLI reads its own native JSON from `~/.gemini/antigravity-cli/themes/`.
- To change colors, syntax highlighting, contrast, or wallpapers later, ask `/theme` again or edit the generated files directly; Antigravity reloads plugin updates automatically. The official pages don't document the keys of the App theme JSONC, so start from a file that `/theme` generates.
- To package and distribute a theme plugin to teammates, see the build-plugins pages linked below. In a plugin directory, `themes/` sits at the plugin root next to `skills/` and `rules/`.
- Antigravity themes are separate from the themes of Claude Code (anthropic-claude-code), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli).
- Source: https://antigravity.google/docs/themes (retrieved 2026-12-23)

## Related

- [themes-cli.md](./themes-cli.md)
- [plugin-quickstart-and-structure.md](./plugin-quickstart-and-structure.md)
- [plugin-validation-and-publishing.md](./plugin-validation-and-publishing.md)
- [settings-app-and-ide.md](./settings-app-and-ide.md)
