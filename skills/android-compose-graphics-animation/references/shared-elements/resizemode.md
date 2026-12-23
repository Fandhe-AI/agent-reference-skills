# ResizeMode / scaleToBounds

Controls how the child of a `Modifier.sharedBounds()` element is resized as its bounds animate between the initial and target rectangles.

## Signature / Usage

```kotlin
sealed interface ResizeMode {
    companion object {
        val RemeasureToBounds: ResizeMode
        fun scaleToBounds(
            contentScale: ContentScale = ContentScale.FillWidth,
            alignment: Alignment = Alignment.Center,
        ): ResizeMode
    }
}
```

```kotlin
Text(
    "Cupcake",
    fontSize = 28.sp,
    modifier = Modifier
        .wrapContentWidth()
        .sharedBounds(
            rememberSharedContentState(key = "title"),
            animatedVisibilityScope = animatedVisibilityScope,
            resizeMode = SharedTransitionScope.ResizeMode.scaleToBounds()
        )
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `contentScale` | `ContentScale` | `ContentScale.FillWidth` | (`scaleToBounds` only) How the stable-size layout is scaled to fit the animated bounds. |
| `alignment` | `Alignment` | `Alignment.Center` | (`scaleToBounds` only) Alignment of the scaled content within the bounds. |

## Notes

- Stable since Compose Animation 1.10.0; no opt-in is required. Versions before 1.10.0 require `@OptIn(ExperimentalSharedTransitionApi::class)`.
- In 1.9.0, `scaleToBounds()` is named `ScaleToBounds()`.
- `scaleToBounds()` (the default for `sharedBounds()`) measures the child once with the target constraints, then visually scales that stable layout to fit the animated bounds — no relayout occurs during the transform, which avoids text reflow. Recommended for `Text`.
- `RemeasureToBounds` re-measures and re-lays-out the child on every frame using animated fixed constraints derived from the target size. Recommended when content has differing aspect ratios and fluid continuity is desired.
- If `Modifier.requiredSize()` is applied after the shared element modifier, no relayout occurs even with `scaleToBounds()`.
- Package: `androidx.compose.animation` (nested in `SharedTransitionScope.ResizeMode`).
- Source: https://developer.android.com/jetpack/androidx/releases/compose-animation#1.10.0 (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://developer.android.com/develop/ui/compose/animation/shared-elements (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.9.0/animation-android-1.9.0-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.9.0, retrieved 2026-12-23)

## Related

- [Modifier.sharedBounds](./sharedbounds.md)
- [rememberSharedContentState](./remembersharedcontentstate.md)
