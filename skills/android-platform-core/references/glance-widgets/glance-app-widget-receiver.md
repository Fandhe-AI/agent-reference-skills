# GlanceAppWidgetReceiver

`AppWidgetProvider` subclass that bridges platform app-widget broadcasts to a `GlanceAppWidget`. Package: `androidx.glance.appwidget`.

## Signature / Usage

```kotlin
public abstract class GlanceAppWidgetReceiver : AppWidgetProvider() {
    abstract val glanceAppWidget: GlanceAppWidget
    @ExperimentalGlanceApi public open val coroutineContext: CoroutineContext = Dispatchers.Default

    override fun onUpdate(context: Context, appWidgetManager: AppWidgetManager, appWidgetIds: IntArray)
    override fun onAppWidgetOptionsChanged(context: Context, appWidgetManager: AppWidgetManager, appWidgetId: Int, newOptions: Bundle)
    override fun onDeleted(context: Context, appWidgetIds: IntArray)
    override fun onReceive(context: Context, intent: Intent)
}
```

```kotlin
class MyAppWidgetReceiver : GlanceAppWidgetReceiver() {

    // Let MyAppWidgetReceiver know which GlanceAppWidget to use
    override val glanceAppWidget: GlanceAppWidget = MyAppWidget()
}
```

Adapted (not in the official docs): `android:name` is changed from the guide's `MyReceiver` to the `MyAppWidgetReceiver` class above.

```xml
<receiver android:name=".MyAppWidgetReceiver"
          android:exported="false">
    <intent-filter>
        <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
    </intent-filter>
    <meta-data android:name="android.appwidget.provider"
               android:resource="@xml/my_app_widget_info" />
</receiver>
```

```xml
<!-- res/xml/my_app_widget_info.xml -->
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:minWidth="40dp"
    android:minHeight="40dp"
    android:targetCellWidth="1"
    android:targetCellHeight="1"
    android:maxResizeWidth="250dp"
    android:maxResizeHeight="120dp"
    android:updatePeriodMillis="86400000"
    android:description="@string/example_appwidget_description"
    android:previewLayout="@layout/example_appwidget_preview"
    android:initialLayout="@layout/glance_default_loading_layout"
    android:configure="com.example.android.ExampleAppWidgetConfigurationActivity"
    android:resizeMode="horizontal|vertical"
    android:widgetCategory="home_screen"
    android:widgetFeatures="reconfigurable|configuration_optional" />
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `glanceAppWidget` | `GlanceAppWidget` | — | Abstract; the widget instance used to generate content and send it to `AppWidgetManager`. |
| `coroutineContext` | `CoroutineContext` | `Dispatchers.Default` | Context used for background update work; overridable. Annotated `@ExperimentalGlanceApi`. |

### `appwidget-provider` XML attributes referenced from `<meta-data android:resource>`

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `minWidth` / `minHeight` | `dp` | — | Default widget size; backward-compat path for Android 11 and lower. |
| `targetCellWidth` / `targetCellHeight` | grid cells | — | Default widget size in grid cells (Android 12+); takes precedence over `minWidth`/`minHeight`. |
| `maxResizeWidth` / `maxResizeHeight` | `dp` | — | Maximum recommended size when the widget is resized. |
| `updatePeriodMillis` | `Long` | `0` | Passive update frequency; recommended no more than once per hour. |
| `previewImage` | drawable resource | — | Static image preview for the widget picker (Android 11 and lower). |
| `initialLayout` | layout resource | — | Placeholder `RemoteViews` layout shown before Glance renders (typically `@layout/glance_default_loading_layout`). |
| `previewLayout` | layout resource | — | Scalable XML preview for the widget picker (Android 12+). |
| `configure` | Activity class name | — | Configuration `Activity` launched when the widget is placed. |
| `resizeMode` | `horizontal` \| `vertical` \| both | — | Enables user resizing along the given axes. |
| `widgetCategory` | `home_screen` \| `keyguard` | — | Where the widget can be placed. |

## Notes

- `onUpdate()`, `onAppWidgetOptionsChanged()`, `onDeleted()` delegate to Glance's async worker; if overridden, always call `super`.
- The manifest example is adapted from the guide: `android:name` points to `MyAppWidgetReceiver`; use the package-qualified name of your own receiver.
- `android:exported="false"` is enough for system broadcasts: per the `<receiver>` reference, such a receiver still receives messages sent by the system, by components of the same app, and by apps with the same user ID. The guide's setup example uses `"true"`, which also lets other apps send broadcasts to the receiver. Source: https://developer.android.com/guide/topics/manifest/receiver-element (fetched 2026-12-24).
- Callback methods run under a strict 10-second background execution limit; never call `goAsync()` yourself (Glance manages this).
- Package/artifact: `androidx.glance.appwidget` / `androidx.glance:glance-appwidget`.
- `<receiver>` and `appwidget-provider` XML declaration are the widget-specific manifest surface; general `<receiver>` semantics are covered by the `app-components` category.

- `onEnabled(context)` and `onDisabled(context)` are inherited from `AppWidgetProvider` (first instance created / last instance removed); `GlanceAppWidgetReceiver` does not override them.
- Source: https://developer.android.com/develop/ui/compose/glance/create-app-widget (receiver class, manifest, callbacks; fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [GlanceAppWidget](./glance-app-widget.md)
- [widget-updates](./widget-updates.md)
