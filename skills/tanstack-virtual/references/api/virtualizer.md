---
source: https://tanstack.com/virtual/latest/docs/api/virtualizer
---

# Virtualizer

The `Virtualizer` class is the core engine of TanStack Virtual. Framework adapters (React, Vue, Solid, Svelte, Angular, Marko) create and manage a `Virtualizer` instance for you, but you interact with the returned instance directly to read virtual items and imperatively control scrolling.

## Signature / Usage

```tsx
export class Virtualizer<TScrollElement = unknown, TItemElement = unknown> {
  constructor(options: VirtualizerOptions<TScrollElement, TItemElement>)
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `count` | `number` | — | The total number of items to virtualize. |
| `getScrollElement` | `() => TScrollElement` | — | A function that returns the scrollable element for the virtualizer. It may return null if the element is not available yet. |
| `estimateSize` | `(index: number) => number` | — | Passed the index of each item, should return the actual size (or estimated size if dynamically measuring with `virtualItem.measureElement`) for each item. A new function does not recalculate existing sizes; call `measure({ keepMeasured: true })`. |
| `enabled` | `boolean` | `true` | Set to `false` to disable scrollElement observers and reset the virtualizer's state. |
| `debug` | `boolean` | `false` | Set to `true` to enable debug logs. |
| `initialRect` | `Rect` | `{ width: 0, height: 0 }` | The initial `Rect` of the scrollElement. Useful for SSR; otherwise calculated on mount by the `observeElementRect` implementation. |
| `onChange` | `(instance: Virtualizer<TScrollElement, TItemElement>, sync: boolean) => void` | `() => {}` | Callback fired when the virtualizer's internal state changes. Passed the instance and the `sync` parameter. |
| `overscan` | `number` | `1` | The number of items to render above and below the visible area. When `lanes` is greater than `1`, overscan counts whole rows of `lanes` items, so every lane renders the same number of extra items. |
| `horizontal` | `boolean` | `false` | Set to `true` if the virtualizer is oriented horizontally. |
| `paddingStart` | `number` | `0` | Padding to apply to the start of the virtualizer in pixels. |
| `paddingEnd` | `number` | `0` | Padding to apply to the end of the virtualizer in pixels. |
| `scrollPaddingStart` | `number` | `0` | Padding to apply to the start of the virtualizer in pixels when scrolling to an element. |
| `scrollPaddingEnd` | `number` | `0` | Padding to apply to the end of the virtualizer in pixels when scrolling to an element. |
| `initialOffset` | `number \| ((instance: Virtualizer<TScrollElement, TItemElement>) => number)` | unset | The position where the list is scrolled to on render. Useful for SSR or conditionally rendering the virtualizer. Unset: starts at the position the scroll element already has when it attaches (virtual-core 3.22.2). An explicit value is written even when the element is scrolled. A function must not call methods that read the scroll offset, such as `getVirtualItems`. |
| `getItemKey` | `(index: number) => Key` | `defaultKeyExtractor` (returns `index`) | Passed the index of each item, should return a unique key for that item. `Key` is `number \| string \| bigint`; narrow it with the `TKey` type parameter (see Notes). |
| `rangeExtractor` | `(range: Range) => number[]` | `defaultRangeExtractor` | Receives visible range indexes and should return the array of indexes to render (e.g. to implement sticky headers/footers). When `lanes` > 1, `range.lanes` holds the lane count and `defaultRangeExtractor` applies `overscan` as whole rows; a custom extractor that computes its own indexes should do the same to keep lanes aligned. |
| `scrollToFn` | `(offset: number, options: { adjustments?: number; behavior?: 'auto' \| 'smooth' }, instance: Virtualizer<TScrollElement, TItemElement>) => void` | — | Implements the scrolling behavior for the scrollElement. |
| `observeElementRect` | `(instance: Virtualizer<TScrollElement, TItemElement>, cb: (rect: Rect) => void) => void \| (() => void)` | — | Called when the scrollElement changes; should implement initial measurement and continuous monitoring of the scrollElement's `Rect`. |
| `observeElementOffset` | `(instance: Virtualizer<TScrollElement, TItemElement>, cb: (offset: number) => void) => void \| (() => void)` | — | Called when the scrollElement changes; should implement initial measurement and continuous monitoring of the scrollElement's scroll offset. |
| `measureElement` | `(element: TItemElement, entry: ResizeObserverEntry \| undefined, instance: Virtualizer<TScrollElement, TItemElement>) => number` | `getBoundingClientRect()`-based per the docs (the source differs, see [Utilities](./utilities.md)) | Called when the virtualizer needs to dynamically measure the size (width or height) of an item. |
| `scrollMargin` | `number` | `0` | Specifies where the scroll offset should originate from. The virtualizer does not move the scroll position when it changes. |
| `gap` | `number` | `0` | Sets the spacing between items in the virtualized list. |
| `lanes` | `number` | `1` | The number of lanes the list is divided into (columns for vertical lists, rows for horizontal lists) — used for masonry layouts. |
| `isScrollingResetDelay` | `number` | `150` | Duration to wait (ms) after the last scroll event before resetting the `isScrolling` instance property. |
| `useScrollendEvent` | `boolean` | `false` | Determines whether to use the native `scrollend` event to detect when scrolling has stopped. |
| `useAnimationFrameWithResizeObserver` | `boolean` | `false` | When enabled, defers `ResizeObserver` measurement processing to the next animation frame via `requestAnimationFrame`. |
| `indexAttribute` | `string` | `'data-index'` | The DOM attribute name used to identify an item's index when measuring elements. Change it when two virtualizers measure the same element. A measured element without it logs a warning and is skipped. |
| `initialMeasurementsCache` | `Array<VirtualItem>` | `[]` | A previously-captured snapshot of measured item sizes (from `takeSnapshot()`) to seed the virtualizer with on mount. |
| `shouldAdjustScrollPositionOnItemSizeChange` | `undefined \| ((item: VirtualItem, delta: number, instance: Virtualizer<TScrollElement, TItemElement>) => boolean)` | `undefined` | Fine-grained control over the scroll-position adjustment fired when an above-viewport item's measured size differs from its estimated size. By default no correction while scrolling backward, except for a first measurement, which is corrected in both directions. Assigned directly on the instance rather than as an initialization option. |
| `anchorTo` | `'start' \| 'end'` | `'start'` | Controls which side of the scrollable content is treated as the stable anchor when list data changes. With `'end'`, the visible item also stays in place when `paddingStart` changes, but not when `scrollMargin` changes. |
| `followOnAppend` | `boolean \| 'auto' \| 'smooth' \| 'instant'` | `false` | When used with `anchorTo: 'end'`, controls whether the virtualizer scrolls to the end after new items are appended. |
| `laneAssignmentMode` | `'estimate' \| 'measured'` | `'estimate'` | Controls when lane assignments are cached in a masonry layout. With `'estimate'`, measured sizes that differ from the estimate make lanes drift apart (more off-screen items render); use `'measured'` when sizes vary a lot and are measured. |
| `useCachedMeasurements` | `boolean` | `false` | When enabled, the default `measureElement` implementation skips DOM measurement and returns the previously cached size for each item. Sizes reported by the scroll element are also ignored. |
| `isRtl` | `boolean` | `false` | Whether to invert horizontal scrolling to support right-to-left language locales. |
| `scrollEndThreshold` | `number` | `1` | The pixel threshold used by `isAtEnd()` and `followOnAppend` to decide whether the viewport is close enough to the end to count as pinned. |

### Instance Methods & Properties

| Name | Type | Description |
| --- | --- | --- |
| `options` | `readonly Required<VirtualizerOptions<TScrollElement, TItemElement>>` | The current options for the virtualizer. Updated via your framework adapter; read-only. |
| `scrollElement` | `readonly TScrollElement \| null` | The current scrollElement for the virtualizer. Updated via your framework adapter; read-only. |
| `getVirtualItems` | `() => VirtualItem[]` | Returns the virtual items for the current state of the virtualizer. |
| `getVirtualIndexes` | `() => number[]` | Returns the virtual row indexes for the current state of the virtualizer. |
| `scrollToOffset` | `(toOffset: number, options?: { align?: 'start' \| 'center' \| 'end' \| 'auto', behavior?: 'auto' \| 'smooth', onSettled?: (reached: boolean) => void }) => void` | Scrolls the virtualizer to the pixel offset provided, optionally anchored to a part of the scrollElement. |
| `scrollToIndex` | `(index: number, options?: { align?: 'start' \| 'center' \| 'end' \| 'auto', behavior?: 'auto' \| 'smooth', onSettled?: (reached: boolean) => void }) => void` | Scrolls the virtualizer to the item at the given index, optionally anchored to a part of the scrollElement. |
| `scrollBy` | `(delta: number, options?: { behavior?: 'auto' \| 'smooth', onSettled?: (reached: boolean) => void }) => void` | Scrolls the virtualizer by the specified number of pixels relative to the current scroll position. |
| `scrollToEnd` | `(options?: { behavior?: 'auto' \| 'smooth' \| 'instant', onSettled?: (reached: boolean) => void }) => void` | Scrolls the virtualizer to the end of the content (bottom for vertical lists, right edge for horizontal lists). |
| `cancelScroll` | `() => void` | Cancels an in-flight `scrollToIndex`, `scrollToOffset`, `scrollBy` or `scrollToEnd`. After those calls the virtualizer keeps correcting toward the target for a short time while items are measured; call it when the user starts their own scroll (e.g. from `wheel` / `touchstart` / `keydown` handlers). It does not change the current scroll position and does nothing when no scroll is in flight. |
| `getDistanceFromEnd` | `() => number` | Returns the current pixel distance from the end of the virtualized content. |
| `isAtEnd` | `(threshold?: number) => boolean` | Returns whether the viewport is within `threshold` pixels of the end. Uses `scrollEndThreshold` if no threshold is provided. |
| `getTotalSize` | `() => number` | Returns the total size in pixels for the virtualized items. Changes incrementally as items are dynamically measured. |
| `measure` | `(options?: { keepMeasured?: boolean }) => void` | Resets any previous item measurements, including measured ones; a rendered item is measured again only when its size changes. With `keepMeasured: true`, keeps measured sizes and lays out the other items with the current `estimateSize`. |
| `takeSnapshot` | `() => Array<VirtualItem>` | Returns a snapshot of currently-measured items as plain `VirtualItem` objects, suitable for round-tripping through state storage and feeding back as `initialMeasurementsCache` on remount. |
| `measureElement` | `(el: TItemElement \| null) => void` | Measures the element using the configured `measureElement` option. Must be called in your markup (e.g. a ref callback) with `data-index` also set. Call it each time an item's element mounts, not later. |
| `resizeItem` | `(index: number, size: number) => void` | Manually changes a virtualized item's size for the given index. |
| `scrollRect` | `Rect` | Current `Rect` of the scroll element. |
| `shouldAdjustScrollPositionOnItemSizeChange` | `undefined \| ((item: VirtualItem, delta: number, instance: Virtualizer<TScrollElement, TItemElement>) => boolean)` | Fine-grained control over scroll-position adjustments when an above-viewport item's size changes. A first measurement is corrected even while scrolling backward. Assigned directly on the instance. |
| `isScrolling` | `boolean` | Boolean flag indicating if the list is currently being scrolled. |
| `scrollDirection` | `'forward' \| 'backward' \| null` | Direction of scrolling (`'forward'` = downwards, `'backward'` = upwards). `null` when not actively scrolling. |
| `scrollOffset` | `number` | The current scroll position along the scrolling axis, in pixels from the start of the scrollable area. |

## Notes

- `scrollToFn`, `observeElementRect`, and `observeElementOffset` have no default in the core options object — framework adapters (React, Vue, etc.) supply `elementScroll`/`windowScroll` and `observeElementRect`/`observeElementOffset` (or their window equivalents) automatically. See [Utilities](./utilities.md).
- Estimate items at the largest possible size (width/height, within reason) to improve positioning accuracy during dynamic measurement.
- Masonry layouts use `lanes` together with `laneAssignmentMode: 'estimate' | 'measured'` to control when lane assignments are cached.
- End-anchored scrolling (chat/log interfaces) uses `anchorTo: 'end'` with `followOnAppend` to auto-scroll to newly appended content.
- `initialMeasurementsCache` (paired with `takeSnapshot()`) restores measurements after navigation without a re-measurement pass.
- `cancelScroll` was added in virtual-core 3.18.0.
- Behavior change in 3.19.0 (minor): `overscan` with `lanes > 1` now renders more items than before (`lanes: 4, overscan: 2` adds 8 items per side instead of 2), and `Range` gains an optional `lanes` field. A custom `rangeExtractor` gets row overscan only if it delegates to `defaultRangeExtractor`.
- From 3.18.0, `scrollToIndex(last, { align: 'end' })` respects `scrollPaddingEnd` instead of overshooting by `paddingEnd`; use `scrollToEnd()` to reach the very bottom including `paddingEnd`.
- Deprecated in 3.19.5: the instance getter `scrollAdjustments` always returns 0 because corrections are folded into `scrollOffset`; read `scrollOffset` alone.
- Use "block translation" for smooth scrolling rather than independently positioning every item, to keep layout correct during partial measurement skipping.
- Columns that size to their content (a table with `table-layout: auto`, or grid columns sized `auto`, `min-content` or `max-content`) need a fixed width or a minimum width that fits every row. Only the rendered rows decide the width, so scrolling changes it, which changes row heights and the rendered range again; that layout can't settle. `table-layout: fixed` or fixed `grid-template-columns` widths break the loop.
- The class declaration above is the docs form. In virtual-core 3.21.0 and later, the source also has a third type parameter, `TKey extends Key = Key`, and exports `Key`.
- virtual-core 3.19.14: an `initialOffset` function is passed the virtualizer instance.
- virtual-core 3.19.18: `scrollToIndex` with `align: 'auto'` shows the start of an item larger than the viewport; horizontal window virtualizers support `isRtl`; lanes are also restored from `initialMeasurementsCache`.
- virtual-core 3.20.0: added `onSettled`; with `anchorTo: 'end'`, a `paddingStart`-only change keeps the reading position; the first report of a row rendered again after leaving the range counts as a first measurement.
- virtual-core 3.21.0: added the `TKey` type parameter.
- virtual-core 3.22.0: added `measure({ keepMeasured: true })`; `laneAssignmentMode: 'measured'` caches lanes by item key.
- virtual-core 3.22.2: rows stay rendered while `useCachedMeasurements` is on and the list is hidden with `display: none`; without `initialOffset`, the existing scroll position is kept on mount; with `initialOffset`, a virtualizer that reattaches to the same scroll element after something else scrolled it starts from the element's current position.
- Source: https://github.com/TanStack/virtual/blob/@tanstack/react-virtual@3.15.4/docs/api/virtualizer.md (fetched 2026-12-23)
- Source: https://github.com/TanStack/virtual/blob/@tanstack/virtual-core@3.22.2/packages/virtual-core/CHANGELOG.md (fetched 2026-12-23)
- Source: https://github.com/TanStack/virtual/blob/@tanstack/virtual-core@3.22.2/packages/virtual-core/src/index.ts (type parameters) (fetched 2026-12-23)

### onSettled

An option of `scrollToOffset`, `scrollToIndex`, `scrollBy` and `scrollToEnd`. These do not finish when they return: the virtualizer writes the position, waits for the browser to report it, and keeps correcting toward the target while items are measured.

```tsx
virtualizer.scrollToIndex(index, {
  align: 'start',
  onSettled: (reached) => {
    if (reached) highlightRow(index)
  },
})
```

- `onSettled` is called once for the command it was passed to. `reached` is `true` when the virtualizer arrived at the target (`scrollOffset` is within a pixel of it and `getVirtualItems()` returns its items), and `false` when the command ended any other way: the user scrolled, another scroll command replaced it, `cancelScroll()` was called, the scroll element went away, or the virtualizer gave up on the target.
- It runs in a microtask, so it is safe to start another scroll command from it. `reached` describes how the command ended, not where the list is when `onSettled` runs. A command is finished on an animation frame, so in a tab the browser is not painting, `onSettled` waits.
- The scroll element going away includes unmounting, so `onSettled(false)` can run after the component has unmounted. Guard anything that must not run then.
- A command made before the virtualizer has its scroll element, or with `enabled: false`, reports `false`.
- A target is clamped to what the list can scroll to, so a `scrollToOffset` past the end reports `true` at the end.
- The scroll that `followOnAppend` makes for appended items replaces a command in flight. A `scrollToEnd` carries on as that scroll and reports when it lands (not while items keep being appended); any other command reports `false`.
- On an empty list `scrollToIndex` reports `false` (also if the list is empty on a frame before the command settles). `scrollToEnd` reports `true`; if items arrive before it is over, it goes to their end and reports from there.
- A user scroll ends an instant `scrollToIndex` or `scrollToEnd` straight away. It does not end a `scrollToOffset`, a `scrollBy`, or a smooth scroll still travelling: `onSettled` then reports `false` only when the virtualizer gives up on the target, about five seconds later, or `true` if the position is back at the target before that.

### Changing estimates

A new `estimateSize` function does not recalculate existing item sizes. If the estimate depends on something that changes, call `measure({ keepMeasured: true })` when it changes. In React, call it in `useLayoutEffect`; in `useEffect`, the old layout can show for one frame.

```tsx
const { width } = useWindowSize()

