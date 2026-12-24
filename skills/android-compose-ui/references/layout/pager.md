# HorizontalPager / VerticalPager / rememberPagerState

Pagers that lazily lay out uniformly-sized pages and use snap-fling animation to settle on a page, similar to `ViewPager2`.

## Signature / Usage

```kotlin
@Composable
public fun HorizontalPager(
    state: PagerState,
    modifier: Modifier = Modifier,
    contentPadding: PaddingValues = PaddingValues(0.dp),
    pageSize: PageSize = PageSize.Fill,
    beyondViewportPageCount: Int = PagerDefaults.BeyondViewportPageCount,
    pageSpacing: Dp = 0.dp,
    verticalAlignment: Alignment.Vertical = Alignment.CenterVertically,
    flingBehavior: TargetedFlingBehavior = PagerDefaults.flingBehavior(state = state),
    userScrollEnabled: Boolean = true,
    reverseLayout: Boolean = false,
    key: ((index: Int) -> Any)? = null,
    pageNestedScrollConnection: NestedScrollConnection =
        PagerDefaults.pageNestedScrollConnection(state, Orientation.Horizontal),
    snapPosition: SnapPosition = SnapPosition.Start,
    overscrollEffect: OverscrollEffect? = rememberOverscrollEffect(),
    bringIntoViewSpec: BringIntoViewSpec = PagerDefaults.bringIntoViewSpec(state),
    pageContent: @Composable PagerScope.(page: Int) -> Unit,
)

@Composable
public fun rememberPagerState(
    initialPage: Int = 0,
    initialPageOffsetFraction: Float = 0f,
    pageCount: () -> Int,
): PagerState
```

```kotlin
val pagerState = rememberPagerState(pageCount = { pages.size })

HorizontalPager(state = pagerState) { page ->
    PageContent(pages[page])
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `state` | `PagerState` | — | From `rememberPagerState`; drives current page and scrolling. |
| `modifier` | `Modifier` | `Modifier` | Applied to the layout. |
| `contentPadding` | `PaddingValues` | `PaddingValues(0.dp)` | Padding around content; use to reveal adjacent pages. |
| `pageSize` | `PageSize` | `PageSize.Fill` | Size strategy for pages (`PageSize.Fill` or `PageSize.Fixed(size)`). |
| `beyondViewportPageCount` | `Int` | `PagerDefaults.BeyondViewportPageCount` | Number of pages composed beyond the visible viewport. |
| `pageSpacing` | `Dp` | `0.dp` | Space between pages. |
| `verticalAlignment` (Horizontal) / `horizontalAlignment` (Vertical) | `Alignment.Vertical` / `Horizontal` | `CenterVertically` / `CenterHorizontally` | Cross-axis alignment of pages. |
| `flingBehavior` | `TargetedFlingBehavior` | `PagerDefaults.flingBehavior(state)` | Fling/snap behavior. |
| `userScrollEnabled` | `Boolean` | `true` | Whether user gestures can scroll. |
| `reverseLayout` | `Boolean` | `false` | Reverses layout direction. |
| `key` | `((index: Int) -> Any)?` | `null` | Stable key per page. |
| `pageNestedScrollConnection` | `NestedScrollConnection` | `PagerDefaults.pageNestedScrollConnection(state, Orientation.Horizontal)` | How the pager interacts with nested scrolling; `VerticalPager` defaults to `Orientation.Vertical`. |
| `snapPosition` | `SnapPosition` | `SnapPosition.Start` | Where a settled page snaps within the viewport. |
| `bringIntoViewSpec` | `BringIntoViewSpec` | `PagerDefaults.bringIntoViewSpec(state)` | Overrides how pages are scrolled into view. Added in Compose Foundation 1.13.0-alpha01; not in 1.12.1. |
| `pageContent` | `@Composable PagerScope.(page: Int) -> Unit` | — | Content for each page. |

`rememberPagerState`:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `initialPage` | `Int` | `0` | Initial `currentPage`. |
| `initialPageOffsetFraction` | `Float` | `0f` | Initial offset from the snapped position, range -0.5..0.5. |
| `pageCount` | `() -> Int` | — | Lambda returning the (observable) total page count. |

## Notes

- Distinct from the Paging 3 `Pager` class (`androidx.paging.Pager`) documented in the `android-architecture` skill — that one produces paginated data streams, this one lays out swipeable pages.
- `PagerState` key members: `currentPage: Int` (closest page to snapped position), `currentPageOffsetFraction: Float` (-0.5..0.5), `pageCount: Int`, `suspend fun animateScrollToPage(page, pageOffsetFraction, animationSpec)`, `suspend fun scrollToPage(page, pageOffsetFraction)`.
- `VerticalPager` mirrors `HorizontalPager` with `horizontalAlignment` in place of `verticalAlignment`, and its `pageNestedScrollConnection` default uses `Orientation.Vertical` instead of `Orientation.Horizontal`.
- Package: `androidx.compose.foundation.pager`.
- Source: https://developer.android.com/jetpack/androidx/releases/compose-foundation (1.13.0-alpha01, retrieved 2026-12-10); the `bringIntoViewSpec` parameter is verified in the 1.13.1 sources jar (https://dl.google.com/android/maven2/androidx/compose/foundation/foundation-android/1.13.1/foundation-android-1.13.1-sources.jar) and absent from 1.12.1. The `HorizontalPager` / `VerticalPager` parameter lists were re-checked against the same jar (retrieved 2026-12-24).

## Related

- [LazyRow](./lazyrow.md)
- [scroll](./scroll.md)
