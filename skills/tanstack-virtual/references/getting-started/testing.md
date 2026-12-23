---
source: https://tanstack.com/virtual/latest/docs/testing
---

# Testing

DOM test environments such as jsdom and happy-dom don't lay out the page, so every element reports a size of `0`. The virtualizer then sees a `0px` viewport and `getVirtualItems()` returns an empty array. Give the virtualizer a viewport size in tests.

## Signature / Usage

### Report the viewport size with `observeElementRect`

The simplest option is an `observeElementRect` that reports a fixed size. It doesn't depend on which DOM properties the virtualizer reads.

```tsx
const virtualizer = useVirtualizer({
  count: 1000,
  getScrollElement: () => parentRef.current,
  estimateSize: () => 50,
  observeElementRect: (_instance, cb) => {
    cb({ width: 400, height: 400 })
  },
})
```

With a `400px` viewport and `estimateSize: () => 50`, the virtualizer renders the 8 visible items plus the `overscan` items after them. To keep test-only options out of the component, accept virtualizer options as a prop, or wrap the adapter's hook in a module the test runner can mock.

### Mock the element sizes

If the virtualizer options can't be changed, mock the sizes the virtualizer reads from the DOM.

```ts
import { afterEach, beforeEach, vi } from 'vitest'

beforeEach(() => {
  // The scroll element
  vi.spyOn(HTMLElement.prototype, 'clientHeight', 'get').mockReturnValue(400)
  vi.spyOn(HTMLElement.prototype, 'clientWidth', 'get').mockReturnValue(400)
  // The items, found by the `data-index` attribute `measureElement` reads
  vi.spyOn(HTMLElement.prototype, 'offsetHeight', 'get').mockImplementation(
    function (this: HTMLElement) {
      return this.hasAttribute('data-index') ? 50 : 400
    },
  )
})

afterEach(() => {
  vi.restoreAllMocks()
})
```

With an older core version, move the scroll element's size to the property that version reads.

## Notes

- The scroll element's size comes from `clientWidth` / `clientHeight` since `@tanstack/virtual-core` 3.19.6. Core versions 3.13.7 to 3.19.5 read `offsetWidth` / `offsetHeight`, and older ones read `getBoundingClientRect()`. These are core versions, not adapter versions: check which `@tanstack/virtual-core` the lockfile resolves.
- Items measured with `measureElement` report their size through `ResizeObserver` when available, and otherwise through `offsetWidth` / `offsetHeight`. If these also return `0`, every item is measured as `0px` tall, so the virtualizer keeps rendering more items to fill the viewport. In React this can end in a "Maximum update depth exceeded" error.
- A `ResizeObserver` mock must report the item size in `borderBoxSize` in the entries it delivers for items, as the virtualizer reads that first.
- `useWindowVirtualizer` reads `window.innerWidth` and `window.innerHeight`, which jsdom sets to `1024` and `768`. Assign other values before rendering if a test needs a different viewport.
- Source: https://github.com/TanStack/virtual/blob/@tanstack/react-virtual@3.15.4/docs/testing.md (fetched 2026-12-23)

## Related

- [Virtualizer](../api/virtualizer.md)
- [React Virtual](./react-virtual.md)
