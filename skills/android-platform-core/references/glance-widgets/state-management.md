# GlanceStateDefinition / PreferencesGlanceStateDefinition

Defines where and how a `GlanceAppWidget`'s persisted state is stored, and how to read it in composition. Package: `androidx.glance.state` (`androidx.glance.appwidget.state` for the app-widget-scoped helpers).

## Signature / Usage

```kotlin
public interface GlanceStateDefinition<T> {
    public suspend fun getLocation(context: Context, fileKey: String): File
    public suspend fun getDataStore(context: Context, fileKey: String): DataStore<T>
}

public object PreferencesGlanceStateDefinition : GlanceStateDefinition<Preferences>

@Composable
public fun <T> currentState(): T

public suspend fun updateAppWidgetState(
    context: Context,
    glanceId: GlanceId,
    updateState: suspend (MutablePreferences) -> Unit,
)
```

Adapted (not in the official docs): a self-written example that reads and toggles widget state with the 1.2.0 APIs.

```kotlin
class MyAppWidget : GlanceAppWidget() {
    override val stateDefinition = PreferencesGlanceStateDefinition

    override suspend fun provideGlance(context: Context, id: GlanceId) {
        provideContent {
            val prefs = currentState<Preferences>()
            val isChecked = prefs[booleanPreferencesKey("checked")] ?: false
            CheckBox(checked = isChecked, onCheckedChange = actionRunCallback<ToggleAction>())
        }
    }
}

class ToggleAction : ActionCallback {
    override suspend fun onAction(context: Context, glanceId: GlanceId, parameters: ActionParameters) {
        updateAppWidgetState(context, glanceId) { prefs ->
            prefs[booleanPreferencesKey("checked")] = !(prefs[booleanPreferencesKey("checked")] ?: false)
        }
        MyAppWidget().update(context, glanceId)
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `getLocation(context, fileKey)` | `suspend fun` | — | File path used to persist the widget's state. |
| `getDataStore(context, fileKey)` | `suspend fun` | — | Creates the underlying `DataStore<T>`. |
| `PreferencesGlanceStateDefinition` | `GlanceStateDefinition<Preferences>` | — | Built-in definition backed by Jetpack DataStore `Preferences`; the default `stateDefinition` on `GlanceAppWidget`. |
| `currentState<T>()` | `@Composable fun` | — | Reads the current state value inside a Glance composition. |
| `updateAppWidgetState(context, glanceId, updateState)` | `suspend fun` | — | Mutates the persisted `Preferences` for one widget instance. |

## Notes

- A `GlanceAppWidget` is stateless and instantiated on demand — any in-memory state can be destroyed at any time, since widgets run in a separate process; persist widget-specific state through `stateDefinition`, not fields on the class.
- Distinguish **Application State** (your app's own data source, e.g. a repository/database, read directly in `provideGlance`/composition) from **Glance State** (widget-local state such as a checkbox toggle, stored via `GlanceStateDefinition`).
- Use a distinct `GlanceStateDefinition` per widget UI variant; the definition itself should not change once set, only the stored data.
- Package: `androidx.glance.state` (base module) with app-widget update helpers in `androidx.glance.appwidget.state`, artifacts `androidx.glance:glance` / `androidx.glance:glance-appwidget`.

- The `MyAppWidget` / `ToggleAction` example is self-written against the 1.2.0 APIs, not taken from the official docs.
- `updateAppWidgetState` alone does not redraw the widget; follow it with `update(context, glanceId)` or `updateAll(context)`.
- Source: https://developer.android.com/develop/ui/compose/glance/glance-app-widget (fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [widget-updates](./widget-updates.md)
- [glance-app-widget](./glance-app-widget.md)
