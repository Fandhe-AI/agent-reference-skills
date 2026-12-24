# Image

Lays out and draws an image from an `ImageProvider`. Package: `androidx.glance`.

## Signature / Usage

```kotlin
@Composable
public fun Image(
    provider: ImageProvider,
    contentDescription: String?,
    modifier: GlanceModifier = GlanceModifier,
    contentScale: ContentScale = ContentScale.Fit,
    colorFilter: ColorFilter? = null,
)

@Composable
public fun Image(
    provider: ImageProvider,
    contentDescription: String?,
    @FloatRange(from = 0.0, to = 1.0) alpha: Float,
    modifier: GlanceModifier = GlanceModifier,
    contentScale: ContentScale = ContentScale.Fit,
    colorFilter: ColorFilter? = null,
)
```

```kotlin
Image(
    provider = ImageProvider(R.drawable.ic_logo),
    contentDescription = "My image",
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `provider` | `ImageProvider` | — | Resource reference for the image to draw. |
| `contentDescription` | `String?` | — | Accessibility description. |
| `alpha` | `Float` (`@FloatRange(0.0, 1.0)`) | — | Optional opacity overload. |
| `modifier` | `GlanceModifier` | `GlanceModifier` | Applied to the image. |
| `contentScale` | `ContentScale` | `ContentScale.Fit` | How the image is scaled to fit its bounds. |
| `colorFilter` | `ColorFilter?` | `null` | Optional tint/filter. |

## Notes

- Lays out using the image's intrinsic width/height unless overridden by `modifier.width`/`height`/`size`.
- Package: `androidx.glance`, artifact `androidx.glance:glance`, backed by `RemoteViews`-compatible drawables.

- `ImageProvider(bitmap)` and `ImageProvider(resId)` come from `import androidx.glance.ImageProvider`; `ImageProvider(uri)` comes from `import androidx.glance.appwidget.ImageProvider`. When serving a cached file through a `FileProvider` URI, grant `Intent.FLAG_GRANT_READ_URI_PERMISSION` to every installed `Intent.CATEGORY_HOME` launcher package so the host can render the image. This lets every installed launcher read the file, so share only images that are meant for the widget. The Android 17 guide prefers passing a downsampled `Bitmap` with `ImageProvider(bitmap)`, because `FileProvider` grants fail when a work-profile widget is placed on a personal home screen (https://developer.android.com/about/versions/17/behavior-changes-17, fetched 2026-12-24).
- Android 17 limits the bitmap memory of a widget update; see [widget-updates](./widget-updates.md).
- Source: https://developer.android.com/develop/ui/compose/glance/create-app-widget (fetched 2026-12-23).
- Source: `androidx.glance:glance-appwidget:1.2.0` sources.jar, https://dl.google.com/android/maven2/androidx/glance/glance-appwidget/1.2.0/glance-appwidget-1.2.0-sources.jar (fetched 2026-12-23).

## Related

- [glance-modifier](./glance-modifier.md)
