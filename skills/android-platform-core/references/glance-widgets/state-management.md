# GlanceStateDefinition / PreferencesGlanceStateDefinition

Defines where and how a `GlanceAppWidget`'s persisted state is stored, and how to read it in composition. Package: `androidx.glance.state` (`androidx.glance.appwidget.state` for the app-widget-scoped helpers).

## Signature / Usage

```kotlin
public interface GlanceStateDefinition<T> {
    public fun getLocation(context: Context, fileKey: String): File
    public suspend fun getDataStore(context: Context, fileKey: String): DataStore<T>
}

public object PreferencesGlanceStateDefinition : GlanceStateDefinition<Preferences>

@Composable
public inline fun <reified T> currentState(): T

public suspend fun updateAppWidgetState(
    context: Context,
    glanceId: GlanceId,
    updateState: suspend (MutablePreferences) -> Unit,
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `getLocation(context, fileKey)` | `fun` | — | File path used to persist the widget's state. |
| `getDataStore(context, fileKey)` | `suspend fun` | — | Creates the underlying `DataStore<T>`. |
| `PreferencesGlanceStateDefinition` | `GlanceStateDefinition<Preferences>` | — | Built-in definition backed by Jetpack DataStore `Preferences`; the default `stateDefinition` on `GlanceAppWidget`. |
| `currentState<T>()` | `@Composable inline fun` (reified `T`) | — | Reads the current state value inside a Glance composition. |
| `updateAppWidgetState(context, glanceId, updateState)` | `suspend fun` | — | Mutates the persisted `Preferences` for one widget instance. |

## Notes

- A `GlanceAppWidget` is stateless and instantiated on demand — any in-memory state can be destroyed at any time, since widgets run in a separate process; persist widget-specific state through `stateDefinition`, not fields on the class.
- Distinguish **Application State** (your app's own data source, e.g. a repository/database, read directly in `provideGlance`/composition) from **Glance State** (widget-local state such as a checkbox toggle, stored via `GlanceStateDefinition`).
- Use a distinct `GlanceStateDefinition` per widget UI variant; the definition itself should not change once set, only the stored data.
- Package: `androidx.glance.state` (base module) with app-widget update helpers in `androidx.glance.appwidget.state`, artifacts `androidx.glance:glance` / `androidx.glance:glance-appwidget`.

- `updateAppWidgetState` alone does not redraw the widget; follow it with `update(context, glanceId)` or `updateAll(context)`.
- Source: https://developer.android.com/develop/ui/compose/glance/create-app-widget (redraw after `updateAppWidgetState`; fetched 2026-12-24).
- Source: https://developer.android.com/develop/ui/compose/glance/glance-app-widget (fetched 2026-12-23).
- Source: `androidx.glance:glance:1.2.0` sources.jar (`GlanceStateDefinition`, `currentState`), https://dl.google.com/android/maven2/androidx/glance/glance/1.2.0/glance-1.2.0-sources.jar (fetched 2026-12-24).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [widget-updates](./widget-updates.md)
- [glance-app-widget](./glance-app-widget.md)
