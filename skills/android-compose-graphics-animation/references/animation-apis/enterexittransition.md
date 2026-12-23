# EnterTransition / ExitTransition

Composable building blocks used by `AnimatedVisibility` and `AnimatedContent` to describe how content appears (`EnterTransition`) or disappears (`ExitTransition`). Combine multiple with `+`.

## Signature / Usage

```kotlin
fun fadeIn(
    animationSpec: FiniteAnimationSpec<Float> = spring(stiffness = Spring.StiffnessMediumLow),
    initialAlpha: Float = 0f,
): EnterTransition

fun fadeOut(
    animationSpec: FiniteAnimationSpec<Float> = spring(stiffness = Spring.StiffnessMediumLow),
    targetAlpha: Float = 0f,
): ExitTransition

fun slideInHorizontally(
    animationSpec: FiniteAnimationSpec<IntOffset> = spring(stiffness = Spring.StiffnessMediumLow, visibilityThreshold = IntOffset.VisibilityThreshold),
    initialOffsetX: (fullWidth: Int) -> Int = { -it / 2 },
): EnterTransition

fun slideInVertically(
    animationSpec: FiniteAnimationSpec<IntOffset> = spring(stiffness = Spring.StiffnessMediumLow, visibilityThreshold = IntOffset.VisibilityThreshold),
    initialOffsetY: (fullHeight: Int) -> Int = { -it / 2 },
): EnterTransition

fun scaleIn(
    animationSpec: FiniteAnimationSpec<Float> = spring(stiffness = Spring.StiffnessMediumLow, visibilityThreshold = 0.002f),
    initialScale: Float = 0f,
    transformOrigin: TransformOrigin = TransformOrigin.Center,
): EnterTransition

fun expandIn(
    animationSpec: FiniteAnimationSpec<IntSize> = spring(stiffness = Spring.StiffnessMediumLow, visibilityThreshold = IntSize.VisibilityThreshold),
    expandFrom: Alignment = Alignment.BottomEnd,
    clip: Boolean = true,
    initialSize: (fullSize: IntSize) -> IntSize = { IntSize(0, 0) },
): EnterTransition

fun expandVertically(
    animationSpec: FiniteAnimationSpec<IntSize> = spring(stiffness = Spring.StiffnessMediumLow, visibilityThreshold = IntSize.VisibilityThreshold),
    expandFrom: Alignment.Vertical = Alignment.Bottom,
    clip: Boolean = true,
    initialHeight: (fullHeight: Int) -> Int = { 0 },
): EnterTransition

// slideOut / slideOutHorizontally / slideOutVertically / scaleOut / shrinkOut /
// shrinkHorizontally / shrinkVertically / expandHorizontally are the ExitTransition
// (or EnterTransition, for expandHorizontally) counterparts with matching parameter shapes.

sealed class EnterTransition {
    operator fun plus(enter: EnterTransition): EnterTransition
    companion object { val None: EnterTransition }
}

sealed class ExitTransition {
    operator fun plus(exit: ExitTransition): ExitTransition
    companion object { val None: ExitTransition }
}
```

```kotlin
AnimatedVisibility(
    visible = visible,
    enter = slideInVertically { -40 } + expandVertically(expandFrom = Alignment.Top) + fadeIn(initialAlpha = 0.3f),
    exit = slideOutVertically() + shrinkVertically() + fadeOut(),
) {
    Text("Hello")
}
```

Veil (color overlay) transitions and the read-only configuration of a combined transition:

