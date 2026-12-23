# Modifier.blur

Draws content blurred with the specified radii.

## Signature / Usage

```kotlin
fun Modifier.blur(radius: Dp, edgeTreatment: BlurredEdgeTreatment = BlurredEdgeTreatment.Rectangle): Modifier
fun Modifier.blur(radiusX: Dp, radiusY: Dp, edgeTreatment: BlurredEdgeTreatment = BlurredEdgeTreatment.Rectangle): Modifier
```

```kotlin
Box(
    modifier = Modifier
        .size(150.dp)
        .blur(radius = 16.dp),
)
```

Progressive blur (radius varies across the surface):

```kotlin
public fun Modifier.blur(
    blurRadiusSpec: BlurRadiusSpec,
    edgeTreatment: BlurredEdgeTreatment = BlurredEdgeTreatment.Rectangle,
    alpha: Float = 1f,
): Modifier

public fun Modifier.blur(block: BlurScope.() -> Unit): Modifier

public sealed interface BlurScope : Density {
    public val size: DpSize

    public var blurRadiusSpec: BlurRadiusSpec

    public var edgeTreatment: BlurredEdgeTreatment

    public var alpha: Float
}
```

`BlurRadiusSpec` factories and `BlurStop`:

```kotlin
// BlurRadiusSpec.Companion
public fun uniform(radius: Dp): BlurRadiusSpec

public fun verticalGradient(startRadius: Dp, endRadius: Dp): BlurRadiusSpec

public fun verticalGradient(stops: List<BlurStop>): BlurRadiusSpec

public fun horizontalGradient(startRadius: Dp, endRadius: Dp): BlurRadiusSpec

public fun horizontalGradient(stops: List<BlurStop>): BlurRadiusSpec

public fun linearGradient(
    start: DpOffset,
    end: DpOffset,
    startRadius: Dp,
    endRadius: Dp,
): BlurRadiusSpec

public fun linearGradient(
    start: DpOffset,
    end: DpOffset,
    stops: List<BlurStop>,
): BlurRadiusSpec

public fun radialGradient(
    startRadius: Dp,
    endRadius: Dp,
    center: DpOffset = DpOffset.Unspecified,
    fallOffRadius: Dp = Dp.Unspecified,
): BlurRadiusSpec

public fun radialGradient(
    stops: List<BlurStop>,
    center: DpOffset = DpOffset.Unspecified,
    fallOffRadius: Dp = Dp.Unspecified,
): BlurRadiusSpec

public fun shader(maxRadius: Dp, block: Density.(sizePx: Size) -> Shader): BlurRadiusSpec

public class BlurStop(
    @param:FloatRange(from = 0.0, to = 1.0)
    @get:FloatRange(from = 0.0, to = 1.0)
    public val fraction: Float,
    public val radius: Dp,
)
```

Adapted (not in the official docs): place `blur` before `background`.

```kotlin
@Composable
fun ProgressiveBlurSample() {
    Box(
        Modifier.size(200.dp)
            // Sharp at the top, increasingly blurred toward the bottom.
            .blur(BlurRadiusSpec.verticalGradient(startRadius = 0.dp, endRadius = 24.dp))
            .background(Brush.verticalGradient(listOf(Color.Red, Color.Blue)))
    )
}
```

Animating the radius inside the `blur` block:

Adapted (not in the official docs): place `blur` before `background`.

```kotlin
@Composable
fun AnimatedProgressiveBlurSample() {
    var blurred by remember { mutableStateOf(false) }
    val blurRadius by animateDpAsState(if (blurred) 24.dp else 0.dp, label = "blurRadius")
    Box(
        Modifier.size(200.dp)
            // blurRadius is read inside the draw-time block, so the animation invalidates only the
            // draw phase.
            .blur {
                blurRadiusSpec =
                    BlurRadiusSpec.verticalGradient(startRadius = 0.dp, endRadius = blurRadius)
            }
            .background(Brush.verticalGradient(listOf(Color.Red, Color.Blue)))
            .clickable { blurred = !blurred }
    )
}
```

Multiple stops:

Adapted (not in the official docs): place `blur` before `background`.

```kotlin
@Composable
fun MultiStopProgressiveBlurSample() {
    Box(
        Modifier.size(200.dp)
            .blur {
                blurRadiusSpec =
                    BlurRadiusSpec.verticalGradient(
                        listOf(
                            BlurStop(fraction = 0f, radius = 0.dp),
                            BlurStop(fraction = 0.5f, radius = 4.dp),
                            BlurStop(fraction = 1f, radius = 24.dp),
                        )
                    )
            }
            .background(Brush.verticalGradient(listOf(Color.Red, Color.Blue)))
    )
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `radius` | `Dp` | — | Uniform blur radius applied on both axes. |
| `radiusX` / `radiusY` | `Dp` | — | Independent horizontal/vertical blur radii (two-arg overload). |
| `edgeTreatment` | `BlurredEdgeTreatment` | `BlurredEdgeTreatment.Rectangle` | `Rectangle` clips the blur to the layer's rectangular bounds; `Unbounded` samples transparent black outside bounds without clipping. |
| `blurRadiusSpec` | `BlurRadiusSpec` | `BlurRadiusSpec.uniform(0.dp)` in `BlurScope` | Radius configuration across the surface. |
| `alpha` | `Float` | `1f` | Opacity of the blurred content, `0f..1f`. |
| `stops` | `List<BlurStop>` | — | 2 to 16 stops, each with a `fraction` (`0f..1f`) and a `radius`; accepted in any order. |
| `center` / `fallOffRadius` | `DpOffset` / `Dp` | `DpOffset.Unspecified` / `Dp.Unspecified` | Radial gradient geometry; unspecified means the surface center and half the smaller dimension. |

## Notes

- Only supported on Android 12 (API 31) and above; on lower API levels the modifier has no visible effect.
- `BlurredEdgeTreatment` is a value class wrapping an optional `Shape` used for the clip bound.
- Progressive blur (the `blurRadiusSpec` and block overloads) was added in Compose UI 1.13.0. A uniform radius renders on API 31 and above; gradient and shader radii require API 33 and above. Below these versions the modifier is ignored.
- Adapted: the official samples put `background` before `blur`. `blur` renders only what comes after it in the modifier chain into its layer, so that order leaves the background sharp and blurs an empty `Box`.
- When the block assigns `blurRadiusSpec` several times, the last assignment wins. The block can read animated state without recomposition.
- Gradient geometry is in `Dp` against the layer's size; the `shader` mask is evaluated in layer pixels and its alpha (`0..1`) scales `maxRadius`. Spatially-varying radii are capped at 150px; uniform radii are not.
- Packages: `androidx.compose.ui.draw` (`blur`, `BlurScope`, `BlurredEdgeTreatment`) and `androidx.compose.ui.graphics.blur` (`BlurRadiusSpec`, `BlurStop`).
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-android/1.13.1/ui-android-1.13.1-sources.jar (`draw/Blur.kt`, Compose UI 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-graphics-android/1.13.1/ui-graphics-android-1.13.1-sources.jar (`blur/ProgressiveBlur.kt`, Compose UI 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-android/1.13.1/ui-android-1.13.1-samples-sources.jar (`ProgressiveBlurSamples.kt`, retrieved 2026-12-23)

## Related

- [Modifier.graphicsLayer](./modifier-graphics-layer.md)
- [RenderEffect](./render-effect.md)
