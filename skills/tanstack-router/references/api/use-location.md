---
source: https://tanstack.com/router/latest/docs/api/router/useLocationHook
---

# useLocation

Returns the current `location` object. Useful for performing a side effect whenever the current location changes.

## Signature / Usage

```tsx
import { useLocation } from '@tanstack/react-router'

function Component() {
  const location = useLocation()

  const pathname = useLocation({
    select: (location) => location.pathname,
  })
}
```

```ts
useLocation(options?: { select?: (state: ParsedLocationType) => TSelected; structuralSharing?: boolean })
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `select` | `(state: ParsedLocationType) => TSelected` | Transforms the returned location object (optional); in React the result is compared with `===` (after `replaceEqualDeep` when structural sharing is enabled) |
| `structuralSharing` | `boolean` | Enables structural sharing (`replaceEqualDeep`) for the returned value, with or without `select` |

## Notes

- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useLocation`, both when `select` is provided and when it is omitted.
- Source: https://tanstack.com/router/latest/docs/api/router/useLocationHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [ParsedLocation](./parsed-location.md)
- [useRouterState](./use-router-state.md)
