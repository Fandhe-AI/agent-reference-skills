# LazyLayoutCacheWindow

Represents an out-of-viewport area of a Lazy Layout where items are cached. Items are prepared in the cache window in advance to improve scroll performance.

## Signature / Usage

```kotlin
@Stable
public interface LazyLayoutCacheWindow {
    public val isNonScrollCachingEnabled: Boolean
        get() = true
    public fun Density.calculateAheadWindow(viewport: Int): Int = 0
    public fun Density.calculateBehindWindow(viewport: Int): Int = 0
}

// Dp based
public fun LazyLayoutCacheWindow(
    ahead: Dp = 0.dp,
    behind: Dp = 0.dp,
    isNonScrollCachingEnabled: Boolean = true,
): LazyLayoutCacheWindow

// Viewport-fraction based
public fun LazyLayoutCacheWindow(
    @FloatRange(from = 0.0) aheadFraction: Float = 0.0f,
    @FloatRange(from = 0.0) behindFraction: Float = 0.0f,
    isNonScrollCachingEnabled: Boolean = true,
): LazyLayoutCacheWindow
```

```kotlin
val cacheWindow = LazyLayoutCacheWindow(ahead = 200.dp, behind = 100.dp)
// or: LazyLayoutCacheWindow(aheadFraction = 1f, behindFraction = 0.5f)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `isNonScrollCachingEnabled` | `Boolean` (interface property; also a factory parameter) | `true` (interface and both factories; the default cache windows of the lazy layouts use `false`) | Whether the cache window also populates after a non-scroll trigger (initial composition, a cache purge after a data change, item reordering) while the layout is idle. Not present in the 1.12.1 sources jar; the 1.13.0-alpha01 release notes list a rename from `enableNonScrollCaching`. |
| `Density.calculateAheadWindow(viewport: Int)` | `Int` (member function) | `0` | Prefetch window in pixels in the scroll direction ("ahead window"); items there are prepared so they are ready when they become visible. `viewport` is the viewport size in pixels. |
| `Density.calculateBehindWindow(viewport: Int)` | `Int` (member function) | `0` | Window in pixels in the scroll-counter direction ("behind window"); items there are not disposed and can be accessed more quickly if they become visible again. |
| `ahead` | `Dp` | `0.dp` | Dp factory: size of the ahead window (converted with `roundToPx()`). |
| `behind` | `Dp` | `0.dp` | Dp factory: size of the behind window (converted with `roundToPx()`). |
| `aheadFraction` | `Float` (>= 0.0) | `0.0f` | Fraction factory: fraction of the viewport used for the ahead window (`viewport * aheadFraction`, rounded). |
| `behindFraction` | `Float` (>= 0.0) | `0.0f` | Fraction factory: fraction of the viewport used for the behind window (`viewport * behindFraction`, rounded). |

## Notes

- Stable since Compose Foundation 1.13.0-alpha01; no opt-in is required (it was `@ExperimentalFoundationApi` in 1.12.x).
- Package: `androidx.compose.foundation.lazy.layout`.
- The two factory functions return implementations with value-based `equals` / `hashCode` on their parameters.
- Passing it: `LazyColumn` / `LazyRow` / `LazyVerticalGrid` / `LazyHorizontalGrid` / `LazyVerticalStaggeredGrid` take a `cacheWindow: LazyLayoutCacheWindow` parameter (default `LazyListDefaults.cacheWindow(state)` etc.; the default does not cache items while the user is not scrolling). Pass e.g. `LazyLayoutCacheWindow(ahead = 200.dp, behind = 100.dp)` there.
- Migration (1.12 → 1.13): in 1.12.1 a cache window was passed through the experimental `cacheWindow` overload of `rememberLazyListState` / `rememberLazyGridState`. In 1.13.1 those overloads are `@Deprecated` (see rememberlazyliststate.md), as are `LazyListPrefetchStrategy`, `LazyListPrefetchScope` and `LazyListPrefetchResultScope` (1.13.0-alpha03). Bug fix in 1.13.1: changing only `isNonScrollCachingEnabled` previously had no effect because the windows compared equal.
- Source: https://developer.android.com/jetpack/androidx/releases/compose-foundation (retrieved 2026-12-10); KDoc in the Compose Foundation 1.13.1 sources jar (https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-sources.jar, `commonMain/androidx/compose/foundation/lazy/layout/LazyLayoutCacheWindow.kt`).

## Related

- [rememberLazyListState](./rememberlazyliststate.md)
- [LazyColumn](./lazycolumn.md)
- [LazyRow](./lazyrow.md)
- [LazyListScope](./lazy-list-scope.md)
