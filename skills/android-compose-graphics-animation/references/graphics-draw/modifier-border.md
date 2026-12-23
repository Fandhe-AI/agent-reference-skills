# Modifier.border

Draws a border with the given width, color or brush, and shape on top of the content.

## Signature / Usage

```kotlin
public fun Modifier.border(border: BorderStroke, shape: Shape = RectangleShape): Modifier

public fun Modifier.border(width: Dp, color: Color, shape: Shape = RectangleShape): Modifier

public fun Modifier.border(width: Dp, brush: Brush, shape: Shape): Modifier
```

```kotlin
@Composable
fun BorderSample() {
    Text("Text with  square border", modifier = Modifier.border(4.dp, Color.Magenta).padding(10.dp))
}
```

With a brush and a shape:

```kotlin
@Composable
fun BorderSampleWithBrush() {
    val gradientBrush =
        Brush.horizontalGradient(
            colors = listOf(Color.Red, Color.Blue, Color.Green),
            startX = 0.0f,
            endX = 500.0f,
            tileMode = TileMode.Repeated,
        )
    Text(
        "Text with gradient border",
        modifier =
            Modifier.border(width = 2.dp, brush = gradientBrush, shape = CircleShape)
                .padding(10.dp),
    )
}
```

With a `BorderStroke`:

```kotlin
@Composable
fun BorderSampleWithDataClass() {
    Text(
        "Text with gradient border",
        modifier =
            Modifier.border(border = BorderStroke(2.dp, Color.Blue), shape = CutCornerShape(8.dp))
                .padding(10.dp),
    )
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `border` | `BorderStroke` | — | Width and brush of the border. |
| `width` | `Dp` | — | Border width. Use `Dp.Hairline` for a hairline border. |
| `color` | `Color` | — | Border color. |
| `brush` | `Brush` | — | Brush that paints the border. |
| `shape` | `Shape` | `RectangleShape` | Shape of the border. The `brush` overload has no default. |

## Notes

- Compose Foundation 1.13.0 changed the drawing implementation; the public signatures did not change. The release notes state that the new implementation is more performant, that it supports generic and polygon shapes with a runtime shader, that it consistently uses the outline size, and that an edge case with certain rounded rectangle outlines is fixed.
- Temporary opt-outs in `ComposeFoundationFlags` (all `true` by default): `isNewBorderImplementationEnabled` (new implementation), `isBorderMatchesOutlineBoundsFixEnabled` (use the outline bounds; effective only with the new implementation), `isRoundedRectangleBorderRenderingFixEnabled` (rounded rectangle outlines that do not start at `(0, 0)`).
- Package: `androidx.compose.foundation`.
- Source: https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-sources.jar (`Border.kt`, `ComposeFoundationFlags.kt`, `border/BorderLogic.kt`, Compose Foundation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-samples-sources.jar (`BorderSamples.kt`, retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/compose-foundation (1.13.0-beta02 and 1.13.0-rc01 release notes, retrieved 2026-12-23)

## Related

- [Shape](./shape.md)
- [PolygonShape](./polygon-shape.md)
- [Brush](./brush.md)
