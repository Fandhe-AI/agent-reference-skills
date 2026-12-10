---
source: https://tanstack.com/router/latest/docs/eslint/no-unselected-router-state
---

# no-unselected-router-state

Requires `select` on the React router state hooks `useRouterState`, `useMatches`, `useChildMatches` and `useParentMatches` from `@tanstack/react-router`, which subscribe via `useSyncExternalStore`. Without `select`, the component can re-render whenever the subscribed router state or matches list changes, even if it does not use the changed data.

## Signature / Usage

```tsx
/* eslint "@tanstack/router/no-unselected-router-state": "warn" */
import { useMatches, useRouterState } from '@tanstack/react-router'

// Incorrect
export function HeaderBad() {
  const state = useRouterState()
  const matches = useMatches()

  return (
    <div>
      {state.location.pathname} ({matches.length})
    </div>
  )
}

// Correct
export function Header() {
  const pathname = useRouterState({
    select: (state) => state.location.pathname,
  })
  const matchCount = useMatches({
    select: (matches) => matches.length,
  })

  return (
    <div>
      {pathname} ({matchCount})
    </div>
  )
}
```

## Notes

- Applies only to `@tanstack/react-router`; hooks imported from `@tanstack/solid-router`, `@tanstack/vue-router` or other modules are ignored.
- Included in `flat/react-recommended` and `react-recommended`. Not fixable.
- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/eslint/no-unselected-router-state.md (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [eslint-plugin-router](./eslint-plugin-router.md)
- [prefer-structural-sharing](./prefer-structural-sharing.md)
- [useRouterState](./use-router-state.md)
