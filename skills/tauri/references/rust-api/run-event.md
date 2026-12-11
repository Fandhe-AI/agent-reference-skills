---
source: https://docs.rs/tauri/2.13.0/tauri/enum.RunEvent.html
---

# RunEvent

An application event, triggered from the event loop. See `App::run` for usage examples.

## Signature / Usage

```rust
#[non_exhaustive]pub enum RunEvent {
    Exit,
    #[non_exhaustive]    ExitRequested {
        code: Option<i32>,
        api: ExitRequestApi,
    },
    #[non_exhaustive]    WindowEvent {
        label: String,
        event: WindowEvent,
    },
    #[non_exhaustive]    WebviewEvent {
        label: String,
        event: WebviewEvent,
    },
    Ready,
    Resumed,
    MainEventsCleared,
    MenuEvent(MenuEvent),
    TrayIconEvent(TrayIconEvent),
    #[cfg(target_os = "android")]
    ActivityRequested {
        activity_id: i32,
        activity_name: String,
    },
}
```

```rust
let app = tauri::Builder::default()
  // on an actual app, remove the string argument
  .build(tauri::generate_context!("test/fixture/src-tauri/tauri.conf.json"))
  .expect("error while building tauri application");
app.run(|_app_handle, event| match event {
  tauri::RunEvent::ExitRequested { api, .. } => {
    api.prevent_exit();
  }
  _ => {}
});
```

## Options / Props

| Variant | Fields | Description |
| --- | --- | --- |
| Exit | — | Event loop is exiting. |
| ExitRequested | `code: Option<i32>`, `api: ExitRequestApi` | The app is about to exit. `code` is `None` when requested by user interaction, `Some` when requested programmatically via `AppHandle::exit` or `AppHandle::restart`. `api` is the event API. |
| WindowEvent | `label: String`, `event: WindowEvent` | An event associated with a window (the window label and the detailed event). |
| WebviewEvent | `label: String`, `event: WebviewEvent` | An event associated with a webview. |
| Ready | — | Application ready. |
| Resumed | — | Sent if the event loop is being resumed. |
| MainEventsCleared | — | Emitted when all of the event loop's input events have been processed and redraw processing is about to begin. |
| MenuEvent(MenuEvent) | — | `desktop` only. An event from a menu item, on the window menu bar, application menu bar (macOS) or tray icon menu. |
| TrayIconEvent(TrayIconEvent) | — | `desktop` and feature `tray-icon` only. An event from a tray icon. |
| ActivityRequested | `activity_id: i32`, `activity_name: String` | Android only (added in 2.13.0). Emitted when the system created an activity that is not attached to any window. This happens when the app is launched again while its process is still alive but all of its activities were destroyed, for instance when a foreground service keeps the process running after the user removed the app from the recents screen (which requires preventing the exit with `ExitRequestApi::prevent_exit`). Create a window while handling this event to attach it to the activity, otherwise the activity stays blank. `activity_id` is the identifier of the activity; pass it to `WebviewWindowBuilder::activity_id` to attach the new window to this activity. `activity_name` is the name of the activity class, relative to the app package. The Android counterpart of the iOS `SceneRequested` event. Not emitted for the activity that launched the app, for activities created for a new window or for activities that are recreated due to a configuration change. |

## Notes

- 2.13.0 adds `RunEvent::ActivityRequested` (Android only, `#[cfg(target_os = "android")]`); the variant is absent from the docs.rs rendering of the non-Android build, so its fields were read from `crates/tauri/src/app.rs` @ `tauri-v2.13.0`. The iOS-only `RunEvent::SceneRequested` is likewise not rendered on docs.rs and is not listed here.
- Source: https://github.com/tauri-apps/tauri/blob/tauri-v2.13.0/crates/tauri/src/app.rs (fetched 2026-12-10)
- docs.rs link text for the `ExitRequested` `code` description shows only `AppHandle`; the links target `AppHandle::exit` and `AppHandle::restart`.
- The enum and the `ExitRequested` / `WindowEvent` / `WebviewEvent` variants are `#[non_exhaustive]`: matching requires a wildcard arm, and the non-exhaustive variants cannot be constructed or matched exhaustively (use `..`).
- Tauri `RunEvent` (Rust core); not Electron's app lifecycle events, see the electron skill.

## Related

- [App](./app.md)
- [AppHandle](./app-handle.md)
- [Menu](./menu.md)
- [Tray](./tray.md)
