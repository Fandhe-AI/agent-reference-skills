---
source: https://v2.tauri.app/reference/config/#trayiconconfig
---

# TrayIconConfig

Configuration for the application tray icon (`app.trayIcon`).

## Signature / Usage

```json
{
  "app": {
    "trayIcon": {
      "iconPath": "icons/tray.png",
      "iconIsTemplate": true,
      "showMenuOnLeftClick": true,
      "tooltip": "My app"
    }
  }
}
```

## Options / Props

Required: `iconPath`. `additionalProperties: false`.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `id` | string \| null | — | Set an id for this tray icon so you can reference it later, defaults to `main`. |
| `iconPath` | string (required) | — | Path to the default icon to use for the tray icon. Note: this stores the image in raw pixels to the final binary, so keep the icon size (width and height) small or else it's going to bloat your final executable. |
| `iconIsTemplate` | boolean | `false` | A Boolean value that determines whether the image represents a template image on macOS. A template image is drawn using only its alpha channel, so the system recolors it to match the menu bar in light and dark mode. Added in 2.13.0. |
| `iconAsTemplate` | boolean | `false` | **Deprecated since v2.13, use `iconIsTemplate` instead.** A Boolean value that determines whether the image represents a template image on macOS. |
| `menuOnLeftClick` | boolean | `true` | **Deprecated. No longer works since v2.2, use `showMenuOnLeftClick` instead.** Whether the menu should appear when the tray icon receives a left click. Linux: unsupported. |
| `showMenuOnLeftClick` | boolean | `true` | A Boolean value that determines whether the menu should appear when the tray icon receives a left click. Linux: unsupported. |
| `showMenuOnRightClick` | boolean | `true` | A Boolean value that determines whether the menu should appear when the tray icon receives a right click. Linux: unsupported. Added in 2.13.0. |
| `autosaveName` | string \| null | — | A stable key for the tray icon's saved position in the menu bar. **macOS only**. macOS restores where the user Cmd+dragged the tray icon on the next launch either way, keyed by the order in which the app created its tray icons (`Item-0`, `Item-1`, and so on) when no name is given. Set one when that numbering isn't stable from launch to launch, as in an app that creates more tray icons at runtime. Use one fixed string, typically a reverse-DNS identifier such as `com.example.app.tray`; changing it abandons the position saved under the old one. Added in 2.13.0. |
| `title` | string \| null | — | Title for MacOS tray. |
| `tooltip` | string \| null | — | Tray icon tooltip on Windows and macOS. |

## Notes

- `iconAsTemplate`: both names keep working, and either one set to `true` draws the icon as a template (2.13.0).
- `menuOnLeftClick`: deprecated and non-functional since Tauri v2.2; use `showMenuOnLeftClick`.
- Source: `tauri-apps/tauri@tauri-v2.13.0` `crates/tauri-schema-generator/schemas/config.schema.json` (`definitions.TrayIconConfig`).

## Related

- [AppConfig](./app-config.md)
