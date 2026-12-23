# DeferredTargetAnimation

An animation whose target is not known when it is created, typically a size or position resolved in the lookahead pass and animated in the approach pass.

## Signature / Usage

```kotlin
public class DeferredTargetAnimation<T, V : AnimationVector>(
    private val vectorConverter: TwoWayConverter<T, V>
)

// Members of DeferredTargetAnimation<T, V>
public fun updateTarget(
    target: T,
    coroutineScope: CoroutineScope,
    animationSpec: FiniteAnimationSpec<T> = spring(),
): T

public val pendingTarget: T?
    get() = _pendingTarget

public val isIdle: Boolean

public val value: T?
    get() = animatable?.value
```

```kotlin
@Composable
fun DeferredTargetAnimationSample() {
    // Creates a custom modifier that animates the constraints and measures child with the
    // animated constraints. This modifier is built on top of `Modifier.approachLayout` to approach
    // th destination size determined by the lookahead pass. A resize animation will be kicked off
    // whenever the lookahead size changes, to animate children from current size to destination
    // size. Fixed constraints created based on the animation value will be used to measure
    // child, so the child layout gradually changes its animated constraints until the approach
    // completes.
    fun Modifier.animateConstraints(
        sizeAnimation: DeferredTargetAnimation<IntSize, AnimationVector2D>,
        coroutineScope: CoroutineScope,
    ) =
        this.approachLayout(
            isMeasurementApproachInProgress = { lookaheadSize ->
                // Update the target of the size animation.
                sizeAnimation.updateTarget(lookaheadSize, coroutineScope)
                // Return true if the size animation has pending target change or is currently
                // running.
                !sizeAnimation.isIdle
            }
        ) { measurable, _ ->
            // In the measurement approach, the goal is to gradually reach the destination size
            // (i.e. lookahead size). To achieve that, we use an animation to track the current
            // size, and animate to the destination size whenever it changes. Once the animation
            // finishes, the approach is complete.

            // First, update the target of the animation, and read the current animated size.
            val (width, height) = sizeAnimation.updateTarget(lookaheadSize, coroutineScope)
            // Then create fixed size constraints using the animated size
            val animatedConstraints = Constraints.fixed(width, height)
            // Measure child with animated constraints.
            val placeable = measurable.measure(animatedConstraints)
            layout(placeable.width, placeable.height) { placeable.place(0, 0) }
        }

    var fullWidth by remember { mutableStateOf(false) }

    // Creates a size animation with a target unknown at the time of instantiation.
    val sizeAnimation = remember { DeferredTargetAnimation(IntSize.VectorConverter) }
    val coroutineScope = rememberCoroutineScope()
    Row(
        (if (fullWidth) Modifier.fillMaxWidth() else Modifier.width(100.dp))
            .height(200.dp)
            // Use the custom modifier created above to animate the constraints passed
            // to the child, and therefore resize children in an animation.
            .animateConstraints(sizeAnimation, coroutineScope)
            .clickable { fullWidth = !fullWidth }
    ) {
        Box(Modifier.weight(1f).fillMaxHeight().background(Color(0xffff6f69)))
        Box(Modifier.weight(2f).fillMaxHeight().background(Color(0xffffcc5c)))
    }
}
```

Reading `value` in the draw phase:

```kotlin
@Composable
fun DeferredTargetAnimationPresentInDrawSample() {
    // In this sample, we animate the size of a layout using DeferredTargetAnimation,
    // and also draw a circle behind the content whose radius is determined by the
    // current animated size of the layout.
    // Reading sizeAnimation.value in the draw phase allows us to avoid creating
    // another snapshot state to store the size.
    val sizeAnimation = remember { DeferredTargetAnimation(IntSize.VectorConverter) }
    val coroutineScope = rememberCoroutineScope()
    var isExpanded by remember { mutableStateOf(false) }

    Box(Modifier.fillMaxSize().clickable { isExpanded = !isExpanded }) {
        Box(
            Modifier.align(Alignment.Center)
                .approachLayout(
                    isMeasurementApproachInProgress = { lookaheadSize ->
                        sizeAnimation.updateTarget(lookaheadSize, coroutineScope)
                        !sizeAnimation.isIdle
                    }
                ) { measurable, _ ->
                    val (width, height) = sizeAnimation.updateTarget(lookaheadSize, coroutineScope)
                    val animatedConstraints = Constraints.fixed(width, height)
                    val placeable = measurable.measure(animatedConstraints)
                    layout(placeable.width, placeable.height) { placeable.place(0, 0) }
                }
                .drawBehind {
                    // Read the current animated size in the draw phase.
                    // If the animation is not initialized yet, fallback to the draw size.
                    val currentAnimatedSize = sizeAnimation.value?.toSize() ?: size
                    drawCircle(
                        color = Color(0xffff6f69),
                        radius = currentAnimatedSize.minDimension / 2f,
                    )
                }
                .size(if (isExpanded) 200.dp else 100.dp)
        )
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `vectorConverter` | `TwoWayConverter<T, V>` | — | Converts `T` to the animation vector. |
| `target` | `T` | — | Target passed to `updateTarget`; the first call initializes the animation at this value. |
| `coroutineScope` | `CoroutineScope` | — | Scope in which the animation is launched. |
| `animationSpec` | `FiniteAnimationSpec<T>` | `spring()` | Spec used to animate toward a new target. |
| `pendingTarget` | `T?` | `null` | Target from the most recent `updateTarget` call. |
| `value` | `T?` | `null` | Current animated value; `null` until `updateTarget` has been called. Added in 1.13.0. |
| `isIdle` | `Boolean` | — | `true` when the animation reached `pendingTarget` and is not running, or was never set up. |

## Notes

- `updateTarget` returns the current value of the animation.
- The samples need no enclosing `LookaheadScope`: when a layout has an `approachLayout` modifier and no lookahead root above it, `LayoutNode` makes that layout its own lookahead root.
- Package: `androidx.compose.animation.core`.
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-core-android/1.13.1/animation-core-android-1.13.1-sources.jar (`DeferredTargetAnimation.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-core-android/1.13.1/animation-core-android-1.13.1-samples-sources.jar (`AnimatableSamples.kt`, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/ui/ui-android/1.13.1/ui-android-1.13.1-sources.jar (`node/LayoutNode.kt`, Compose UI 1.13.1, retrieved 2026-12-23); lookahead root note only.

## Related

- [LookaheadScope](./lookaheadscope.md)
- [Animatable](./animatable.md)
