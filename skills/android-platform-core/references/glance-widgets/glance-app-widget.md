# GlanceAppWidget

Base class for defining an app widget built with Glance. Package: `androidx.glance.appwidget`.

## Signature / Usage

```kotlin
public abstract class GlanceAppWidget(
    @LayoutRes internal open val errorUiLayout: Int = R.layout.glance_error_layout,
) {
    public open val sizeMode: SizeMode = SizeMode.Single
    public open val previewSizeMode: PreviewSizeMode = SizeMode.Single
    public open val stateDefinition: GlanceStateDefinition<*>? = PreferencesGlanceStateDefinition

    public abstract suspend fun provideGlance(context: Context, id: GlanceId)
    public open suspend fun providePreview(context: Context, widgetCategory: Int) {}
    public suspend fun update(context: Context, id: GlanceId)
}

public suspend fun GlanceAppWidget.updateAll(context: Context)
public suspend inline fun <reified State> GlanceAppWidget.updateIf(
    context: Context,
    predicate: (State) -> Boolean,
)
```

```kotlin
class MyAppWidget : GlanceAppWidget() {

    override suspend fun provideGlance(context: Context, id: GlanceId) {

        // In this method, load data needed to render the AppWidget.
        // Use `withContext` to switch to another thread for long running
        // operations.

        provideContent {
            // create your AppWidget here
            Text("Hello World")
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `sizeMode` | `SizeMode` | `SizeMode.Single` | Controls how the widget composes for different sizes (`Single` / `Exact` / `Responsive`). |
| `previewSizeMode` | `PreviewSizeMode` | `SizeMode.Single` | Size mode used when rendering the widget-picker preview via `providePreview`. |
| `stateDefinition` | `GlanceStateDefinition<*>?` | `PreferencesGlanceStateDefinition` | Data store definition used for `currentState()` in the composition. `null` disables state. |
| `errorUiLayout` | `Int` (`@LayoutRes`) | `R.layout.glance_error_layout` | Layout shown if the widget composition throws. |

## Notes

- `provideGlance()` must call `provideContent { ... }` to emit the composable tree; the KDoc says it runs in the background as a `CoroutineWorker`, subject to the WorkManager time limit (currently ten minutes) before `provideContent`, after which the composition keeps running for about 45 seconds (extended while interactions or update requests arrive). The create-widget guide says `provideGlance` runs on the main thread; either way, use `withContext` for long work.
- Use `withContext()` inside `provideGlance` to move long-running data loading off the caller thread.
- `update(context, id)` re-runs the composition for one widget and pushes the result to `AppWidgetManager`; the `updateAll(context)` extension updates every instance; the `updateIf` extension updates conditionally based on stored state.
- `PreviewSizeMode` is a sealed interface that extends `SizeMode`; `SizeMode.Single` and `SizeMode.Responsive` implement it, so `SizeMode.Single` is a valid default for `previewSizeMode` (see [size-modes](./size-modes.md)).
- `providePreview(context, widgetCategory)` (Android 15+, `compileSdk` 35+) renders a single, non-recomposing preview; combine with `GlanceAppWidgetManager.setWidgetPreviews()` (see [generated-previews](./generated-previews.md); rate-limited to ~2 calls/hour) to publish personalized widget-picker previews. Override `previewSizeMode` if elements are missing from the preview at minimum size.
- Since `androidx.glance` 1.2.0-beta01 the libraries' default `minSdk` moved from API 21 to API 23 (shipped in stable 1.2.0, 2026-08-26; https://developer.android.com/jetpack/androidx/releases/glance). 1.2.0 also deprecates the legacy wear library in favor of `androidx.glance.wear`.
- Artifact: `androidx.glance:glance-appwidget`.
- Distinct from mobile Jetpack Compose; a `GlanceAppWidget` composition compiles down to `RemoteViews`, so only Glance-specific composables (not `androidx.compose.*`) can be used inside `provideContent`.

- Source: https://developer.android.com/develop/ui/compose/glance/create-app-widget (fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [GlanceAppWidgetReceiver](./glance-app-widget-receiver.md)
- [size-modes](./size-modes.md)
- [state-management](./state-management.md)
- [widget-updates](./widget-updates.md)
