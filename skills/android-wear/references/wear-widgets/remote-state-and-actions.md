# Remote Compose state and actions (MutableRemoteInt / valueChangeAction / rememberPendingIntentAction)

Declarative state and interaction primitives for Wear Widgets. In place of a tile's `LoadAction`, which triggers a full round-trip back to the service, a widget mutates `MutableRemote*` state (held with `remember`) directly on the rendering side via `valueChangeAction(...)`, or hands off to the app process via `rememberPendingIntentAction(...)` — without service-side lambdas.

## Signature / Usage

Click counter entirely resolved by the renderer, no service round-trip:

```kotlin
@RemoteComposable
@Composable
private fun ClickableDemoContent() {
    val clickCounter = remember { MutableRemoteInt(0) }
    val onClickAction = valueChangeAction(clickCounter, clickCounter + 1.ri)

    RemoteColumn(modifier = RemoteModifier.fillMaxSize()) {
        RemoteRow {
            RemoteText("Clicks: ".rs + clickCounter.toRemoteString(), color = Color.Black.rc)
        }
        RemoteBox(
            modifier =
                RemoteModifier.size(width = 200.rdp, height = 100.rdp)
                    .background(RemoteColor(Color.LightGray))
                    .clickable(onClickAction)
                    .padding(RemoteDp(16.dp)),
            contentAlignment = RemoteAlignment.Center,
        ) {
            RemoteText("Tap me!".rs)
        }
    }
}
```

Handing off to the app process with a `PendingIntent`:

```kotlin
@Composable
fun PendingIntentActionSample() {
    val launchAction = rememberPendingIntentAction { context ->
        val intent = Intent(context, MainActivity::class.java)
        PendingIntent.getActivity(context, 0, intent, PendingIntent.FLAG_IMMUTABLE)
    }

    RemoteBox(
        modifier =
            RemoteModifier.clip(RemoteRoundedCornerShape(12.rdp))
                .background(Color(0xFF1E88E5).rc)
                .clickable(launchAction)
                .padding(16.rdp),
        contentAlignment = RemoteAlignment.Center,
    ) {
        RemoteText(text = "Open App".rs, color = Color.White.rc)
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `MutableRemoteInt(initialValue: Int)` | `MutableRemoteInt` | — | `Int` state that lives in the rendered document; hold it with `remember { MutableRemoteInt(0) }`. Supports operators like `+` (`clickCounter + 1.ri`). |
| `MutableRemoteString(initialValue: String)` | `MutableRemoteString` | — | Same as above for `String` state. |
| `MutableRemoteBoolean(initialValue: Boolean)` | `MutableRemoteBoolean` | — | Same as above for `Boolean` state; `!isToggled` yields the negated value. |
| `valueChangeAction(remoteValue, updatedValue)` | `RemoteAction` | — | Writes `updatedValue` into `remoteValue` entirely on the renderer side, with no callback into `provideWidgetData()`. Overloads exist for `MutableRemoteInt`, `MutableRemoteFloat`, `MutableRemoteString`, `MutableRemoteBoolean` and `MutableRemoteEnum<T>` (`T : Enum<T>`) with the matching `Remote*` value type (e.g. `RemoteEnum<T>`). |
| `rememberPendingIntentAction(vararg extras: Pair<String, RemoteString>, pendingIntent: (Context) -> PendingIntent)` | `@Composable` `RemoteAction` | no extras | Sends an Android `PendingIntent`, handing control back to the app process. Call it in composition and pass the result to `clickable(...)`. |
| `RemoteAction.None` | `RemoteAction` | — | A no-op action. |
| `RemoteDp` | value type | — | Deferred `Dp` value; create it with `RemoteDp(dp)` or the `.rdp` extension on `Int` / `Float` / `Dp`, resolved to pixels at display time. |

## Notes

- Package: `androidx.compose.remote.creation.compose.state` (`MutableRemoteInt`, `MutableRemoteString`, `MutableRemoteBoolean`, `RemoteDp`), `androidx.compose.remote.creation.compose.action` (`valueChangeAction`, `rememberPendingIntentAction`, `RemoteAction`). Verified against the `1.0.0-alpha26` sources artifacts.
- Renames and removals up to `1.0.0-alpha25`: deprecated `rememberMutableRemote*` state composables such as `rememberMutableRemoteInt` (removed in alpha24; `rememberMutableRemoteImageBitmap` remains) → `remember { MutableRemoteInt(0) }` etc.; `valueChange` → `valueChangeAction` and `pendingIntentAction` → `rememberPendingIntentAction` (alpha24); `Action` → `RemoteAction` (alpha23); `RemoteState` / `MutableRemoteState` → `RemoteValue` / `MutableRemoteValue` (alpha25).
- `extras` are delivered only with `PendingIntent.FLAG_MUTABLE`, a host that fills them in, and a document not captured for Wear widgets: Wear widget hosts don't support them. Put constant values in the `Intent` and keep `FLAG_IMMUTABLE`.
- `RemoteModifier.onTouchDown` / `onTouchUp` / `onTouchCancel` work on all Wear OS devices that support widgets (glance.wear `1.0.0-alpha22`), e.g. for press feedback.
- Replaces the tiles model where every interaction (`LoadAction`) re-invokes `TileService.onTileRequest()` on the provider process; widget state changes via `valueChangeAction` are resolved by the renderer without calling back into `provideWidgetData()`.
- Use `rememberPendingIntentAction` only when the interaction must reach the app process (e.g. opening an Activity); prefer `valueChangeAction` for purely visual/local state to avoid the round-trip.
- `EdgeButton`/`bottomSlot`-style fixed action slots from tiles have no widget equivalent; redesign taps as an inline `RemoteButton`, a `RemoteModifier.clickable()` on the whole container, or by pivoting content so the primary tap opens the full app.
- The examples omit the preview, `@Sampled` and `@Suppress` annotations of the source files.
- Adapted: `PendingIntentActionSample` builds an explicit `Intent` for `MainActivity` (a placeholder for the app's own Activity). The source uses `Intent(Intent.ACTION_MAIN).setPackage(context.packageName)`, an implicit intent; `startActivity()` treats implicit intents as declaring `CATEGORY_DEFAULT`, so it does not resolve to a launcher Activity whose filter has only `MAIN` / `LAUNCHER`.
- Source: https://github.com/androidx/androidx/blob/cfe5777efa8d0b6cdef1a79385109e051fd69991/compose/remote/integration-tests/demos/src/main/java/androidx/compose/remote/integration/demos/modifier/ClickableDemo.kt (click counter)
- Source: https://github.com/androidx/androidx/blob/cfe5777efa8d0b6cdef1a79385109e051fd69991/compose/remote/remote-creation-compose/samples/src/main/java/androidx/compose/remote/creation/compose/samples/RemoteActionSample.kt (`PendingIntentActionSample`)
- Source: https://developer.android.com/guide/components/intents-filters (retrieved 2026-12-23; implicit intents and `CATEGORY_DEFAULT`)
- Source: https://developer.android.com/jetpack/androidx/releases/compose-remote (retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/glance-wear (retrieved 2026-12-23)

## Related

- [remote-compose-layout](./remote-compose-layout.md)
- [migrate-from-tiles](./migrate-from-tiles.md)
