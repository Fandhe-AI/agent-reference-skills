# Pin a widget from in-app: requestPinGlanceAppWidget

Lets the app itself trigger the "Add to Home screen" system dialog for one of its Glance widgets (e.g. from an in-app "Add widget" button), instead of requiring the user to find it in the launcher's widget picker.

## Signature / Usage

Both functions are members of `GlanceAppWidgetManager`; the second adds `previewSize`.

```kotlin
public suspend fun <T : GlanceAppWidgetReceiver> requestPinGlanceAppWidget(
    receiver: Class<T>,
    preview: GlanceAppWidget? = null,
    previewState: Any? = null,
    successCallback: PendingIntent? = null,
): Boolean

public suspend fun <T : GlanceAppWidgetReceiver> requestPinGlanceAppWidget(
    receiver: Class<T>,
    preview: GlanceAppWidget? = null,
    previewSize: DpSize? = null,
    previewState: Any? = null,
    successCallback: PendingIntent? = null,
): Boolean
```

Adapted (not in the official docs): the guide example also passes `previewState = DpSize(245.dp, 115.dp)`; it is removed because `previewState` is the widget state, not a size.

```kotlin
@Composable
fun AnInAppComposable() {
    val context = LocalContext.current
    val coroutineScope = rememberCoroutineScope()
    Button(
        onClick = {
            coroutineScope.launch {
                GlanceAppWidgetManager(context).requestPinGlanceAppWidget(
                    receiver = MyWidgetReceiver::class.java,
                    preview = MyWidget(),
                )
            }
        }
    ) {}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `receiver` | `Class<T : GlanceAppWidgetReceiver>` | — | The `GlanceAppWidgetReceiver` subclass that owns the widget being pinned. |
| `preview` | `GlanceAppWidget?` | `null` | The widget instance to render as the pin-request preview shown to the user. |
| `previewSize` | `DpSize?` | `null` | Second overload only. Size used for the preview; if `null`, the widget's minimum size from its `AppWidgetProviderInfo` is used. |
| `previewState` | `Any?` | `null` | The state, as defined by `preview`'s `GlanceAppWidget.stateDefinition` (e.g. a `Preferences` instance), used to render the preview composition — not a size. |
| `successCallback` | `PendingIntent?` | `null` | Fired only if the user accepts and the widget is actually placed on the home screen; not fired on denial or on launchers without pin support. |

## Notes

- Requires Android 8.0 (API 26) or higher; on lower versions the call returns `false` without prompting anything.
- Returns `true` once the pin request has been successfully handed to the system — this does **not** mean the user accepted it. Use `successCallback` to know whether the widget was actually added.
- If the user declines, or the device's launcher doesn't support pinning, the call resolves without error and nothing is added.
- Since `androidx.glance:glance-appwidget` 1.2.0-alpha01 (stable since 1.2.0, 2026-08-26; https://developer.android.com/jetpack/androidx/releases/glance), an overload adds a separate `previewSize: DpSize?` parameter (inserted before `previewState`) for controlling the preview's rendered size — confirming `previewState` itself is never a size.
- Artifact: `androidx.glance:glance-appwidget`.
- The usage example is adapted from the guide: the `previewState = DpSize(245.dp, 115.dp)` argument is removed, because the 1.2.0 source defines `previewState` as the widget state.

- Source: https://developer.android.com/develop/ui/compose/glance/pin-in-app (fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [glance-app-widget-receiver](./glance-app-widget-receiver.md)
- [widget-configuration](./widget-configuration.md)
