# rememberLazyListState

Creates and remembers a `LazyListState` across compositions, used to read and control the scroll position of `LazyColumn` / `LazyRow`.

## Signature / Usage

```kotlin
@Composable
public fun rememberLazyListState(
    initialFirstVisibleItemIndex: Int = 0,
    initialFirstVisibleItemScrollOffset: Int = 0,
): LazyListState

// Experimental overloads (@ExperimentalFoundationApi; both @Deprecated in 1.13.1)
@ExperimentalFoundationApi
@Deprecated("Providing `LazyLayoutCacheWindow` via `LazyColumn` or `LazyRow` composables should be preferred over using `LazyListPrefetchStrategy` here.")
@Composable
public fun rememberLazyListState(
    initialFirstVisibleItemIndex: Int = 0,
    initialFirstVisibleItemScrollOffset: Int = 0,
    prefetchStrategy: LazyListPrefetchStrategy = remember { LazyListPrefetchStrategy() },
): LazyListState

@ExperimentalFoundationApi
@Deprecated("`CacheWindow` is now specified via lazy list composable arguments as `CacheWindow`.")
@Composable
public fun rememberLazyListState(
    cacheWindow: LazyLayoutCacheWindow,
    initialFirstVisibleItemIndex: Int = 0,
    initialFirstVisibleItemScrollOffset: Int = 0,
): LazyListState
```

```kotlin
val listState = rememberLazyListState()
val coroutineScope = rememberCoroutineScope()

LazyColumn(state = listState) {
    items(messages) { message -> MessageRow(message) }
}

Button(onClick = { coroutineScope.launch { listState.animateScrollToItem(0) } }) {
    Text("Scroll to top")
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `initialFirstVisibleItemIndex` | `Int` | `0` | Initial value for `firstVisibleItemIndex`. |
| `initialFirstVisibleItemScrollOffset` | `Int` | `0` | Initial value for `firstVisibleItemScrollOffset`. |
| `cacheWindow` | `LazyLayoutCacheWindow` | — | Experimental overload only: size of the ahead and behind window used for prefetching/caching items. |
| `prefetchStrategy` | `LazyListPrefetchStrategy` | `remember { LazyListPrefetchStrategy() }` | Experimental overload only: strategy used for prefetching content in this list. |

`LazyListState` key members:

| Member | Type | Description |
|--------|------|-------------|
| `firstVisibleItemIndex` | `Int` | Index of the first item visible in the viewport (excludes content padding region). Observable. |
| `firstVisibleItemScrollOffset` | `Int` | Scroll offset of the first visible item; positive when scrolling forward. |
| `layoutInfo` | `LazyListLayoutInfo` | Snapshot of visible items from the last layout pass. |
| `scrollToItem(index, scrollOffset = 0)` | `suspend fun` | Instantly (no animation) brings the item at `index` to the top of the viewport. |
| `animateScrollToItem(index, scrollOffset = 0)` | `suspend fun` | Smoothly animates scroll to the item at `index`. |

## Notes

- Changing `initialFirstVisibleItemIndex`/`Offset` after first composition has no effect since the state is remembered.
- Avoid reading `layoutInfo` directly during composition to prevent infinite recomposition loops; prefer `derivedStateOf` for derived booleans (e.g. "show scroll-to-top button").
- Package: `androidx.compose.foundation.lazy`.
- `rememberLazyGridState` (`androidx.compose.foundation.lazy.grid`) has the equivalent experimental `cacheWindow: LazyLayoutCacheWindow` overload (1.12.1: not deprecated; 1.13.1: `@Deprecated`).
- Migration (1.12 → 1.13): `LazyLayoutCacheWindow` is stable (1.13.0-alpha01). Providing a `LazyLayoutCacheWindow` / `LazyGridPrefetchStrategy` via `LazyGridState` is deprecated (1.13.0-alpha01), as is the same via `LazyListState` (1.13.0-alpha03); pass a `LazyLayoutCacheWindow` to the composable (`LazyColumn` / `LazyRow`) instead. 1.13.0-alpha03 also deprecates `LazyListPrefetchStrategy`, `LazyListPrefetchScope` and `LazyListPrefetchResultScope`. Verified: the two overloads above carry `@Deprecated` in the 1.13.1 sources jar.
- Source: https://developer.android.com/jetpack/androidx/releases/compose-foundation (retrieved 2026-12-10); https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-sources.jar

## Related

- [LazyColumn](./lazycolumn.md)
- [lazy-list-scope](./lazy-list-scope.md)
- [LazyLayoutCacheWindow](./lazy-layout-cache-window.md)
