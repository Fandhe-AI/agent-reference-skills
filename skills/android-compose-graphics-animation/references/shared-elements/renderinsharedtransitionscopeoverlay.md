# Modifier.renderInSharedTransitionScopeOverlay

Renders a composable in the shared transition overlay (above the rest of the UI) for the duration of a transition, independent of any `sharedElement`/`sharedBounds` matching. Useful for keeping persistent UI, like a bottom bar or FAB, visually on top while other elements transform underneath.

## Signature / Usage

```kotlin
fun Modifier.renderInSharedTransitionScopeOverlay(
    zIndexInOverlay: Float = 0f,
    renderInOverlay: () -> Boolean = { isTransitionActive },
): Modifier
```

```kotlin
JetsnackBottomBar(
    modifier = Modifier
        .renderInSharedTransitionScopeOverlay(zIndexInOverlay = 1f)
        .animateEnterExit(
            enter = fadeIn() + slideInVertically { it },
            exit = fadeOut() + slideOutVertically { it }
        )
)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `zIndexInOverlay` | `Float` | `0f` | Layering order relative to other content rendered in the overlay (including shared elements). |
| `renderInOverlay` | `() -> Boolean` | `{ isTransitionActive }` | Predicate controlling whether the element is currently rendered in the overlay. |

## Notes

- Stable since Compose Animation 1.10.0; no opt-in is required. Versions before 1.10.0 require `@OptIn(ExperimentalSharedTransitionApi::class)`.
- In 1.9.0, the parameters are `(renderInOverlay, zIndexInOverlay, clipInOverlayDuringTransition)`, so the order differs from the signature above.
- Must be called on a `SharedTransitionScope` receiver (i.e. within `SharedTransitionLayout` content or `with(sharedTransitionScope) { ... }`).
- Combine with `Modifier.animateEnterExit()` to animate the element's own enter/exit while it stays above transforming shared elements.
- Package: `androidx.compose.animation` (member of `SharedTransitionScope`).
- Source: https://developer.android.com/jetpack/androidx/releases/compose-animation#1.10.0 (retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.13.1/animation-android-1.13.1-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.13.1, retrieved 2026-12-23)
- Source: https://dl.google.com/android/maven2/androidx/compose/animation/animation-android/1.9.0/animation-android-1.9.0-sources.jar (`SharedTransitionScope.kt`, Compose Animation 1.9.0, retrieved 2026-12-23)

## Related

- [SharedTransitionScope](./sharedtransitionscope.md)
- [OverlayClip](./overlayclip.md)
- [Modifier.sharedElement](./sharedelement.md)
