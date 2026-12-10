---
source: https://raw.githubusercontent.com/TanStack/router/main/docs/router/api/router/useParentMatchesHook.md
---

# useParentMatches

Returns all parent `RouteMatch` objects from the root down to (but not including) the immediate parent of the current match.

## Signature / Usage

```tsx
import { useParentMatches } from '@tanstack/react-router'

function Component() {
  const parentMatches = useParentMatches()
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `select` | `(matches: RouteMatch[]) => T` | Optional selector to transform the matches array |
| `structuralSharing` | `boolean` | Enables structural sharing on the returned value |

## Notes

- Use `useMatch` to get the current match itself.
- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useParentMatches`, both when `select` is provided and when it is omitted.
- Source: https://tanstack.com/router/latest/docs/api/router/useParentMatchesHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [useMatch](./use-match.md)
- [useChildMatches](./use-child-matches.md)
- [useMatches](./use-matches.md)
