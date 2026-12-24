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

Read the state in the composition, and update it from an `ActionCallback`:

Adapted (not in the official docs): the imports, `providePreview`, and the receiver class are omitted from the androidx demo.

Snippet taken from https://github.com/androidx/androidx/blob/e6d33dd5d0a60001a5784d84123b05308d35f410/glance/glance-appwidget/integration-tests/demos/src/main/java/androidx/glance/appwidget/demos/DefaultStateAppWidget.kt

```kotlin
// Defines a state key for [currentState]
private val CountClicksKey = intPreferencesKey("CountClicks")

// Defines an action key for [actionRunCallback]
private val ClickValueKey = ActionParameters.Key<Int>("ClickValue")

class DefaultStateAppWidget : GlanceAppWidget() {

    override suspend fun provideGlance(context: Context, id: GlanceId) = provideContent {
        // Get the current stored value for the given Key.
        val count = currentState(CountClicksKey) ?: 0
        Content(count)
    }

    @Composable
    private fun Content(count: Int) {
        Row(
            modifier =
                GlanceModifier.fillMaxSize()
                    .appWidgetBackground()
                    .padding(16.dp)
                    .background(R.color.default_widget_background),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Button(
                modifier = GlanceModifier.defaultWeight(),
                text = "-",
                style = TextStyle(textAlign = TextAlign.Center),
                onClick = actionRunCallback<ClickAction>(actionParametersOf(ClickValueKey to -1)),
            )
            Text(
                modifier = GlanceModifier.defaultWeight(),
                text = "$count",
                style = TextStyle(textAlign = TextAlign.Center),
            )
            Button(
                modifier = GlanceModifier.defaultWeight(),
                text = "+",
                style = TextStyle(textAlign = TextAlign.Center),
                onClick = actionRunCallback<ClickAction>(actionParametersOf(ClickValueKey to 1)),
            )
        }
    }
}

class ClickAction : ActionCallback {
    override suspend fun onAction(
        context: Context,
        glanceId: GlanceId,
        parameters: ActionParameters,
    ) {
        // Get the current state of the given widget and the value provided in the ActionParameters
        updateAppWidgetState(context, glanceId) { state ->
            state[CountClicksKey] = (state[CountClicksKey] ?: 0) + (parameters[ClickValueKey] ?: 0)
        }
        // Trigger the widget update
        DefaultStateAppWidget().update(context, glanceId)
    }
}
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

- The usage example is adapted from the androidx Glance demo by omitting the imports, `providePreview`, and the receiver class. `R.color.default_widget_background` is a resource of the demo app; use your own color.
- `currentState(key)` is an overload that reads one `Preferences.Key` value and returns `null` if it is not set.
- `updateAppWidgetState` alone does not redraw the widget; follow it with `update(context, glanceId)` or `updateAll(context)`.
- Source: https://github.com/androidx/androidx/blob/e6d33dd5d0a60001a5784d84123b05308d35f410/glance/glance-appwidget/integration-tests/demos/src/main/java/androidx/glance/appwidget/demos/DefaultStateAppWidget.kt (usage example; fetched 2026-12-24).
- Source: https://developer.android.com/develop/ui/compose/glance/create-app-widget (redraw after `updateAppWidgetState`; fetched 2026-12-24).
- Source: https://developer.android.com/develop/ui/compose/glance/glance-app-widget (fetched 2026-12-23).
- Source: `androidx.glance:glance:1.2.0` sources.jar (`GlanceStateDefinition`, `currentState`), https://dl.google.com/android/maven2/androidx/glance/glance/1.2.0/glance-1.2.0-sources.jar (fetched 2026-12-24).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [widget-updates](./widget-updates.md)
- [glance-app-widget](./glance-app-widget.md)
