# PolygonShape / MorphPolygonShape / CornerRounding

Foundation `Shape` implementations for polygons, stars, pills, and rectangles with rounded corners, plus morphing between two of them. Added in Compose Foundation 1.13.0.

## Signature / Usage

```kotlin
public sealed class PolygonShape : Shape

@RememberInComposition
public fun PolygonShape(builder: PolygonShapeScope.() -> PolygonShapeGeometry): PolygonShape

// PolygonShape.Companion
public fun regularPolygon(
    @IntRange(from = 3) numVertices: Int,
    rounding: CornerRounding = CornerRounding.Unrounded,
): PolygonShape

public fun star(
    @IntRange(from = 2) numPoints: Int,
    @FloatRange(from = 0.0, to = 1.0, fromInclusive = false, toInclusive = false)
    innerRadiusRatio: Float = 0.5f,
    outerRounding: CornerRounding = CornerRounding.Unrounded,
    innerRounding: CornerRounding = outerRounding,
): PolygonShape

public fun pill(@FloatRange(from = 0.0, to = 1.0) smoothing: Float = 0f): PolygonShape

public fun pillStar(
    @IntRange(from = 2) numPoints: Int,
    @FloatRange(from = 0.0, to = 1.0, fromInclusive = false, toInclusive = false)
    innerRadiusRatio: Float = 0.5f,
    @FloatRange(from = 0.0, to = 1.0) vertexSpacing: Float = 0.5f,
    @FloatRange(from = 0.0, to = 1.0) startLocation: Float = 0f,
    outerRounding: CornerRounding = CornerRounding.Unrounded,
    innerRounding: CornerRounding = outerRounding,
): PolygonShape

public fun circle(@IntRange(from = 3) numVertices: Int = 8): PolygonShape

public fun rectangle(rounding: CornerRounding): PolygonShape

public fun rectangle(
    topStartRounding: CornerRounding = CornerRounding.Unrounded,
    topEndRounding: CornerRounding = CornerRounding.Unrounded,
    bottomEndRounding: CornerRounding = CornerRounding.Unrounded,
    bottomStartRounding: CornerRounding = CornerRounding.Unrounded,
): PolygonShape

public fun absoluteRectangle(
    topLeftRounding: CornerRounding = CornerRounding.Unrounded,
    topRightRounding: CornerRounding = CornerRounding.Unrounded,
    bottomRightRounding: CornerRounding = CornerRounding.Unrounded,
    bottomLeftRounding: CornerRounding = CornerRounding.Unrounded,
): PolygonShape

// Members of PolygonShape
public fun transform(block: PolygonShapeTransformScope.() -> Unit)

public fun copy(): PolygonShape
```

```kotlin
// Members of PolygonShapeScope (receiver of the PolygonShape builder)
public fun polygon(
    @IntRange(from = 3) numVertices: Int,
    @FloatRange(from = 0.0, fromInclusive = false) radius: Float = size.minDimension / 2f,
    center: Offset = size.center,
    rounding: CornerRounding = CornerRounding.Unrounded,
): PolygonShapeGeometry

public fun polygon(
    @IntRange(from = 3) numVertices: Int,
    perVertexRounding: List<CornerRounding>,
    @FloatRange(from = 0.0, fromInclusive = false) radius: Float = size.minDimension / 2f,
    center: Offset = size.center,
): PolygonShapeGeometry

public fun polygon(
    vertices: List<Offset>,
    center: Offset = Offset.Unspecified,
    rounding: CornerRounding = CornerRounding.Unrounded,
): PolygonShapeGeometry

public fun polygon(
    vertices: List<Offset>,
    perVertexRounding: List<CornerRounding>,
    center: Offset = Offset.Unspecified,
): PolygonShapeGeometry

// Members of PolygonShapeTransformScope (receiver of transform)
public fun rotate(degrees: Float, pivot: Offset = Offset.Unspecified)

public fun translate(x: Float = 0f, y: Float = 0f)

public fun scale(
    scaleX: Float,
    scaleY: Float = scaleX,
    pivot: Offset = Offset.Unspecified,
)

public fun transform(matrix: Matrix)

public fun scaleToFit(
    contentScale: ContentScale = ContentScale.Fit,
    alignment: Alignment = Alignment.Center,
)

// CornerRounding.Companion
public fun dp(
    radius: Dp,
    @FloatRange(from = 0.0, to = 1.0) smoothing: Float = 0f,
): CornerRounding

public fun fraction(
    @FloatRange(from = 0.0, to = 1.0) fraction: Float,
    @FloatRange(from = 0.0, to = 1.0) smoothing: Float = 0f,
): CornerRounding

// PolygonShapeGeometry constructors
public constructor(
    vertices: List<Offset>,
    center: Offset = Offset.Unspecified,
    rounding: CornerRounding = CornerRounding.Unrounded,
)

public constructor(
    vertices: List<Offset>,
    perVertexRounding: List<CornerRounding>,
    center: Offset = Offset.Unspecified,
)

// Top-level functions
public fun MorphPolygonShape(start: PolygonShape, end: PolygonShape, progress: () -> Float): Shape

public fun RoundedCornerShape.toPolygonShape(): PolygonShape

public fun AbsoluteRoundedCornerShape.toPolygonShape(): PolygonShape

public fun CutCornerShape.toPolygonShape(): PolygonShape

public fun AbsoluteCutCornerShape.toPolygonShape(): PolygonShape
```

