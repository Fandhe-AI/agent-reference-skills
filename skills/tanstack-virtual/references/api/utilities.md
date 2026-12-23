---
source: https://tanstack.com/virtual/latest/docs/api/virtualizer, https://raw.githubusercontent.com/TanStack/virtual/main/packages/virtual-core/src/index.ts
---

# Utilities

Exported standalone functions used internally by the framework adapters (React, Vue, Solid, Svelte, Angular, Marko) to implement `Virtualizer` options like `rangeExtractor`, `scrollToFn`, `observeElementRect`/`observeElementOffset`, and `measureElement`. Framework adapters wire these up automatically; use them directly only when building a custom adapter or overriding default behavior.

## Signature / Usage

```ts
import {
  defaultRangeExtractor,
  elementScroll,
  windowScroll,
  observeElementRect,
  observeElementOffset,
  observeWindowRect,
  observeWindowOffset,
  measureElement,
} from '@tanstack/virtual-core'
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `defaultRangeExtractor` | `(range: Range) => number[]` | Default `rangeExtractor` implementation. Returns the visible range indexes expanded by `overscan` on both ends. With `lanes > 1` (read from `range.lanes`) it expands by `overscan * lanes` items, i.e. whole rows (virtual-core 3.19.0). |
| `elementScroll` | `<T extends Element>(offset: number, options: { adjustments?: number; behavior?: ScrollBehavior }, instance: Virtualizer<T, any, any>) => void` | Default `scrollToFn` implementation for element-based scroll containers. |
| `windowScroll` | `<T extends Window>(offset: number, options: { adjustments?: number; behavior?: ScrollBehavior }, instance: Virtualizer<T, any, any>) => void` | Default `scrollToFn` implementation for window-based scrolling. |
| `observeElementRect` | `<T extends Element>(instance: Virtualizer<T, any, any>, cb: (rect: Rect) => void) => void \| (() => void)` | Default `observeElementRect` implementation for element-based scroll containers. |
| `observeElementOffset` | `<T extends Element>(instance: Virtualizer<T, any, any>, cb: ObserveOffsetCallBack) => void \| (() => void)` | Default `observeElementOffset` implementation for element-based scroll containers. |
| `observeWindowRect` | `(instance: Virtualizer<Window, any, any>, cb: (rect: Rect) => void) => void \| (() => void)` | Default `observeElementRect`-equivalent implementation for window-based scrolling. |
| `observeWindowOffset` | `(instance: Virtualizer<Window, any, any>, cb: ObserveOffsetCallBack) => void \| (() => void)` | Default `observeElementOffset`-equivalent implementation for window-based scrolling. |
| `measureElement` | `<TItemElement extends Element>(element: TItemElement, entry: ResizeObserverEntry \| undefined, instance: Virtualizer<any, TItemElement, any>) => number` | Default `measureElement` implementation: uses the entry's `borderBoxSize`; without an entry, the cached size; otherwise `offsetWidth` / `offsetHeight`. With `useCachedMeasurements`, the cached size or `estimateSize`. |

## Notes

- These are the concrete implementations behind the corresponding `Virtualizer` options (`rangeExtractor`, `scrollToFn`, `observeElementRect`, `observeElementOffset`, `measureElement`); see [Virtualizer](./virtualizer.md) for the option descriptions.
- Not documented on a dedicated docs page — signatures were read from the `@tanstack/virtual-core` package source (`packages/virtual-core/src/index.ts`) since the official docs only reference these exports by name.
- The `Range` interface is `{ startIndex: number; endIndex: number; overscan: number; count: number; lanes?: number }`; the optional `lanes` field was added in 3.19.0.
- `ObserveOffsetCallBack` is `(offset: number, isScrolling: boolean) => void` (not exported by name in the docs; defined in `virtual-core` source).
- The standalone `measureElement` types its `instance` as `Virtualizer<any, TItemElement, any>` (as in the source); the `Virtualizer` option of the same name receives `Virtualizer<TScrollElement, TItemElement>` — see [Virtualizer](./virtualizer.md).
- `elementScroll` and `windowScroll` both delegate to the same internal `scrollWithAdjustments` implementation.

- `measureElement` order in virtual-core 3.22.2: (1) with `useCachedMeasurements`, the cached size or `estimateSize`; (2) the `ResizeObserverEntry`'s `borderBoxSize`; (3) only when there is no entry, the cached size; (4) `offsetWidth` / `offsetHeight`. The official Virtualizer docs still say `getBoundingClientRect()`.
- `observeElementRect` reads the element's `clientWidth` / `clientHeight`; `observeWindowRect` reads `innerWidth` / `innerHeight`.
- With `horizontal` and `isRtl`, the offset read by `observeElementOffset` / `observeWindowOffset` is negated (window virtualizers since virtual-core 3.19.18).
- Source: https://github.com/TanStack/virtual/blob/@tanstack/virtual-core@3.22.2/packages/virtual-core/src/index.ts (fetched 2026-12-23)

## Related

- [Virtualizer](./virtualizer.md)
- [VirtualItem](./virtual-item.md)
