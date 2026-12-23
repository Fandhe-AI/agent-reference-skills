---
source: https://tanstack.com/virtual/latest/docs/api/virtualizer
---

# Using the core without a framework

With `@tanstack/virtual-core` alone, you do what an adapter does for you: pass the DOM functions, attach the virtualizer to its scroll element, and render again on `onChange`. The scroll element needs a fixed size and `overflow: auto`, and the element that holds the rows needs `position: relative`.

## Signature / Usage

```html
<div id="scroller" style="height: 400px; overflow: auto">
  <div id="sizer" style="position: relative; width: 100%"></div>
</div>
```

```ts
import {
  Virtualizer,
  elementScroll,
  observeElementOffset,
  observeElementRect,
} from '@tanstack/virtual-core'

const scrollElement = document.querySelector<HTMLDivElement>('#scroller')!
const sizer = document.querySelector<HTMLDivElement>('#sizer')!

const virtualizer = new Virtualizer<HTMLDivElement, HTMLDivElement>({
  count: 10000,
  getScrollElement: () => scrollElement,
  estimateSize: () => 35,
  observeElementRect,
  observeElementOffset,
  scrollToFn: elementScroll,
  onChange: () => render(),
})

function render() {
  sizer.style.height = `${virtualizer.getTotalSize()}px`
  sizer.replaceChildren(
    ...virtualizer.getVirtualItems().map((item) => {
      const row = document.createElement('div')
      row.textContent = `Row ${item.index}`
      row.style.position = 'absolute'
      row.style.top = '0'
      row.style.width = '100%'
      row.style.height = `${item.size}px`
      row.style.transform = `translateY(${item.start}px)`
      return row
    }),
  )
}

const cleanup = virtualizer._didMount()
virtualizer._willUpdate()
render()

// When the list is removed:
// cleanup()
```

### Dynamic row sizes

Don't set a fixed `height` on the row. Set `data-index` on each row, and after the rows are in the DOM, pass each one to `virtualizer.measureElement(row)`. A measurement that changes a size calls `onChange` before the loop ends, so don't render from it while measuring. Render again after the loop instead, until a pass changes no size. A row the virtualizer already measured doesn't change, so this stops when no new row comes into the range. Declare the flags before `_willUpdate()` runs, because it calls `onChange` right away.

```ts
let measuring = false
let sizeChanged = false

// In the options:
// onChange: () => (measuring ? (sizeChanged = true) : render()),

function render() {
  sizer.style.height = `${virtualizer.getTotalSize()}px`
  const rows = virtualizer.getVirtualItems().map((item) => {
    const row = document.createElement('div')
    row.dataset.index = String(item.index)
    row.textContent = `Row ${item.index}`
    row.style.position = 'absolute'
    row.style.top = '0'
    row.style.width = '100%'
    row.style.transform = `translateY(${item.start}px)`
    return row
  })
  sizer.replaceChildren(...rows)

  measuring = true
  sizeChanged = false
  rows.forEach((row) => virtualizer.measureElement(row))
  measuring = false
  if (sizeChanged) render()
}
```

## Notes

- `_willUpdate()` attaches the virtualizer to the element that `getScrollElement` returns: it reads the element's size and scroll offset and starts to observe them. Until it runs, the virtualizer has no viewport size and `getVirtualItems()` returns an empty array. Call it again if `getScrollElement` can return a different element.
- The function that `_didMount()` returns removes the listeners and observers.
- For a window scroller, use `observeWindowRect`, `observeWindowOffset` and `windowScroll` with `getScrollElement: () => window`, and remove the fixed `height` and `overflow` from `#scroller` so the page scrolls instead.
- Source: https://github.com/TanStack/virtual/blob/@tanstack/react-virtual@3.15.4/docs/api/virtualizer.md (fetched 2026-12-23)

## Related

- [Virtualizer](./virtualizer.md)
- [Utilities](./utilities.md)