A regular hexagon from the builder:

```kotlin
@Composable
fun PolygonShapeSample() {
    // A regular hexagon sized to the container's smaller dimension with an exact 16.dp corner
    // rounding resolved against the current density.
    val hexagon = remember {
        PolygonShape {
            polygon(
                numVertices = 6,
                radius = size.minDimension / 2f,
                center = Offset(size.width / 2f, size.height / 2f),
                rounding = CornerRounding.dp(radius = 16.dp),
            )
        }
    }
    Box(Modifier.size(96.dp).clip(hexagon).background(Color(0xFF3F51B5)))
}
```

Unit-square vertices fitted with `transform { scaleToFit() }`:

```kotlin
@Composable
fun UnitSpacePolygonShapeSample() {
    // A kite authored in the unit square [0..1] with per-vertex rounding as fractions of the
    // bounds, scaled and centered into the container via transform { scaleToFit() }.
    val kite = remember {
        val geometry =
            PolygonShapeGeometry(
                vertices =
                    listOf(Offset(0.5f, 0f), Offset(1f, 0.4f), Offset(0.5f, 1f), Offset(0f, 0.4f)),
                perVertexRounding =
                    listOf(
                        CornerRounding.fraction(0.1f),
                        CornerRounding.fraction(0.15f),
                        CornerRounding.fraction(0.05f),
                        CornerRounding.fraction(0.15f),
                    ),
            )
        PolygonShape { geometry }.apply { transform { scaleToFit() } }
    }

    Box(Modifier.size(width = 120.dp, height = 84.dp).clip(kite).background(Color(0xFF673AB7)))
}
```

Rotation followed by fitting:

```kotlin
@Composable
fun TransformedPolygonShapeSample() {
    // A square polygon rotated 45 degrees around its center and scaled into the layout bounds in a
    // single pass so the rotated diamond stays inscribed without clipping.
    val diamond = remember {
        PolygonShape { polygon(numVertices = 4, rounding = CornerRounding.fraction(0.15f)) }
            .apply {
                transform {
                    rotate(degrees = 45f)
                    scaleToFit(contentScale = ContentScale.Fit)
                }
            }
    }
    Box(Modifier.size(96.dp).clip(diamond).background(Color(0xFFE91E63)))
}
```

Morphing with `MorphPolygonShape`:

```kotlin
@Composable
fun MorphPolygonShapeSample() {
    // A badge that morphs between a rounded hexagon and a star as it is toggled. No remember
    // keys are needed: the endpoints are constant and the current progress is read through the
    // lambda each time the outline is resolved.
    var selected by remember { mutableStateOf(false) }
    val progress by animateFloatAsState(if (selected) 1f else 0f)
    val shape = remember {
        MorphPolygonShape(
            start =
                PolygonShape {
                    polygon(numVertices = 6, rounding = CornerRounding.fraction(0.2f))
                },
            end =
                PolygonShape.star(
                    numPoints = 6,
                    innerRadiusRatio = 0.6f,
                    outerRounding = CornerRounding.fraction(0.2f),
                ),
            progress = { progress },
        )
    }
    Box(
        Modifier.size(96.dp).clip(shape).background(Color(0xFF4CAF50)).clickable {
            selected = !selected
        }
    )
}
```

