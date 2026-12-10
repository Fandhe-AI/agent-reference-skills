---
source: https://tanstack.com/router/latest/docs/api/router/useLoaderDataHook
---

# useLoaderData

Returns the loader data from the closest `RouteMatch` in the component tree.

## Signature / Usage

```tsx
import { useLoaderData } from '@tanstack/react-router'

function Component() {
  const loaderData = useLoaderData({ from: '/posts/$postId' })
  //     ^? { postId: string, body: string, ... }
}
```

```ts
useLoaderData(options?: {
  from?: string
  strict?: boolean
  select?: (loaderData: TLoaderData) => TSelected
  structuralSharing?: boolean
})
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `from` | `string` | — | Route identifier of the closest parent match (recommended for type safety) |
| `strict` | `boolean` | `true` | When `false`, loosens types and ignores `from` |
| `select` | `(loaderData) => TSelected` | — | Filters loader data; in React the result is compared with `===` (after `replaceEqualDeep` when structural sharing is enabled) to trigger re-render |
| `structuralSharing` | `boolean` | — | Enables structural sharing (`replaceEqualDeep`) for the returned value, with or without `select` |

## Notes

- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useLoaderData`, both when `select` is provided and when it is omitted.
- `@tanstack/router-core` preserves `loaderData` by reference across navigations that do not reload the route (for example, changing a search parameter that is not part of `loaderDeps`), but assigns the new loader result directly when the loader runs again (`router.invalidate()`, `shouldReload` returning `true`, stale reload on re-entry, params / `loaderDeps` changes, or reloading the same URL). `structuralSharing: true` (or `defaultStructuralSharing: true`) stabilizes JSON-compatible `loaderData` across reloads. In Solid, `useLoaderData` always applies `replaceEqualDeep` and does not accept this option.
- `replaceEqualDeep` only deep-compares plain objects and dense plain arrays; non-plain values (`Date`, `Map`, `Set`, deferred promises, class instances, functions) are compared by reference only. Getters on plain objects are invoked during comparison. When `select` is omitted, TypeScript does not validate the returned type; set `structuralSharing: false` to opt out when `defaultStructuralSharing: true`.
- Source: https://tanstack.com/router/latest/docs/api/router/useLoaderDataHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [useLoaderDeps](./use-loader-deps.md)
- [useMatch](./use-match.md)