```kotlin
public fun unveilIn(
    animationSpec: FiniteAnimationSpec<Color> = spring(stiffness = Spring.StiffnessMediumLow),
    initialColor: Color = Color.Black.copy(alpha = 0.5f),
    matchParentSize: Boolean = false,
): EnterTransition

public fun veilOut(
    animationSpec: FiniteAnimationSpec<Color> = spring(stiffness = Spring.StiffnessMediumLow),
    targetColor: Color = Color.Black.copy(alpha = 0.5f),
    matchParentSize: Boolean = false,
): ExitTransition

// Member of EnterTransition and ExitTransition
public abstract val config: EnterExitTransitionConfig

public class FadeConfig
internal constructor(
    public val alpha: Float,
    public val animationSpec: FiniteAnimationSpec<Float>,
)

public class SlideConfig
internal constructor(
    public val slideOffset: (fullSize: IntSize) -> IntOffset,
    public val animationSpec: FiniteAnimationSpec<IntOffset>,
)

public class ChangeSizeConfig
internal constructor(
    public val alignment: Alignment,
    public val size: (fullSize: IntSize) -> IntSize = { IntSize(0, 0) },
    public val animationSpec: FiniteAnimationSpec<IntSize>,
    @get:Suppress("GetterSetterNames") public val clip: Boolean = true,
)

public class ScaleConfig
internal constructor(
    public val scale: Float,
    public val transformOrigin: TransformOrigin,
    public val animationSpec: FiniteAnimationSpec<Float>,
)

public class VeilConfig
internal constructor(
    public val initialColor: Color,
    public val targetColor: Color,
    public val animationSpec: FiniteAnimationSpec<Color>,
    @get:Suppress("GetterSetterNames") public val matchParentSize: Boolean,
)

public class EnterExitTransitionConfig
internal constructor(
    public val fade: FadeConfig? = null,
    public val slide: SlideConfig? = null,
    public val changeSize: ChangeSizeConfig? = null,
    public val scale: ScaleConfig? = null,
    @get:Suppress("GetterSetterNames") public val veil: VeilConfig? = null,
    internal val hold: Boolean = false,
    internal val effectsMap: Map<TransitionEffectKey<*>, TransitionEffect> = emptyMap(),
)
```

```kotlin
@Composable
fun AnimatedVisibilityVeil() {
    var visible by remember { mutableStateOf(true) }
    Column(modifier = Modifier.background(Color.White)) {
        Button(onClick = { visible = !visible }) { Text("Toggle") }
        AnimatedVisibility(
            visible = visible,
            enter = unveilIn(initialColor = Color.White),
            exit = veilOut(targetColor = Color.White),
        ) {
            Box(Modifier.fillMaxSize().padding(30.dp).background(Color.Blue)) { Text("Content") }
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `animationSpec` | `FiniteAnimationSpec<Float \| IntOffset \| IntSize>` | `spring(stiffness = Spring.StiffnessMediumLow, ...)` | Spec controlling the property's animation. |
| `initialAlpha` / `targetAlpha` | `Float` | `0f` | Starting/ending opacity for `fadeIn` / `fadeOut`. |
| `initialOffsetX` / `initialOffsetY` / `targetOffsetX` / `targetOffsetY` | `(Int) -> Int` | `{ -it / 2 }` | Computes the slide offset from the full width/height. |
| `expandFrom` / `shrinkTowards` | `Alignment` / `Alignment.Horizontal` / `Alignment.Vertical` | `Alignment.BottomEnd` / `Alignment.End` / `Alignment.Bottom` | Anchor point content expands from or shrinks towards. |
| `clip` | `Boolean` | `true` | Whether to clip content to the animated bounds. |
| `initialScale` / `targetScale` | `Float` | `0f` | Starting/ending scale for `scaleIn` / `scaleOut`. |
| `transformOrigin` | `TransformOrigin` | `TransformOrigin.Center` | Pivot point for the scale animation. |
| `initialColor` / `targetColor` | `Color` | `Color.Black.copy(alpha = 0.5f)` | Scrim color at the start of `unveilIn` / end of `veilOut`. |
| `matchParentSize` | `Boolean` | `false` | Whether the veil matches the parent size instead of being transformed with the content. |
| `animationSpec` (veil) | `FiniteAnimationSpec<Color>` | `spring(stiffness = Spring.StiffnessMediumLow)` | Spec for the veil color. |

## Notes

- `+` combines multiple `EnterTransition`s (or `ExitTransition`s) so they all run together.
- `slideIntoContainer` / `slideOutOfContainer` are container-size-aware variants available only inside `AnimatedContentTransitionScope` — see [AnimatedContent](./animatedcontent.md).
- Default values in the first block are written expanded. The `scaleIn` / `scaleOut` default is the private `DefaultScaleSpring`, `spring(stiffness = Spring.StiffnessMediumLow, visibilityThreshold = 0.002f)`.
- `unveilIn` / `veilOut` are stable since 1.13.0; no opt-in required. The veil may be clipped if a clip modifier is used on the same layout, even with `matchParentSize = true`.
- `config` and the `*Config` classes are public since 1.13.0, for inspecting a transition. Their constructors are `internal`; a property is `null` when that effect is not part of the transition.
- Package: `androidx.compose.animation`.
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`EnterExitTransition.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-samples-sources.jar (`AnimatedVisibilitySamples.kt`, retrieved 2026-12-23)

## Related

- [AnimatedVisibility](./animatedvisibility.md)
- [AnimatedContent](./animatedcontent.md)
- [DeferredTransitionState](./deferredtransition.md)
