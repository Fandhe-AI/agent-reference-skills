---
source: https://opencode.ai/docs/build/plugins/gui/#lay-out-the-folder
---

# Icons

Name one of the app's icons, or an SVG file from the `icons/` folder of your plugin.

## Signature / Usage

The app reads only `plugin.toml`, `*.js`, `*.jsx`, `*.ts`, `*.tsx`, `*.json`, `*.html`, `*.css`, `*.wgsl`, and
`icons/**/*.svg` up to three folders deep. It never loads native binaries from a plugin folder. Refer to custom icons as
`<id>:<name>`, or just `<name>` inside your own plugin.

```ts
ui.icon("acme:logo", { size: 16 })
```

## Options / Props

### IconName

The name of one of the app's icons, such as `"circle-check"`, `file:<name>` for the type icon of a file so named, or `<plugin>:<name>` for an icon declared by another plugin. A plugin's own `icons/<name>.svg` files go by their file name and win over the app's wherever that plugin names an icon: its `ui.*` nodes and every icon field it hands the host (a settings page, composer pill, titlebar item, session panel tab, closed tab, launcher, mobile view, or code block action). Each is a sanitized SVG document whose `viewBox` (or `width` and `height`) frames safe vector geometry and optional SMIL animation elements (`animate`, `animateTransform`, `set`, held on frame 0 under reduced motion) drawn with `currentColor`. Malformed, oversized, or disallowed SVGs fall back to a default icon.

`type IconName = string`

### UiIconProps

`ui.icon` props.

Also takes every field of `UiLayoutProps`.

| Field | Type | Description |
| --- | --- | --- |
| `size` | `number \| undefined` | Width and height in points. Defaults to 16. |
| `color` | `Color \| undefined` | Defaults to `icon-base`. |
| `tone` | `Tone \| undefined` | A status color, instead of `color`. |
| `hoverGroupColor` | `Color \| undefined` | The color while the nearest hover group is hovered. |
| `revealOnHover` | `boolean \| undefined` | Shows only while the nearest hover group is hovered. |
| `spin` | `boolean \| undefined` | Continuously rotates the icon at 30 fps (`AnimRate::DEFAULT_ICON_FPS`), pausing under reduced motion unless `essential` is true. Since 1.22. |
| `essential` | `boolean \| undefined` | When true alongside `spin`, keeps spinning when reduced motion is enabled. Since 1.22. |

## Notes

- Changed after v2.5.1: icons are files in the plugin folder. `Plugin.define({ icons })` and `ctx.icons` are gone.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#lay-out-the-folder (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Manifest and folder](./define-plugin.md)
- [Widgets and native views](./ui-components.md)
