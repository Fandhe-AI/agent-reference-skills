---
source: https://raw.githubusercontent.com/TanStack/router/main/docs/router/api/router/useChildMatchesHook.md
---

# useChildMatches

Returns all child `RouteMatch` objects from the closest match down to the leaf-most match, excluding the current match itself.

## Signature / Usage

```tsx
import { useChildMatches } from '@tanstack/react-router'

function Component() {
  const childMatches = useChildMatches()
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `select` | `(matches: RouteMatch[]) => T` | Optional selector; in React the result is compared with `===` (after `replaceEqualDeep` when structural sharing is enabled) to control re-renders |
| `structuralSharing` | `boolean` | Enables structural sharing on the returned value |

## Notes

- Use `useMatch` to get the current match itself.
- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useChildMatches`, both when `select` is provided and when it is omitted.
- Source: https://tanstack.com/router/latest/docs/api/router/useChildMatchesHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [useMatch](./use-match.md)
- [useParentMatches](./use-parent-matches.md)
- [useMatches](./use-matches.md)
