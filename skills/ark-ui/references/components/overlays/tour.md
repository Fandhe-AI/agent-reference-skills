# Tour

Guides users through an interface by highlighting elements and presenting contextual step content, useful for onboarding experiences.

## Anatomy

- `Tour.Root` - container
- `Tour.Backdrop` - overlay
- `Tour.Spotlight` - highlight around the target element
- `Tour.Positioner` - positioning container
- `Tour.Content` - step content wrapper
- `Tour.Arrow` / `Tour.ArrowTip` - pointer element
- `Tour.Title` - step heading
- `Tour.Description` - step text
- `Tour.ProgressText` - progress indicator
- `Tour.CloseTrigger` - dismiss button
- `Tour.Actions` / `Tour.ActionTrigger` - action buttons

## Signature / Usage

```jsx
import { Tour, useTour } from '@ark-ui/react'

const tour = useTour({ steps: [/* ... */] })

<Tour.Root tour={tour}>
  <Tour.Backdrop />
  <Tour.Spotlight />
  <Tour.Positioner>
    <Tour.Content>
      <Tour.Arrow>
        <Tour.ArrowTip />
      </Tour.Arrow>
      <Tour.Title />
      <Tour.Description />
      <Tour.ProgressText />
      <Tour.CloseTrigger />
    </Tour.Content>
  </Tour.Positioner>
</Tour.Root>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| id | string | — | Unique step identifier |
| type | 'tooltip' \| 'dialog' \| 'floating' \| 'wait' | — | Step display type |
| placement | string | — | Positioning, e.g. `"top-start"` |
| target | function | — | Selector returning the target DOM element |
| title | string | — | Step title |
| description | string | — | Step body text |
| arrow | boolean | — | Show/hide the pointer |
| backdrop | boolean | — | Show/hide the overlay |
| actions | array | — | Step action button definitions |
| effect | function | — | Lifecycle logic; receives `next()`, `show()`, `update()` |

### useTour options

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| targetTimeout | number | 3000 | Milliseconds to wait for a step's target to appear before the tour ends with the `not-found` status. `Infinity` waits indefinitely (5.40.1) |

## Notes

- Set `box-sizing: border-box` on all elements for accurate target measurement.
- Ensure `body` has `position: relative`.
- `wait`-type steps cannot call `show()` but support async operations before advancing.
- `Tour.Root` also accepts `hideMode` (`'display-none'` default, or `'activity'` with React 19+; 5.38.0).
- 5.39.3 exports the Tour types, including `TourStepsChangeDetails` for `onStepsChange`, plus flat `Tour*` aliases for the step, action, and callback detail types; `Tour.Spotlight` now keeps its exit animation when the tour closes.
- When used via Chakra UI v3, import from `@chakra-ui/react` instead; Chakra adds `size` / `variant` / `colorPalette` props.
- 5.40.0: adds `scrollToTargetFn` and `data-instant`, uses the `dialog` role for the content, and names an action trigger by its label instead of its translation.
- Target Timeout (5.40.1):

  ```tsx
  const tour = useTour({
    steps,
    targetTimeout: 10000,
    onStatusChange({ status }) {
      if (status === 'not-found') console.warn('Tour target missing')
    },
  })
  ```

- Source: https://ark-ui.com/docs/components/tour (Ark UI @ark-ui/react 5.40.3, fetched 2026-12-23)
- Source: https://github.com/chakra-ui/ark/blob/8ba3f39d38cc5dfcd9b0b7c0f0135911d0e8e215/packages/react/CHANGELOG.md (@ark-ui/react 5.40.3, fetched 2026-12-23)

## Related

- [Tooltip](./tooltip.md)
- [Popover](./popover.md)
- [Dialog](./dialog.md)
