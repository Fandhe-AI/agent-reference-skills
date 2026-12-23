# GlanceWearWidgetService / GlanceWearWidget

Entry-point `Service` a Wear app extends to provide a Wear Widget (the partial-height 2x1/2x2 successor to full-screen tiles). The service exposes a `GlanceWearWidget`, whose `provideWidgetData()` builds the widget's content as a Remote Compose document.

## Signature / Usage

```kotlin
@AssociateWithGlanceWearWidget(HelloWidget::class)
class HelloWidgetService : GlanceWearWidgetService() {
    override val widget: GlanceWearWidget = HelloWidget()
}

class HelloWidget : GlanceWearWidget() {
    override suspend fun provideWidgetData(
        context: Context,
        params: WearWidgetParams,
    ): WearWidgetData {
        return WearWidgetDocument(
            background = {
                RemoteBox(
                    modifier =
                        RemoteModifier.fillMaxSize()
                            .background(Color.Blue.rc),
                )
            },
        ) {
            HelloWidgetContent()
        }
    }
}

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

Manifest declaration:

```xml
<service
    android:name=".snippets.widget.HelloWidgetService"
    android:exported="true"
    android:icon="@mipmap/ic_launcher"
    android:label="@string/hello_widget_label"
    android:permission="com.google.android.wearable.permission.BIND_TILE_PROVIDER">

    <intent-filter>
        <action android:name="androidx.glance.wear.action.BIND_WIDGET_PROVIDER" />
        <!-- If you already have a Tile, omit the following line and the
             Tile compatibility metadata. -->
        <action android:name="androidx.wear.tiles.action.BIND_TILE_PROVIDER" />
    </intent-filter>

    <meta-data
        android:name="androidx.glance.wear.widget.provider"
        android:resource="@xml/hello_widget_info" />

    <meta-data
        android:name="androidx.wear.tiles.PREVIEW"
        android:resource="@drawable/tile_preview" />

    <!-- Required for Tile compatibility mode (renderer 1.6 or higher). -->
    <meta-data
        android:name="tiles_schema_major_version"
        android:value="1" />
    <meta-data
        android:name="tiles_schema_minor_version"
        android:value="600" />
</service>
```

Widget info XML (`res/xml/hello_widget_info.xml`), declaring supported container sizes:

```xml
<wearwidget-provider
    description="@string/hello_widget_description"
    icon="@mipmap/ic_launcher"
    label="@string/hello_widget_label"
    preferredType="SMALL">

    <container
        type="SMALL"
        previewImage="@drawable/widget_preview_small" />
    <container
        type="LARGE"
        previewImage="@drawable/widget_preview_large" />
</wearwidget-provider>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `@AssociateWithGlanceWearWidget(HelloWidget::class)` | annotation on the service | — | Associates the `GlanceWearWidgetService` with its `GlanceWearWidget` class. |
| `GlanceWearWidget.triggerUpdateAll(context)` | `Context` | — | Requests a content update for all active instances of the widget, e.g. `HelloWidget().triggerUpdateAll(context)`. |
| `GlanceWearWidget.triggerUpdate(context, WidgetInstanceId)` | `Context`, `WidgetInstanceId` | — | Updates a specific widget instance without refreshing all active instances. |
| `WearWidgetPreview(widget, params, modifier, useBaselineHostVersion)` | `@Composable` preview helper | `useBaselineHostVersion = false` | Previews the widget in Android Studio with `@Preview`; `params` comes from `@PreviewParameter(SquircleAllWidgetPreviewParams::class)` (or `RoundAllWidgetPreviewParams` / `RectangularAllWidgetPreviewParams`). |
| `WearWidgetPreview(document, params, modifier, useBaselineHostVersion)` | `@Composable` preview helper | `useBaselineHostVersion = false` | Previews a `WearWidgetDocument` directly, without a widget instance (added in `1.0.0-alpha25`). |
| `GlanceWearWidgetService.widget` | `GlanceWearWidget` | — | Abstract property returning the single widget instance this service provides. |
| `GlanceWearWidget.provideWidgetData(context, params)` | `suspend (Context, WearWidgetParams) -> WearWidgetData` | — | `@MainThread` suspend function invoked by the system to produce the widget's content; the `suspend` modifier lets it dispatch work to another dispatcher internally, but the call itself is made on the main thread. |
| `WearWidgetDocument(edgeToEdge, background, content)` | `WearWidgetData` | `edgeToEdge = false`, `background = null` | Builds the widget's Remote Compose document; `background` and `content` are `@RemoteComposable` lambdas. With `background = null` and `edgeToEdge = false` a default surface color is applied. With `edgeToEdge = true` there is no inner padding and spacing is the developer's responsibility; leaving it `false` is highly recommended. |
| `WearWidgetParams.horizontalPaddingDp` / `verticalPaddingDp` / `cornerRadiusDp` | `Float` | — | Inner padding and corner radius of the widget container (public since `1.0.0-alpha22`). |
| `WearWidgetConfigExtras.fromIntent(intent)` | `WearWidgetConfigExtras?` | — | Extracts `instanceId` and `provider` from the intent that launched a widget configuration activity; `null` when the category or the required extras are missing or invalid. |
| `WearWidgetContentTooLargeException` | `RuntimeException` | — | Thrown when the serialized widget content exceeds `MAX_CONTENT_SIZE_BYTES` (400 KB), usually because of large bitmaps in `RemoteImage`; scale them down to their displayed size. |
| `<wearwidget-provider preferredType>` | `"SMALL"` \| `"LARGE"` | — | XML attribute naming the default container size shown when the system has not chosen otherwise. |
| `<container type>` | `"SMALL"` \| `"LARGE"` | — | One `<container>` element per supported size (2x1 small, 2x2 large), each with its own `previewImage`. |