const virtualizer = useVirtualizer({
  // ...
  estimateSize: () => width / 10,
})

useLayoutEffect(() => {
  virtualizer.measure({ keepMeasured: true })
}, [virtualizer, width])
```

### Narrowing the key type

Pass the key type as the third type parameter, for example when Vue's `key` or your version of `@types/react` does not accept `bigint` keys. It is not inferred from `getItemKey`.

```tsx
const virtualizer = useVirtualizer<HTMLDivElement, HTMLDivElement, string>({
  count: items.length,
  getScrollElement: () => parentRef.current,
  estimateSize: () => 35,
  getItemKey: (index) => items[index].id,
})
```

A virtualizer with a narrowed key type is not assignable to `Virtualizer<TScrollElement, TItemElement>`. Type helpers that accept any virtualizer with `Virtualizer<TScrollElement, TItemElement, any>`.

### indexAttribute with two virtualizers

In a grid with a row and a column virtualizer measuring the same cell, give each its own attribute.

```tsx
const rowVirtualizer = useVirtualizer({
  count: rows.length,
  getScrollElement: () => parentRef.current,
  estimateSize: () => 35,
  indexAttribute: 'data-row-index',
})

const columnVirtualizer = useVirtualizer({
  horizontal: true,
  count: columns.length,
  getScrollElement: () => parentRef.current,
  estimateSize: () => 100,
  indexAttribute: 'data-column-index',
})

