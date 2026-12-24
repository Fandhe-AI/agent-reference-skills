---
source: https://docs.rs/tauri/2.13.0/tauri/tray/struct.TrayIconBuilder.html
---

# tray module (TrayIconBuilder, TrayIconEvent)

Tray icon types and utilities. Available on `desktop` and crate feature `tray-icon` only. The module contains structs `TrayIcon` (`wry`; tray icon struct and associated methods), `TrayIconBuilder`, `TrayIconId` (unique id associated with a tray icon) and enums `MouseButton`, `MouseButtonState`, `TrayIconEvent`.

## Signature / Usage

```rust
pub struct TrayIconBuilder<R: Runtime> { /* private fields */ }

#[non_exhaustive]pub enum TrayIconEvent {
    Click {
        id: TrayIconId,
        position: PhysicalPosition<f64>,
        rect: Rect,
        button: MouseButton,
        button_state: MouseButtonState,
    },
    DoubleClick {
        id: TrayIconId,
        position: PhysicalPosition<f64>,
        rect: Rect,
        button: MouseButton,
    },
    Enter {
        id: TrayIconId,
        position: PhysicalPosition<f64>,
        rect: Rect,
    },
    Move {
        id: TrayIconId,
        position: PhysicalPosition<f64>,
        rect: Rect,
    },
    Leave {
        id: TrayIconId,
        position: PhysicalPosition<f64>,
        rect: Rect,
    },
}
```

## Options / Props

### Methods

`TrayIconBuilder`:

| Method | Signature | Description |
| --- | --- | --- |
| new | `pub fn new() -> Self` | Creates a new tray icon builder. |
| with_id | `pub fn with_id<I: Into<TrayIconId>>(id: I) -> Self` | Creates a new tray icon builder with the specified id. |
| menu | `pub fn menu<M: ContextMenu>(self, menu: &M) -> Self` | Set a menu for this tray icon. |
| icon | `pub fn icon(self, icon: Image<'_>) -> Self` | Set an icon for this tray icon. |
| tooltip | `pub fn tooltip<S: AsRef<str>>(self, s: S) -> Self` | Set a tooltip. Linux: unsupported. |
| title | `pub fn title<S: AsRef<str>>(self, title: S) -> Self` | Set the tray icon title. |
| temp_dir_path | `pub fn temp_dir_path<P: AsRef<Path>>(self, s: P) -> Self` | Set tray icon temp dir path. Linux only. |
| icon_templated | `pub fn icon_templated(mut self, icon: Image<'_>) -> Self` | Set an icon and draw it as a template image (drawn using only its alpha channel, so the system recolors it to match the menu bar in light and dark mode). macOS only; Linux / Windows: same as `icon`. Added in 2.13.0. |
| native_icon | `pub fn native_icon(mut self, icon: NativeIcon) -> Self` | Set a platform-native icon for this tray icon; overrides any icon set with `icon` or `icon_templated`. Added in 2.13.0. |
| autosave_name | `pub fn autosave_name<S: AsRef<str>>(mut self, name: S) -> Self` | Set a stable key for this tray icon's saved position in the menu bar (`NSStatusItem.autosaveName`). macOS only. Use one fixed string per tray icon, typically a reverse-DNS identifier such as `"com.example.app.tray"`; changing it abandons the saved position. Added in 2.13.0. |
| icon_as_template | `pub fn icon_as_template(self, is_template: bool) -> Self` | Deprecated since 2.13.0; use `icon_templated`, which takes the icon to draw as a template. macOS only. |
| menu_on_left_click | `pub fn menu_on_left_click(self, enable: bool) -> Self` | Deprecated since 2.2.0; use `show_menu_on_left_click`. |
| show_menu_on_left_click | `pub fn show_menu_on_left_click(self, enable: bool) -> Self` | Whether to show the tray menu on left click, default `true`. Linux: unsupported. |
| show_menu_on_right_click | `pub fn show_menu_on_right_click(mut self, enable: bool) -> Self` | Whether to show the tray menu on right click, default `true`. Linux: unsupported. Added in 2.13.0. |
| on_menu_event | `pub fn on_menu_event<F: Fn(&AppHandle<R>, MenuEvent) + Sync + Send + 'static>(self, f: F) -> Self` | Handler for menu events (called for any menu event, from this window, another window or the tray icon menu). |
| on_tray_icon_event | `pub fn on_tray_icon_event<F: Fn(&TrayIcon<R>, TrayIconEvent) + Sync + Send + 'static>(self, f: F) -> Self` | Handler for this tray icon's events. |
| id | `pub fn id(&self) -> &TrayIconId` | The unique id that will be assigned to the tray icon this builder will create. |
| build | `pub fn build<M: Manager<R>>(self, manager: &M) -> Result<TrayIcon<R>>` | Builds and adds a new `TrayIcon` to the system tray. |