## Notes

- Package/artifacts (versions per the get-started guide, page last updated 2026-12-21): `androidx.glance.wear:wear`, `androidx.glance.wear:wear-core` (widget runtime, `1.0.0-alpha25`), `androidx.compose.remote:remote-creation-compose`, `androidx.compose.remote:remote-core` (Remote Compose, `1.0.0-alpha26`), `androidx.wear.compose.remote:remote-material3` (Material3 Remote Compose components, `1.0.0-alpha18`). Optional tooling from the same dependency block: `androidx.compose.remote:remote-tooling-preview:1.0.0-alpha26`, `androidx.wear.compose:compose-ui-tooling:1.7.2`, `androidx.wear.tiles:tiles-tooling-preview:1.6.2`, and `debugImplementation("androidx.wear.tiles:tiles-renderer:1.6.2")`. All Wear Widget and Remote Compose artifacts are alpha.
- Always supply the background composable directly to `WearWidgetDocument(background = ...)` so the host system can paint and mask it to the native OEM container shape; do not set a transparent or black canvas and draw a custom rounded container inside the layout (floating box / letterboxing defects on some devices). The root container composable must use `RemoteModifier.fillMaxSize()`, because container dimensions and safe insets vary across watch models.
- `WearWidgetBrush` and its `WearWidgetDocument` / `WearWidgetPreview` overloads will be removed in a future alpha (announced in `1.0.0-alpha24`); use composable backgrounds.
- Default squircle preview container specs since `1.0.0-alpha23`: height 64dp (small) / 124dp (large), corner radius 32dp, safe inner padding 10dp.
- A widget configuration activity must declare the `com.google.android.clockwork.tiles.category.PROVIDER_CONFIG` category in its `<intent-filter>` (checked by lint since `1.0.0-alpha23`). The configuration constants moved from `GlanceWearWidget` to `WearWidgetConfigExtras` in `1.0.0-alpha22`.
- The `tiles_schema_major_version` = 1 / `tiles_schema_minor_version` = 600 metadata is required for Tile compatibility mode: tile schema minor versions increment by 100, so these correspond to renderer 1.6, and devices with a lower renderer ignore the service. If a separate `TileService` is kept, omit the `BIND_TILE_PROVIDER` intent-filter action, `androidx.wear.tiles.PREVIEW` and the schema version metadata, but keep `android:permission="com.google.android.wearable.permission.BIND_TILE_PROVIDER"` on the `<service>`.
- Predefined preview suites (from `androidx.glance.wear:wear-tooling-preview`, referenced by the guide): `SquircleAllWidgetPreviewParams` (rounded rectangle containers), `RoundAllWidgetPreviewParams` (pill-shaped containers), `RectangularAllWidgetPreviewParams` (uncropped rectangular containers with safe padding). To generate `previewImage` assets, use `@Preview(name = "Widget Preview Asset", device = "spec:width=1000dp,height=1000dp,dpi=320")` with `RectangularAllWidgetPreviewParams` (generates small and large variants) and save the images to `res/drawable-nodpi/`, e.g. `widget_preview_small.png` / `widget_preview_large.png`.
- `adb ... add-tile` adds a FULLSCREEN tile by default; pass `--ei type [0|1|2]` to choose the size (type 0 is FULLSCREEN, the others are LARGE and SMALL). With Wear Widget library versions up to `1.0.0-alpha10`, app-triggered `triggerUpdate()` might fail for non-fullscreen types depending on device state (fixed starting in `1.0.0-alpha11`).
- The manifest `<service>` reuses the tiles permission `com.google.android.wearable.permission.BIND_TILE_PROVIDER` and can declare both `androidx.glance.wear.action.BIND_WIDGET_PROVIDER` and `androidx.wear.tiles.action.BIND_TILE_PROVIDER` intent-filter actions on the same service class — see migrate-from-tiles for the dual-service vs. single-service strategy this enables.
- Requires a Wear OS 7 emulator or device (Wear Widgets renderer 1.6.1+) and `compileSdk`/`targetSdk` 37+.
- Debug via `adb shell am broadcast -a com.google.android.wearable.app.DEBUG_SURFACE --es operation add-tile --ecn component <package>/.HelloWidgetService` to add the widget to the carousel, and `-a com.google.android.wearable.app.DEBUG_SYSUI --es operation show-tile --ei index 0` to display it.
- This is a distinct, Wear-only API from the mobile `androidx.glance.appwidget` Glance widgets (RemoteViews-based, covered under android-platform-core) — do not confuse `GlanceWearWidget` with `GlanceAppWidget`.
- Source: https://developer.android.com/training/wearables/widgets/get_started (retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/glance-wear (retrieved 2026-12-23)

## Related

- [remote-compose-layout](./remote-compose-layout.md)
- [remote-state-and-actions](./remote-state-and-actions.md)
- [migrate-from-tiles](./migrate-from-tiles.md)
