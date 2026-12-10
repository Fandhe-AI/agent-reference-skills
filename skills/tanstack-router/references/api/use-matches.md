---
source: https://tanstack.com/router/latest/docs/api/router/useMatchesHook
---

# useMatches

Retrieves the router's complete presented array of `RouteMatch` objects, regardless of the caller's position in the component tree. The returned array may include still-loading descendants or matches positioned below pending/error/not-found render boundaries.

## Signature / Usage

```tsx
import { useMatches } from '@tanstack/react-router'

function Component() {
  const matches = useMatches()
  // returns RouteMatch[]
}
```

```ts
useMatches(options?: { select?: (matches: RouteMatch[]) => TSelected; structuralSharing?: boolean })
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `select` | `(matches: RouteMatch[]) => TSelected` | Transforms the returned matches array; in React the result is compared with `===` (after `replaceEqualDeep` when structural sharing is enabled) |
| `structuralSharing` | `boolean` | Enables structural sharing (`replaceEqualDeep`) for the returned value, with or without `select` |

## Notes

- To access only parent or child matches, use `useParentMatches` / `useChildMatches` instead (out of scope for this reference set).
- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useMatches`, both when `select` is provided and when it is omitted.
- Source: https://tanstack.com/router/latest/docs/api/router/useMatchesHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [useMatch](./use-match.md)
- [useMatchRoute](./use-match-route.md)
