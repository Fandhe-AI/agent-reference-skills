---
source: https://tanstack.com/router/latest/docs/eslint/prefer-structural-sharing
---

# prefer-structural-sharing

Type-aware rule that asks for `structuralSharing: true` on `@tanstack/react-router` hooks whose `select` returns a new JSON-compatible object or array, which would otherwise be a new reference (and a re-render) on every router state update.

## Signature / Usage

```tsx
/* eslint "@tanstack/router/prefer-structural-sharing": "warn" */
import { useMatches, useSearch } from '@tanstack/react-router'

// Incorrect (when `defaultStructuralSharing` is not `true` on the router)
export function PostFiltersBad() {
  const filters = useSearch({
    from: '/posts',
    select: (search) => ({
      page: search.page,
      tag: search.tag,
    }),
  })

  const routeIds = useMatches({
    select: (matches) => matches.map((match) => match.routeId),
  })

  return (
    <div>
      {filters.page} - {routeIds.join('/')}
    </div>
  )
}

// Correct
export function PostFilters() {
  const filters = useSearch({
    from: '/posts',
    select: (search) => ({
      page: search.page,
      tag: search.tag,
    }),
    structuralSharing: true,
  })

  // Explicit opt-out is respected
  const routeIds = useMatches({
    select: (matches) => matches.map((match) => match.routeId),
    structuralSharing: false,
  })

  return (
    <div>
      {filters.page} - {routeIds.join('/')}
    </div>
  )
}
```

```tsx
import { createRouter } from '@tanstack/react-router'
import { routeTree } from './routeTree.gen'

// Or enable defaultStructuralSharing globally on your registered router:
export const router = createRouter({
  routeTree,
  defaultStructuralSharing: true,
})

declare module '@tanstack/react-router' {
  interface Register {
    router: typeof router
  }
}
```

## Notes

- Applies to `useRouterState`, `useMatch`, `useMatches`, `useParentMatches`, `useChildMatches`, `useLoaderData`, `useLoaderDeps`, `useParams`, `useSearch`, `useLocation`, `useRouteContext`, and the route-bound variants on `Route`, `RootRoute`, `LazyRoute` and `getRouteApi(...)`.
- Reports only when the router is not provably configured with `defaultStructuralSharing: true`, `structuralSharing` is not specified, and `select` returns a JSON-compatible value containing at least one structurally shareable object, array or tuple.
- Ignored: hooks called without `select` (covered by `no-unselected-router-state`), primitive-only selectors, and non-JSON-compatible return types (`Date`, `Map`, `Set`, `RegExp`, `Error`, `Promise`, functions, class instances, React elements, `any`, `unknown`).
- Requires type-aware linting (`parserOptions.projectService: true`); files without type information are skipped. Included in `flat/react-recommended-type-checked` and `react-recommended-type-checked`. Has suggestions; not auto-fixable.
- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/eslint/prefer-structural-sharing.md (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [eslint-plugin-router](./eslint-plugin-router.md)
- [no-unselected-router-state](./no-unselected-router-state.md)
