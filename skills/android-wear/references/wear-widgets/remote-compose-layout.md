# Remote Compose layout (RemoteBox / RemoteColumn / RemoteText / RemoteButton)

`@RemoteComposable` functions from `androidx.compose.remote.creation.compose.layout` that describe a Wear Widget's UI declaratively, in place of the imperative ProtoLayout `LayoutElementBuilders` used by tiles. Values passed to them are converted to deferred Remote Compose values with the `.rc` / `.rs` / `.rdp` extensions.

## Signature / Usage

```kotlin
@RemoteComposable
@Composable
fun HelloWidgetContent() {
    RemoteBox(
        modifier = RemoteModifier.fillMaxSize(),
        contentAlignment = RemoteAlignment.Center,
    ) {
        RemoteText(
            text = "Hello World".rs,
            color = Color.White.rc,
        )
    }
}
```

`RemoteColumn` / `RemoteRow` with a click counter (from the androidx demo — see Notes):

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

Standard Kotlin → Remote Compose value conversion:

```kotlin
val remoteColor = Color.Blue.rc   // Color -> deferred RemoteColor
val remoteText = "Hello".rs       // String -> deferred RemoteString
val remoteInt = 1.ri              // Int -> deferred RemoteInt
val remoteDp = 200.rdp            // Int/Float/Dp -> deferred RemoteDp, resolved at display time
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `RemoteBox(modifier, contentAlignment, content)` | `@RemoteComposable` | `contentAlignment = RemoteAlignment.TopStart` | Box container mapping to ProtoLayout `Box`; positions `content` per `contentAlignment` (e.g. `RemoteAlignment.Center`). `content` has a `RemoteBoxScope` receiver. |
| `RemoteColumn(modifier, content)` | `@RemoteComposable` | — | Vertical layout container; maps to ProtoLayout `Column`. |
| `RemoteText(text, color, style)` | `@RemoteComposable` | — | Text element; `text` takes a `.rs`-converted `RemoteString`, `color` a `.rc`-converted `RemoteColor`. |
| `RemoteButton(onClick, modifier, ..., content)` | `@RemoteComposable` | `border: RemoteBorderStroke? = null` | Tappable Material3 button; `onClick` is a `RemoteAction`, typically `valueChangeAction(...)` or `rememberPendingIntentAction { ... }` (see remote-state-and-actions). No overload takes a `text` parameter — button text goes inside the trailing `content` (or `label`) slot lambda, e.g. `RemoteButton(onClick = onClickAction) { RemoteText("Tap me!".rs) }`. There is no `borderColor` parameter; use `border`. |
| `RemoteModifier` | modifier chain | — | Remote Compose counterpart of `Modifier`, from `androidx.compose.remote.creation.compose.modifier` (`fillMaxSize()`, `size()`, `padding()`, `background()`, `clickable()`); applies to Remote composables only. |
| `.rc` | extension on e.g. `Color` | — | Converts a standard Kotlin value to its deferred Remote Compose equivalent (`RemoteColor`). |
| `.rs` | extension on `String` | — | Converts a `String` to a deferred `RemoteString`. |
| `.ri` | extension on `Int` | — | Converts an `Int` to a deferred `RemoteInt`. |
| `.rdp` | extension on `Int` / `Float` / `Dp` | — | Converts a value to a deferred `RemoteDp`, resolved at display time (for dynamic layout calculations). `RemoteDp(dp)` also works; there is no `Dp.asRdp()`. |

## Notes

- Package: `androidx.compose.remote.creation.compose.layout` (`RemoteBox`, `RemoteColumn`, `RemoteRow`, `RemoteText`), `androidx.compose.remote.creation.compose.modifier` (`RemoteModifier` and its extensions), `androidx.compose.remote.creation.compose.state` (`.rc`/`.rs`/`.ri`/`.rdp`, `RemoteColor`, `RemoteDp`), `androidx.wear.compose.remote.material3` (`RemoteButton`); artifacts `androidx.compose.remote:remote-creation-compose`, `androidx.wear.compose.remote:remote-material3`. Verified against the `remote-creation-compose` / `remote-creation-expression` `1.0.0-alpha26` and `remote-material3` `1.0.0-alpha18` sources artifacts.
- The click counter example omits the `@Suppress` and `@RemoteComponentPreview` annotations of the androidx demo and lists `@RemoteComposable` before `@Composable`.
- Remote Compose functions render remotely (compiled to a document the system renderer replays), unlike regular `androidx.compose.*` composables which execute in-process — do not mix plain `Modifier`/`Box`/`Text` with `RemoteModifier`/`RemoteBox`/`RemoteText` inside `provideWidgetData`.
- API mapping from ProtoLayout tiles: `Box` builder → `RemoteBox`, `Column` builder → `RemoteColumn`, `Text` builder → `RemoteText`, `Button` builder → `RemoteButton`; tiles' fixed `EdgeButton`/`bottomSlot` has no widget equivalent — see migrate-from-tiles for redesign options (inline actions, whole-container tap).
- This is a distinct API from mobile Jetpack Compose (`androidx.compose.foundation.layout.Box/Column`) and from Wear Compose (`androidx.wear.compose.material3`, covered under wear-compose) — `Remote*` composables run inside a widget's `provideWidgetData`, not inside an app's own Activity composition.
- Source: https://developer.android.com/training/wearables/widgets/get_started (retrieved 2026-12-23)
- Source: https://github.com/androidx/androidx/blob/cfe5777efa8d0b6cdef1a79385109e051fd69991/compose/remote/integration-tests/demos/src/main/java/androidx/compose/remote/integration/demos/modifier/ClickableDemo.kt

## Related

- [glance-wear-widget-service](./glance-wear-widget-service.md)
- [remote-state-and-actions](./remote-state-and-actions.md)
