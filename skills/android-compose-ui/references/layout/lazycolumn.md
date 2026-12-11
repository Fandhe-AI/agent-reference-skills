# LazyColumn

The vertically scrolling list that only composes and lays out currently visible items, following the same efficiency principles as `RecyclerView`.

## Signature / Usage

```kotlin
@Composable
public fun LazyColumn(
    modifier: Modifier = Modifier,
    state: LazyListState = rememberLazyListState(),
    contentPadding: PaddingValues = PaddingValues(0.dp),
    reverseLayout: Boolean = false,
    verticalArrangement: Arrangement.Vertical =
        if (!reverseLayout) Arrangement.Top else Arrangement.Bottom,
    horizontalAlignment: Alignment.Horizontal = Alignment.Start,
    flingBehavior: FlingBehavior = ScrollableDefaults.flingBehavior(),
    userScrollEnabled: Boolean = true,
    overscrollEffect: OverscrollEffect? = rememberOverscrollEffect(),
    cacheWindow: LazyLayoutCacheWindow = LazyListDefaults.cacheWindow(state),
    content: LazyListScope.() -> Unit,
)
```

```kotlin
LazyColumn {
    items(messages, key = { it.id }) { message ->
        MessageRow(message)
    }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `modifier` | `Modifier` | `Modifier` | Applied to the layout. |
| `state` | `LazyListState` | `rememberLazyListState()` | Controls and observes scrolling/item info. |
| `contentPadding` | `PaddingValues` | `PaddingValues(0.dp)` | Padding around the content; first item gets top padding, last gets bottom padding. |
| `reverseLayout` | `Boolean` | `false` | Reverses the direction of scrolling and layout. |
| `verticalArrangement` | `Arrangement.Vertical` | `Arrangement.Top` (or `Bottom` if reversed) | Arrangement of items when content is shorter than the viewport. |
| `horizontalAlignment` | `Alignment.Horizontal` | `Alignment.Start` | Horizontal alignment of items. |
| `flingBehavior` | `FlingBehavior` | `ScrollableDefaults.flingBehavior()` | Logic describing fling behavior. |
| `userScrollEnabled` | `Boolean` | `true` | Whether user gestures can scroll the list (programmatic scroll still works). |
| `overscrollEffect` | `OverscrollEffect?` | `rememberOverscrollEffect()` | Overscroll effect shown when scrolling past bounds. |
| `cacheWindow` | `LazyLayoutCacheWindow` | `LazyListDefaults.cacheWindow(state)` | Area ahead of / behind the viewport where items are prefetched and retained (stable since Compose Foundation 1.13; not in 1.12.x). The default does not cache items while the user is not scrolling. |
| `content` | `LazyListScope.() -> Unit` | — | DSL block using `item`/`items`/`itemsIndexed`/`stickyHeader`. |

## Notes

- Avoid nesting two same-direction scrollables (e.g. `LazyColumn` inside another vertically scrolling container); use a single `LazyColumn` with multiple item types instead.
- Provide stable `key` values (Bundle-compatible: primitives, enums, `Parcelable`) so state and `Modifier.animateItem()` survive reordering.
- Use `contentType` to maximize composition reuse across heterogeneous item shapes.
- Package: `androidx.compose.foundation.lazy`.
- Since 1.13 the cache window is passed through the `cacheWindow` parameter; see [LazyLayoutCacheWindow](./lazy-layout-cache-window.md). Verified in the Compose Foundation 1.13.1 sources jar (https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-sources.jar, retrieved 2026-12-10).

## Related

- [LazyRow](./lazyrow.md)
- [lazy-list-scope](./lazy-list-scope.md)
- [rememberLazyListState](./rememberlazyliststate.md)
