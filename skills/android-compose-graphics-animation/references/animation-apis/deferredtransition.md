# DeferredTransitionState / DeferredAnimatedContent / DeferredAnimatedVisibility

Splits a state change into a manually controlled deferred phase (for example a predictive back gesture) and the automatic transition that follows it. Stable since Compose Animation 1.13.0; no opt-in required.

## Signature / Usage

```kotlin
public class DeferredTransitionState<S>(initialState: S) : TransitionState<S>()

// Members of DeferredTransitionState<S>
public var pendingTargetState: S? by mutableStateOf(null)
    internal set

public fun defer(targetState: S)

public fun animateTo(targetState: S)

public class DeferredTransition<S>
internal constructor(transitionState: DeferredTransitionState<S>, label: String? = null) :
    Transition<S>(transitionState, null, label)

@Composable
public fun <T> rememberDeferredTransition(
    transitionState: DeferredTransitionState<T>,
    label: String? = null,
): DeferredTransition<T>
```

```kotlin
@Composable
public fun <S> DeferredTransition<S>.DeferredAnimatedContent(
    modifier: Modifier = Modifier,
    transitionSpec: AnimatedContentTransitionScope<S>.() -> ContentTransform = {
        AnimatedContentDefaults.ContentTransform
    },
    contentAlignment: Alignment = Alignment.TopStart,
    contentKey: (targetState: S) -> Any? = { it },
    mutableTransformSpec: AnimatedContentTransitionScope<S>.() -> MutableContentTransform? = {
        null
    },
    content: @Composable() AnimatedContentScope.(targetState: S) -> Unit,
)

@Composable
public fun <T> DeferredTransition<T>.DeferredAnimatedVisibility(
    visible: (T) -> Boolean,
    modifier: Modifier = Modifier,
    enter: EnterTransition = fadeIn() + expandIn(),
    exit: ExitTransition = shrinkOut() + fadeOut(),
    mutableTransform: MutableTransform? = null,
    content: @Composable() AnimatedVisibilityScope.() -> Unit,
)

public class MutableTransform(
    internal var veilMatchParentSize: Boolean = false,
    internal var offsetVelocityProvider: (() -> Offset)? = null,
    internal var block: (TransformScope.(fullSize: IntSize) -> Unit)? = null,
)

// Member of MutableTransform
public fun update(block: TransformScope.(fullSize: IntSize) -> Unit)

public interface TransformScope {

    public var alpha: Float

    public var scale: Float

    public var transformOrigin: TransformOrigin

    public var offset: IntOffset

    public var veil: Color
}

public inline fun MutableContentTransform(
    initialVeilMatchParentSize: Boolean = false,
    targetVeilMatchParentSize: Boolean = false,
    noinline initialOffsetVelocityProvider: (() -> Offset)? = null,
    noinline targetOffsetVelocityProvider: (() -> Offset)? = null,
    block: MutableContentTransform.() -> Unit = {},
): MutableContentTransform

// Members of MutableContentTransform
public fun initialContentTransform(block: TransformScope.(fullSize: IntSize) -> Unit)

public fun targetContentTransform(block: TransformScope.(fullSize: IntSize) -> Unit)
```

`defer` / `animateTo` driving a transition:

```kotlin
@Composable
fun DeferredTransitionSample() {
    var targetState by remember { mutableStateOf("Initial") }
    var isDeferred by remember { mutableStateOf(false) }

    // Create a DeferredTransitionState
    val transitionState = remember { DeferredTransitionState(targetState) }

    // Use LaunchedEffect to handle defer/animateTo logic based on some external signal
    // (e.g. gesture progress, predictive back events, etc).
    LaunchedEffect(targetState, isDeferred) {
        if (isDeferred) {
            // Enter deferred phase: targetState is updated as a pendingTargetState
            // but animations don't start yet.
            transitionState.defer(targetState)
        } else {
            // Start automatic transition: pendingTargetState is cleared and targetState is updated
            // to trigger animations.
            transitionState.animateTo(targetState)
        }
    }

    val transition = rememberDeferredTransition(transitionState)
    // Create animations as usual
    val alpha by transition.animateFloat { state -> if (state == "Initial") 0f else 1f }

    Box(Modifier.graphicsLayer { this.alpha = alpha }) {
        // Content
    }
}
```

`DeferredAnimatedContent` with `MutableContentTransform`:

```kotlin
@Composable
fun DeferredAnimatedContentSample() {
    // In a real app, these states would be driven by a gesture handler like PredictiveBackHandler
    val targetScreen by remember { mutableIntStateOf(0) }
    val isBackGestureInProgress by remember { mutableStateOf(false) }
    val swipeOffset by remember { mutableStateOf(IntOffset.Zero) }

    val transitionState = remember { DeferredTransitionState(targetScreen) }
    val transition = rememberDeferredTransition(transitionState)
    LaunchedEffect(isBackGestureInProgress, targetScreen) {
        if (isBackGestureInProgress) {
            transitionState.defer(targetScreen)
        } else {
            transitionState.animateTo(targetScreen)
        }
    }

    transition.DeferredAnimatedContent(
        transitionSpec = { slideInHorizontally { it } togetherWith slideOutHorizontally { -it } },
        mutableTransformSpec = {
            MutableContentTransform {
                if (isBackGestureInProgress && targetScreen < transitionState.targetState) {
                    // Shift the entering and exiting screens based on swipe offset
                    targetContentTransform { offset = swipeOffset }
                    initialContentTransform {
                        offset = swipeOffset.copy(swipeOffset.x / 2, swipeOffset.y / 2)
                    }
                }
            }
        },
    ) { screen ->
        Box(Modifier.size(200.dp).background(if (screen % 2 == 0) Color.Blue else Color.Green)) {
            Text("Screen $screen")
        }
    }
}
```

