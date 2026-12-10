---
source: https://tanstack.com/router/latest/docs/framework/react/guide/render-optimizations
---

# Render Optimizations

TanStack Router preserves reference stability for unchanged URL/search state ("structural sharing") and supports fine-grained subscriptions via a `select` option on router-state hooks.

## Signature / Usage

```tsx
// component won't re-render when `bar` changes
const foo = Route.useSearch({ select: ({ foo }) => foo })
```

Structural sharing (prevents re-render when `select` returns a new object with unchanged fields):

```tsx
const router = createRouter({
  routeTree,
  defaultStructuralSharing: true,
})

const result = Route.useSearch({
  select: (search) => ({ foo: search.foo, hello: `hello ${search.foo}` }),
  structuralSharing: true,
})
```

For a route whose loader returns JSON-compatible data and reloads frequently, structural sharing can also be enabled directly on `useLoaderData`:

```tsx
const data = Route.useLoaderData({
  structuralSharing: true,
})
```

## Options / Props

| Name | Description |
|------|-------------|
| `select` (on `useSearch`, `useRouterState`, etc.) | Subscribe to only a derived subset of state; component re-renders only when the selected value changes |
| `structuralSharing` (per-hook) | In React, run `replaceEqualDeep` on the value returned by the hook (with or without `select`) so deeply equal values reuse the previous reference |
| `routerOptions.defaultStructuralSharing` | In React, enable structural sharing by default for hooks supporting `structuralSharing` (default `false`; not used by `@tanstack/solid-router`) |

## Notes

- In React, selector hooks compare the returned value with referential equality (`===`). Without structural sharing, a `select` that returns a new object every call causes re-renders even when the underlying values are unchanged.
- Hook-level structural sharing defaults to **off** (`defaultStructuralSharing: false`) for backward compatibility (may change in v2). It applies to `useLoaderData`, `useRouteContext`, `useSearch`, `useParams`, `useLoaderDeps`, `useMatch`, `useMatches`, `useParentMatches`, `useChildMatches`, `useLocation` and `useRouterState`, both when `select` is provided and when it is omitted.
- Core level (`@tanstack/router-core`): `search` (`location.search` / `match.search`), `params` while staying on a matched route, `loaderDeps` and `location.state` are structurally shared automatically. `loaderData` keeps its reference across navigations that do not reload the route, but when the loader runs again (`router.invalidate()`, `shouldReload` returning `true`, stale reload on re-entry, params / `loaderDeps` changes, or reloading the same URL) the new result is assigned directly without `replaceEqualDeep`. Route context (`beforeLoad` / `context`) is not structurally shared in core and is recreated on each navigation; with `structuralSharing: true` the React hook can preserve the `match.context` reference when its properties are equal (a `QueryClient` reference is compared with `===`).
- `replaceEqualDeep` only deep-compares plain objects and dense plain arrays. Non-plain values (class instances, `Date`, `Map`, `Set`, functions, deferred promises) are compared by reference only and never deep-merged. Getters on plain objects are invoked during comparison, and plain-object React elements or React Server Components can be traversed; pass `structuralSharing: false` for hooks returning those.
- TypeScript raises an error when a `select` callback returns functions or objects containing methods (such as `Date`, `Map`, `Set`, or class instances with methods) while structural sharing is enabled. The check does not reject every non-JSON type (e.g. `bigint`, `symbol`, class instances without methods) and does not run when `select` is omitted. With `defaultStructuralSharing: true`, set `structuralSharing: false` to opt out.
- In Solid (`@tanstack/solid-router`), match-based hooks and match list hooks always apply `replaceEqualDeep` inside `createMemo`, and `useLocation` / `useRouterState` apply it when `select` is provided; Solid has no `defaultStructuralSharing` or per-hook `structuralSharing` option.
- Source: https://github.com/TanStack/router/blob/release-2026-12-05-1858/docs/router/guide/render-optimizations.md (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [Data Loading](./data-loading.md)
