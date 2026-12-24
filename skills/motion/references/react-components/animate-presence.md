# AnimatePresence

Enables exit animations for `motion` components when they are removed from the React tree, unlocking the `exit` prop on direct children.

## Signature / Usage

```tsx
import { AnimatePresence, motion } from "motion/react"

;<AnimatePresence>
  {show && (
    <motion.div
      key="modal"
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
    />
  )}
</AnimatePresence>
```

Detects removal via conditional rendering, `key` prop changes, or list item changes.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `initial` | boolean | Set `false` to skip initial animations for children present on first render |
| `mode` | "sync" \| "wait" \| "popLayout" | `sync` (default) animates in/out together; `wait` defers entering until exit completes; `popLayout` removes exiting elements from layout to allow reflow |
| `custom` | any | Dynamic data passed to exiting components, read via `usePresenceData()` |
| `onExitComplete` | function | Fires when all exit animations finish |
| `root` | HTMLElement \| ShadowRoot | Root element for injecting `popLayout` styles. Defaults to `document.head`; set a `ShadowRoot` for use within shadow DOM |
| `propagate` | boolean | When `true`, child exit animations trigger even when this `AnimatePresence` exits a parent one |

## Notes

- All immediate children require unique, stable `key` props (avoid array indices).
- `AnimatePresence` must wrap the conditional logic; do not conditionally render `AnimatePresence` itself.
- Children can read exit state via `useIsPresent()` and `usePresence()` hooks.
- 15.0: while a child animates out, `AnimatePresence` automatically applies the `inert` attribute to it, so users can't focus or click it and assistive technology doesn't read it. Update tests that find or click an element while it exits (https://motion.dev/docs/react-upgrade-guide, fetched 2026-12-10).
- 15.0.3: exits finish when the last pending consumer unmounts (CHANGELOG 15.0.3: https://github.com/motiondivision/motion/blob/v15.0.3/CHANGELOG.md).

## Related

- [motion](./motion.md)
- [Reorder](./reorder.md)