`DeferredAnimatedVisibility` with `MutableTransform`:

```kotlin
@Composable
fun DeferredAnimatedVisibilitySample() {
    // In a real app, these states would be driven by a gesture handler like PredictiveBackHandler
    var visible by remember { mutableStateOf(true) }
    var isBackGestureInProgress by remember { mutableStateOf(false) }
    var swipeOffset by remember { mutableStateOf(IntOffset.Zero) }

    val transitionState = remember { DeferredTransitionState(visible) }
    val transition = rememberDeferredTransition(transitionState)
    LaunchedEffect(isBackGestureInProgress, visible) {
        if (isBackGestureInProgress) {
            transitionState.defer(visible)
        } else {
            transitionState.animateTo(visible)
        }
    }

    transition.DeferredAnimatedVisibility(
        visible = { it },
        mutableTransform =
            MutableTransform { fullSize ->
                if (isBackGestureInProgress) {
                    val progressX = (swipeOffset.x.toFloat() / fullSize.width).coerceIn(0f, 1f)
                    // Shrink the content down to 80% as the user swipes
                    scale = 1f - (progressX * 0.2f)
                    // Slide the content along the swipe
                    offset = swipeOffset
                }
            },
    ) {
        Box(Modifier.size(200.dp).background(Color.Red))
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `transitionState` | `DeferredTransitionState<T>` | — | State that drives the transition; `defer` starts the deferred phase and `animateTo` ends it. |
| `pendingTargetState` | `S?` | `null` | Target waiting for the automatic phase; `null` outside the deferred phase. |
| `mutableTransformSpec` | `AnimatedContentTransitionScope<S>.() -> MutableContentTransform?` | `{ null }` | Manual transforms for entering and exiting content during the deferred phase. |
| `mutableTransform` | `MutableTransform?` | `null` | Manual transform for `DeferredAnimatedVisibility` during the deferred phase. |
| `veilMatchParentSize` | `Boolean` | `false` | Whether the veil matches the parent size. |
| `offsetVelocityProvider` | `(() -> Offset)?` | `null` | Offset velocity (px/s) handed to the automatic transition; computed from `TransformScope.offset` changes when `null`. |

## Notes

- The default `transitionSpec` (`AnimatedContentDefaults.ContentTransform`, internal) is `fadeIn(tween(220, delayMillis = 90)) + scaleIn(initialScale = 0.92f, animationSpec = tween(220, delayMillis = 90))` together with `fadeOut(tween(90))`.
- While deferred, `targetState` is unchanged: entering content stays in `EnterExitState.PreEnter` and exiting content stays in `EnterExitState.Visible`. Properties that are not set in the transform keep the transition's initial values.
- Handoff to the automatic transition: for exiting content, a "sustain unless specified" policy applies. A property with an exit transition (e.g. `fadeOut`) animates to that transition's target; a property without one keeps its last manual value until the whole transition completes.
- `animateTo` accepts a state other than `pendingTargetState`. Calling `defer` with the current `targetState` clears `pendingTargetState`.
- `TransformScope` values do not animate by themselves; update them continuously, for example from gesture progress.
- `mutableTransformSpec` / `mutableTransform` take effect only on a transition created with `rememberDeferredTransition`.
- Changes from 1.12: the experimental opt-in annotation `ExperimentalDeferredTransitionApi` was removed, and the `rememberTransition` overload that accepted a `DeferredTransitionState` was renamed to `rememberDeferredTransition`.
- For shared elements inside the deferred container, see `permitTransformDuringDeferredTransition` in [rememberSharedContentState](../shared-elements/remembersharedcontentstate.md).
- Packages: `androidx.compose.animation.core` (`DeferredTransitionState`, `DeferredTransition`, `rememberDeferredTransition`) and `androidx.compose.animation` (the rest).
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-core-android/1.13.1/animation-core-android-1.13.1-sources.jar (`Transition.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`AnimatedContent.kt`, `AnimatedVisibility.kt`, `DeferredEnterExitTransition.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-core-android/1.13.1/animation-core-android-1.13.1-samples-sources.jar (`TransitionSamples.kt`, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-samples-sources.jar (`AnimatedContentSamples.kt`, `AnimatedVisibilitySamples.kt`, retrieved 2026-12-23)
- Source: https://developer.android.com/jetpack/androidx/releases/compose-animation (1.13.0 release notes, retrieved 2026-12-23)

## Related

- [Transition](./transition.md)
- [AnimatedContent](./animatedcontent.md)
- [AnimatedVisibility](./animatedvisibility.md)
- [EnterTransition / ExitTransition](./enterexittransition.md)