| TrayIconEvent variant | Description |
| --- | --- |
| Click | A click happened on the tray icon (fields: `id`, `position`, `rect`, `button`, `button_state`). |
| DoubleClick | A double click happened on the tray icon. Windows only. |
| Enter | The mouse entered the tray icon region. |
| Move | The mouse moved over the tray icon region. |
| Leave | The mouse left the tray icon region. |

`TrayIcon` methods added in 2.13.0:

| Method | Signature | Description |
| --- | --- | --- |
| set_icon_templated | `pub fn set_icon_templated(&self, icon: Option<Image<'_>>) -> Result<()>` | Sets the icon and draws it as a template image in one call. macOS only; Linux / Windows: same as `set_icon`. Replaces `set_icon_as_template` / `set_icon_with_as_template` (deprecated since 2.13.0). |
| icon_is_template | `pub fn icon_is_template(&self) -> Result<bool>` | Whether the current icon is drawn as a template; always `false` on Linux / Windows, and for an icon set with `set_native_icon`. |
| set_native_icon | `pub fn set_native_icon(&self, icon: Option<NativeIcon>) -> Result<()>` | Sets a platform-native icon. Known `NativeIcon` variants map to freedesktop icon names on Linux, AppKit image names on macOS and stock shell icons on Windows (an error is returned when a variant has no equivalent). |
| set_show_menu_on_right_click | `pub fn set_show_menu_on_right_click(&self, enable: bool) -> Result<()>` | Whether to show the tray menu on right click. Linux: unsupported. |
| show_menu | `pub fn show_menu(&self) -> Result<()>` | Shows the tray menu at the current cursor position; useful with `show_menu_on_left_click` and `show_menu_on_right_click` disabled, to control when the menu shows up. Linux: unsupported. |

`TrayIconEvent::id(&self) -> &TrayIconId` returns the id of the tray icon that triggered the event. `position` is the physical position of the event; `rect` is the position and size of the tray icon.

## Notes

- Linux: the icon sometimes is not visible unless a menu is set (setting an empty `Menu` is enough). Once a menu is set it cannot be removed or replaced, but its content can change. The title is not shown unless there is an icon as well. `TrayIconEvent` is not emitted on Linux by default even though the icon is shown and still shows a context menu on right click. With the `linux-ksni` Cargo feature (2.13.0; StatusNotifierItem D-Bus protocol via the `ksni` crate instead of libappindicator), `TrayIconEvent::Click` is emitted for left and middle clicks (only with `MouseButtonState::Up`), tooltips work, right click shows the context menu and is not reported, and all other events are unsupported.
- Windows: `title` is unsupported.
- `tooltip` / `set_tooltip`: Linux unsupported, unless the `linux-ksni` feature is enabled. `temp_dir_path` / `set_temp_dir_path` have no effect when `linux-ksni` is enabled. `icon_as_template`, `set_icon_as_template` and `set_icon_with_as_template` are deprecated since 2.13.0 in favor of the `*_templated` methods.
- `temp_dir_path`: on Linux the icon is written to disk, usually `$XDG_RUNTIME_DIR/tray-icon` or `$TEMP/tray-icon`.
- `TrayIconEvent` is `#[non_exhaustive]`.
- Tauri tray (Rust), not Electron's `Tray`; see the electron skill.
- 2.13.1: the `on_tray_icon_event` callback is dropped together with the tray icon, and a crash when a `TrayIcon` was dropped off the main thread is fixed (the inner icon is now dropped on the main thread).
- Source: https://github.com/tauri-apps/tauri/blob/tauri-v2.13.1/crates/tauri/CHANGELOG.md (fetched 2026-12-23)

## Related

- [Menu](./menu.md)
- [Image](./image.md)
- [Builder](./builder.md)
- [RunEvent](./run-event.md)