Converting a corner-based shape with `toPolygonShape()`:

```kotlin
@Composable
fun RoundedCornerShapeToPolygonShapeSample() {
    // Converting a corner-based shape to a PolygonShape lets it morph with any other polygon
    // shape; here a rounded rectangle relaxes into a circle.
    var expanded by remember { mutableStateOf(false) }
    val progress by animateFloatAsState(if (expanded) 1f else 0f)
    val shape = remember {
        MorphPolygonShape(
            start = RoundedCornerShape(12.dp).toPolygonShape(),
            end = PolygonShape.circle(),
            progress = { progress },
        )
    }
    Box(
        Modifier.size(96.dp).clip(shape).background(Color(0xFF03A9F4)).clickable {
            expanded = !expanded
        }
    )
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `numVertices` | `Int` | `8` for `circle` | Vertex count, at least 3. |
| `numPoints` | `Int` | — | Number of star tips, at least 2. |
| `innerRadiusRatio` | `Float` | `0.5f` | Inner radius divided by outer radius, in `(0f, 1f)`. |
| `rounding` | `CornerRounding` | `CornerRounding.Unrounded` | Rounding for every vertex (required for the single-argument `rectangle`). |
| `outerRounding` / `innerRounding` | `CornerRounding` | `Unrounded` / `outerRounding` | Rounding for star tips and inner corners. |
| `smoothing` | `Float` | `0f` | `0f` draws a circular arc; larger values (up to `1f`) add flanking Bézier curves. |
| `vertexSpacing` / `startLocation` | `Float` | `0.5f` / `0f` | `pillStar` vertex spacing on the curved ends and outline start offset, in `0f..1f`. |
| `contentScale` / `alignment` | `ContentScale` / `Alignment` | `ContentScale.Fit` / `Alignment.Center` | How `scaleToFit` scales and places the polygon bounds in the layout. |
| `progress` | `() -> Float` | — | `MorphPolygonShape` progress; at or below `0f` resolves to `start`, at or above `1f` to `end`. |

## Notes

- Create corner roundings with `CornerRounding.dp`, `CornerRounding.fraction`, or `CornerRounding.Unrounded`.
- The base of `CornerRounding.fraction` depends on how the polygon is defined: with a radius (`regularPolygon`, `star`, `polygon(numVertices, radius)`) it is `fraction * radius`; with custom `vertices` it is a fraction of the polygon's smaller dimension (`min(width, height)`).
- `transform` mutates the shape in place and replaces any block set earlier. Call `copy()` first to keep a shared base shape unchanged. Operations apply in call order.
- The block given to `transform` runs during outline resolution, so state reads in it update the shape without recomposition.
- `toPolygonShape()` is an approximation: `PolygonShape` and the corner-based shapes use different curve calculations, so do not expect pixel-identical output.
- Do not mutate the `Outline` returned by `createOutline`; it is cached and shared. Create a separate `MorphPolygonShape` for each morphing element.
- These are not the `androidx.graphics.shapes` APIs. `androidx.compose.foundation.shape.CornerRounding` differs from `androidx.graphics.shapes.CornerRounding`, and `MorphPolygonShape(start, end, progress)` is a library function, unlike the custom `MorphPolygonShape` class in [RoundedPolygon / Morph / CornerRounding](./rounded-polygon-morph.md).
- Package: `androidx.compose.foundation.shape`.
- Source: https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-sources.jar (`shape/PolygonShape.kt`, `shape/MorphPolygonShape.kt`, Compose Foundation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-samples-sources.jar (`PolygonShapeSamples.kt`, retrieved 2026-12-23)

## Related

- [Shape](./shape.md)
- [Modifier.clip](./modifier-clip.md)
- [Modifier.border](./modifier-border.md)
- [RoundedPolygon / Morph / CornerRounding](./rounded-polygon-morph.md)
