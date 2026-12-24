# Error handling in Glance: try/catch around data loading, errorUiLayout, onCompositionError

Patterns for surfacing a usable widget instead of a blank/broken one when data loading or composition fails. Compose forbids `try`/`catch` around composables themselves, so error handling wraps the non-composable data path and falls back to `errorUiLayout` / `onCompositionError` for anything that still throws during composition.

## Signature / Usage

```kotlin
provideContent {
    var isError = false
    var data = listOf<String>()
    try {
        val repository = (context.applicationContext as MyApplication).myRepository
        data = repository.loadData()
    } catch (e: Exception) {
        isError = true
        // TODO: handle error
    }

    if (isError) {
        ErrorView()
    } else {
        Content(data)
    }
}
```

```kotlin
class UpgradeWidget : GlanceAppWidget(errorUiLayout = R.layout.error_layout) {
    // ...
}
```

```kotlin
override fun onCompositionError(
    context: Context, glanceId: GlanceId, appWidgetId: Int, throwable: Throwable
) {
    val rv = RemoteViews(context.packageName, R.layout.error_layout)
    rv.setTextViewText(
        R.id.error_text_view,
        "Error was thrown. \nThis is a custom view \nError Message: `${throwable.message}`"
    )
    rv.setOnClickPendingIntent(R.id.error_icon, getErrorIntent(context, throwable))
    AppWidgetManager.getInstance(context).updateAppWidget(appWidgetId, rv)
}
```

```kotlin
private fun getErrorIntent(context: Context, throwable: Throwable): PendingIntent {
    val intent = Intent(context, UpgradeToHelloWorldPro::class.java)
    intent.action = "widgetError"
    return PendingIntent.getBroadcast(context, 0, intent, PendingIntent.FLAG_IMMUTABLE)
}
```

Handle the intent in your `GlanceAppWidgetReceiver`:

```kotlin
override fun onReceive(context: Context, intent: Intent) {
    super.onReceive(context, intent)
    Log.e("ErrorOnClick", "Button was clicked.")
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `GlanceAppWidget(errorUiLayout)` | `Int` (`@LayoutRes`) constructor param | `R.layout.glance_error_layout` | Static XML layout shown when the widget's composition throws an uncaught exception. |
| `GlanceAppWidget.onCompositionError(context, glanceId, appWidgetId, throwable)` | overridable `fun` (Glance 1.1.0+) | inflates `errorUiLayout` (rethrows if it is `0`) | Called when composition fails; override to render a custom `RemoteViews` (e.g. with a retry action) instead of the static `errorUiLayout`. |

## Notes

- Compose does not allow `try`/`catch` directly around composable calls — perform data loading and other fallible work in plain (non-composable) code inside `provideContent`, then branch on success/failure to decide which composable tree to emit.
- `errorUiLayout` is a last-resort static fallback for cases the app didn't catch itself (e.g. an unexpected exception during composition); it is plain `RemoteViews` XML, not a Glance composable.
- `onCompositionError` receives the `appWidgetId` directly and can call `AppWidgetManager.updateAppWidget()` with a custom `RemoteViews` (e.g. showing the error message and a retry `PendingIntent`), giving finer control than the static `errorUiLayout`.
- In the example, `UpgradeToHelloWorldPro` stands for your `GlanceAppWidgetReceiver` class (a `BroadcastReceiver`), which is why the guide uses `PendingIntent.getBroadcast`.
- Artifact: `androidx.glance:glance-appwidget`.

- On Android 17 the bitmap memory limit also ends in `onCompositionError`; push a lightweight `RemoteViews` with no bitmaps there. See [widget-updates](./widget-updates.md).
- Source: https://developer.android.com/develop/ui/compose/glance/error-handling (fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [glance-app-widget](./glance-app-widget.md)
- [actions](./actions.md)