// ...

<div
  data-row-index={virtualRow.index}
  data-column-index={virtualColumn.index}
  ref={(node) => {
    rowVirtualizer.measureElement(node)
    columnVirtualizer.measureElement(node)
  }}
/>
```

### scrollMargin and content above the list

With several lists in one scroller, put an empty `<div>` right before each list and use its top as that list's `scrollMargin` (read `offsetTop`, with `position: relative` on the scroller, from a `ResizeObserver` on the scroller's content). When content above the visible area changes height, Chromium and Firefox keep the rows in place with scroll anchoring (except at a scroll offset of 0 for end-anchored lists). Safari does not support it, and `overflow-anchor: none` turns it off. There, move the scroll position yourself, once per changed element, not once per list.

```ts
function keepScrollOnResize(scroller: HTMLElement, el: HTMLElement) {
  const nativeAnchoring =
    CSS.supports('overflow-anchor', 'auto') &&
    getComputedStyle(scroller).overflowAnchor !== 'none'
  let height = el.getBoundingClientRect().height
  const observer = new ResizeObserver(() => {
    const rect = el.getBoundingClientRect()
    const delta = rect.height - height
    height = rect.height
    if (nativeAnchoring || delta === 0) return
    // Only content that was entirely above the visible area.
    if (rect.bottom - delta <= scroller.getBoundingClientRect().top) {
      scroller.scrollTop += delta
    }
  })
  observer.observe(el)
  return () => observer.disconnect()
}
```

### useCachedMeasurements

For a list temporarily hidden with `display: none`, such as an inactive tab.

```tsx
const virtualizer = useVirtualizer({
  // ...
  useCachedMeasurements: tab !== currentTab,
})
```

- Turn the option on in the same update that hides the list, and off in the same update that shows it.
- Sizes reported while it is on are dropped, not applied later, so turning it off after the list is shown keeps the old sizes until the next resize.
- A list that mounts with it on uses `initialRect`; with the default `0` x `0` it renders nothing until the option is off and the next resize comes.
- For items, it only affects the default `measureElement`; a custom one must handle this case itself.

## Related

- [VirtualItem](./virtual-item.md)
- [Utilities](./utilities.md)
- [Using the core without a framework](./core-without-framework.md)
- [Testing](../getting-started/testing.md)
