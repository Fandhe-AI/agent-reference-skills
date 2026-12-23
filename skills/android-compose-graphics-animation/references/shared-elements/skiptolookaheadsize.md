# Modifier.skipToLookaheadSize

Reports the final (lookahead) size of a composable immediately, instead of the size at the current point in the animation. Used to prevent text reflow or layout jumps of ancestors while a shared element transition is in progress.

## Signature / Usage

```kotlin
fun Modifier.skipToLookaheadSize(enabled: () -> Boolean = { isTransitionActive }): Modifier
fun Modifier.skipToLookaheadPosition(enabled: () -> Boolean = { isTransitionActive }): Modifier
```

```kotlin
Text(
    text = title,
    modifier = Modifier.skipToLookaheadSize()
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `enabled` | `() -> Boolean` | `{ isTransitionActive }` | Whether the modifier is active; when disabled, normal (animated) sizing/position is used. |

## Notes

- Stable since Compose Animation 1.10.0; no opt-in is required. Versions before 1.10.0 require `@OptIn(ExperimentalSharedTransitionApi::class)`.
- `skipToLookaheadPosition` and the `enabled` parameter of `skipToLookaheadSize` were added in 1.10.0.
- Must be called on a `SharedTransitionScope` receiver.
- This is an exception to normal modifier-ordering guidance: it affects how the element reports size to its parent for layout purposes, independent of chain order relative to other size modifiers.
- Primarily used to keep sibling text/layout from reflowing while an ancestor's bounds are still animating.
- `skipToLookaheadPosition` is the position-only counterpart, reporting the final layout position immediately.
- Package: `androidx.compose.animation` (member of `SharedTransitionScope`).
- Source: https://developer.android.com/jetpack/androidx/releases/compose-animation#1.10.0 (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)

## Related

- [SharedTransitionScope](./sharedtransitionscope.md)
- [Modifier.sharedBounds](./sharedbounds.md)
