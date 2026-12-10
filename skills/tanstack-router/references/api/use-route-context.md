---
source: https://tanstack.com/router/latest/docs/api/router/useRouteContextHook
---

# useRouteContext

Returns the current context for the current route.

## Signature / Usage

```tsx
import { useRouteContext } from '@tanstack/react-router'

function Component() {
  const context = useRouteContext({ from: '/posts/$postId' })

  const selected = useRouteContext({
    from: '/posts/$postId',
    select: (context) => context.postId,
  })
}
```

```ts
useRouteContext(options: { from: string; select?: (context: RouteContext) => TSelected; structuralSharing?: boolean })
```

## Options / Props

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `from` | `string` | Yes | RouteID to match the route context from |
| `select` | `(context: RouteContext) => TSelected` | No | Transforms the returned context object; in React the result is compared with `===` (after `replaceEqualDeep` when structural sharing is enabled) |
| `structuralSharing` | `boolean` | No | Enables structural sharing (`replaceEqualDeep`) for the returned value, with or without `select` |

## Notes

- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useRouteContext`, both when `select` is provided and when it is omitted.
- Because `@tanstack/router-core` creates a new `match.context` object on each navigation, `structuralSharing: true` (or `defaultStructuralSharing: true` on the router) can preserve the `match.context` reference when its properties remain equal (including unchanged references such as a `QueryClient`). Set `structuralSharing: false` to opt out (TypeScript requires it when `defaultStructuralSharing: true` and `select` returns functions or objects with methods). In Solid, `useRouteContext` always applies `replaceEqualDeep` and does not accept this option.
- Source: https://tanstack.com/router/latest/docs/api/router/useRouteContextHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [createRootRouteWithContext](./create-root-route-with-context.md)
- [useMatch](./use-match.md)
