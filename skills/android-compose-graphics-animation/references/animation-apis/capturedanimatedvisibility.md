# CapturedAnimatedVisibility

Like `AnimatedVisibility`, but removes the child composition immediately when hidden and animates the exit on the last captured frame. Added in Compose Animation 1.13.0.

## Signature / Usage

```kotlin
@Composable
public fun CapturedAnimatedVisibility(
    visible: Boolean,
    modifier: Modifier = Modifier,
    enter: EnterTransition = fadeIn() + expandIn(),
    exit: ExitTransition = shrinkOut() + fadeOut(),
    label: String = "CapturedAnimatedVisibility",
    content: @Composable () -> Unit,
)

@Composable
public fun CapturedAnimatedVisibility(
    visibleState: MutableTransitionState<Boolean>,
    modifier: Modifier = Modifier,
    enter: EnterTransition = fadeIn() + expandIn(),
    exit: ExitTransition = shrinkOut() + fadeOut(),
    label: String = "CapturedAnimatedVisibility",
    content: @Composable () -> Unit,
)
```

```kotlin
@Composable
fun CapturedAnimatedVisibilitySample() {
    var visible by remember { mutableStateOf(true) }
    Column {
        Button(onClick = { visible = !visible }) { Text(if (visible) "Hide" else "Show") }
        Spacer(Modifier.height(16.dp))
        CapturedAnimatedVisibility(
            visible = visible,
            enter = fadeIn() + expandVertically(),
            exit = fadeOut() + shrinkVertically(),
        ) {
            // Child composition is removed immediately when visible becomes false
            Box(Modifier.size(100.dp).background(Color.Blue, shape = RoundedCornerShape(8.dp)))
        }
    }
}
```

With a `MutableTransitionState`:

Adapted (not in the official docs): set the initial `targetState` inside `remember`.

```kotlin
@Composable
fun CapturedAnimatedVisibilityMutableTransitionStateSample() {
    // MutableTransitionState allows observing the animation status (currentState, targetState, and
    // isIdle) as well as setting an initial currentState = false and targetState = true to animate
    // in immediately upon entering composition.
    val visibleState = remember { MutableTransitionState(false).apply { targetState = true } }

    Column {
        Button(onClick = { visibleState.targetState = !visibleState.targetState }) {
            Text(if (visibleState.targetState) "Hide" else "Show")
        }
        Spacer(Modifier.height(8.dp))
        // Observe the current animation status directly via visibleState properties
        Text(
            "State: current=${visibleState.currentState}, " +
                "target=${visibleState.targetState}, " +
                "isIdle=${visibleState.isIdle}"
        )
        Spacer(Modifier.height(16.dp))
        CapturedAnimatedVisibility(
            visibleState = visibleState,
            enter = fadeIn() + expandVertically(),
            exit = fadeOut() + shrinkVertically(),
        ) {
            // Content animates IN from false -> true upon initial composition.
            // When targetState becomes false, child composition is removed immediately
            // while the last captured graphics layer frame animates OUT.
            Box(Modifier.size(100.dp).background(Color.Red, shape = RoundedCornerShape(8.dp)))
        }
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `visible` | `Boolean` | — | Whether the content is visible. |
| `visibleState` | `MutableTransitionState<Boolean>` | — | Controls visibility and exposes the animation state. |
| `modifier` | `Modifier` | `Modifier` | Modifier for the layout. |
| `enter` | `EnterTransition` | `fadeIn() + expandIn()` | Appearing animation. |
| `exit` | `ExitTransition` | `shrinkOut() + fadeOut()` | Applied to the last captured frame when disappearing. |
| `label` | `String` | `"CapturedAnimatedVisibility"` | Label shown in Animation Preview. |
| `content` | `@Composable () -> Unit` | — | Content to show or hide. |

## Notes

- When `visible` becomes `false`, the child composition is disposed at once, so the caller does not need to keep the content's data during the exit.
- The exiting frame is a captured graphics layer: it does not respond to gestures, and internal animations do not continue. `AnimatedVisibility` keeps its content live until the exit finishes.
- The content lambda has no `AnimatedVisibilityScope`, so `Modifier.animateEnterExit` and `transition` are not available.
- Adapted: the official sample calls `.apply { targetState = true }` outside `remember`. The function reads `visibleState.targetState`, so pressing "Hide" recomposes it and the assignment sets the target back to `true`.
- Package: `androidx.compose.animation`.
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`CapturedAnimatedVisibility.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-samples-sources.jar (`AnimatedVisibilitySamples.kt`, retrieved 2026-12-23)

## Related

- [AnimatedVisibility](./animatedvisibility.md)
- [EnterTransition / ExitTransition](./enterexittransition.md)
