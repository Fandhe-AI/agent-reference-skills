# Updating a GlanceAppWidget: update, updateAll, WorkManager

APIs for triggering recomposition/refresh of running widget instances. Package: `androidx.glance.appwidget`.

## Signature / Usage

`update` is a member of `GlanceAppWidget`; `updateAll` and `updateIf` are top-level extensions.

```kotlin
public suspend fun update(context: Context, id: GlanceId)

public suspend fun GlanceAppWidget.updateAll(context: Context)
public suspend inline fun <reified State> GlanceAppWidget.updateIf(
    context: Context,
    predicate: (State) -> Boolean,
)
```

```kotlin
MyAppWidget().update(context, glanceId)
```

```kotlin
val manager = GlanceAppWidgetManager(context)
val widget = GlanceSizeModeWidget()
val glanceIds = manager.getGlanceIds(widget.javaClass)
glanceIds.forEach { glanceId ->
    widget.update(context, glanceId)
}
```

```kotlin
// Updates all placed instances of MyAppWidget
MyAppWidget().updateAll(context)

// Iterate over all placed instances of MyAppWidget and update if the state of
// the instance matches the given predicate
MyAppWidget().updateIf<State>(context) { state ->
    state == State.Completed
}
```

```kotlin
class DataSyncWorker(
    val context: Context,
    val params: WorkerParameters,
) : CoroutineWorker(context, params) {

    override suspend fun doWork(): Result {
        // Fetch data or do some work and then update all instance of your widget
        MyAppWidget().updateAll(context)
        return Result.success()
    }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `update(context, id)` | `suspend fun` | Re-runs composition for one widget instance and pushes the resulting `RemoteViews` to `AppWidgetManager`. |
| `updateAll(context)` | `suspend fun` (extension) | Updates every currently-placed instance of the widget class. |
| `updateIf<State>(context, predicate)` | `suspend inline fun` (extension, reified `State`) | Updates the instances whose stored state satisfies `predicate`. Throws `IllegalArgumentException` if `stateDefinition` is `null`. |
| `GlanceAppWidgetManager(context).getGlanceIds(widgetClass)` | `suspend fun` | Returns the `GlanceId`s of all currently placed instances of a `GlanceAppWidget` subclass. |

## Notes

- `update`/`updateAll`/`updateIf` are suspend functions — call them from a coroutine (e.g. inside an `ActionCallback`, a `CoroutineWorker`, or another background-safe scope), not directly on the main thread from a broadcast receiver.
- Recommended update timing: immediately in response to user interaction, app-foreground activity, or an FCM/broadcast event; for periodic background refresh use `updatePeriodMillis` (up to once every ~30 minutes) or schedule a `WorkManager` job (e.g. every 15 minutes) — avoid updating every minute while the app isn't awake to prevent battery drain.
- Artifact: `androidx.glance:glance-appwidget`. `WorkManager` itself is documented in the `android-background-work` skill; this page only covers the Glance-side call pattern.

- `updateAppWidgetState` writes the preferences to the backing `DataStore` but does not recompose the widget or push new `RemoteViews`; call `update(context, glanceId)` or `updateAll(context)` afterwards, especially in `CoroutineWorker` tasks and `ActionCallback` handlers.

### Widget bitmap memory limit (Android 17)

- `system_server` adds up the image data of every orientation and size bucket in a `RemoteViews` update. The ceiling is `6 * width * height` bytes, computed once at boot from the real size of the default display, and applies per widget instance (`appWidgetId`), with no per-package or per-host aggregate cap.
- Apps targeting API 37 or higher get `IllegalArgumentException` ("RemoteViews for widget update exceeds maximum bitmap memory usage"); for apps targeting API 36 or lower the system only logs a warning (`Slog.w`). The Glance guides word the condition as "on Android 17 and higher".
- Counted: in-memory `Bitmap` and bitmap-backed `Icon` objects (including `ImageProvider(bitmap)`), each unique instance once per `RemoteViews` hierarchy. URI-backed images (including `ImageProvider(uri)`) do not count toward this cap, but the host process decodes the referenced file at full resolution, so write a downsampled image first.
- Downsample to the widget's viewable dimensions and use `Bitmap.Config.RGB_565` for opaque images.
- With `SizeMode.Responsive` or `SizeMode.Exact`, `provideContent` runs once per size bucket: decode each shared `Bitmap` once in `provideGlance` before `provideContent`.
- In classic `AppWidgetProvider` code, replace images with a full `updateAppWidget`, not `partiallyUpdateAppWidget`.
- Provide a zero-bitmap fallback in `onCompositionError` (see [error-handling](./error-handling.md)).
- Inspect the current usage with `adb shell dumpsys appwidget`.

Official helper for estimating the budget (code unchanged, including `FALLBACK_MAX_BYTES`). As the same page explains, the result is an estimate: the system caches the real ceiling once at boot, so unfolding a foldable or raising the display resolution after boot can make the result larger than the enforced ceiling. Always downsample images to the widget's viewable dimensions first.

Snippet taken from https://developer.android.com/about/versions/17/behavior-changes-17

```kotlin
private const val FALLBACK_MAX_BYTES = 15_000_000L

fun calculateWidgetMemoryCapBytes(context: Context): Long {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
        val wm = context.getSystemService(WindowManager::class.java)
            ?: return FALLBACK_MAX_BYTES
        val bounds = wm.currentWindowMetrics.bounds
        return 6L * bounds.width().toLong() * bounds.height().toLong()
    }
    val dm = context.resources.displayMetrics
    return 6L * dm.widthPixels.toLong() * dm.heightPixels.toLong()
}
```

- Source: https://developer.android.com/develop/ui/compose/glance/glance-app-widget (fetched 2026-12-23).
- Source: https://developer.android.com/develop/ui/compose/glance/create-app-widget (fetched 2026-12-23).
- Source: https://developer.android.com/about/versions/17/behavior-changes-17 (fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [glance-app-widget](./glance-app-widget.md)
- [state-management](./state-management.md)
