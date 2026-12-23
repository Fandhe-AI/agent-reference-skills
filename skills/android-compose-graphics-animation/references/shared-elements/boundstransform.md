# BoundsTransform

Customizes the `AnimationSpec<Rect>` used to animate a shared element's/bounds' position and size between its initial and target `Rect`.

## Signature / Usage

```kotlin
fun interface BoundsTransform {
    fun createAnimationSpec(initialBounds: Rect, targetBounds: Rect): FiniteAnimationSpec<Rect>
}

object SharedTransitionDefaults {
    val BoundsTransform: BoundsTransform
}
```

```kotlin
val textBoundsTransform = BoundsTransform { initialBounds, targetBounds ->
    keyframes {
        durationMillis = boundsAnimationDurationMillis
        initialBounds at 0 using ArcMode.ArcBelow using FastOutSlowInEasing
        targetBounds at boundsAnimationDurationMillis
    }
}

Text(
    "Cupcake", fontSize = 28.sp,
    modifier = Modifier.sharedBounds(
        rememberSharedContentState(key = "title"),
        animatedVisibilityScope = animatedVisibilityScope,
        boundsTransform = textBoundsTransform
    )
)
```

## Notes

- Stable since Compose Animation 1.10.0; no opt-in is required. Versions before 1.10.0 require `@OptIn(ExperimentalSharedTransitionApi::class)`.
- In 1.9.0, the `BoundsTransform` method is `transform(initialBounds, targetBounds)` instead of `createAnimationSpec`, and `SharedTransitionDefaults` does not exist.
- Passed to `Modifier.sharedElement()`, `Modifier.sharedBounds()`, and `Modifier.sharedElementWithCallerManagedVisibility()` via the `boundsTransform` parameter.
- Any `FiniteAnimationSpec<Rect>` can be returned, including `tween`, `spring`, or `keyframes` for arc-motion style paths.
- Default is `SharedTransitionDefaults.BoundsTransform`.
- Package: `androidx.compose.animation`.
- Source: https://developer.android.com/jetpack/androidx/releases/compose-animation#1.10.0 (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.9.0/animation-android-1.9.0-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.9.0, retrieved 2026-12-23)

## Related

- [Modifier.sharedElement](./sharedelement.md)
- [Modifier.sharedBounds](./sharedbounds.md)
- [AnimationSpec](../animation-spec/animationspec.md)
- [keyframes](../animation-spec/keyframes.md)
