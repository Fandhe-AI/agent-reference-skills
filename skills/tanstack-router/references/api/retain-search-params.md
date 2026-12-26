---
source: https://tanstack.com/router/latest/docs/api/router/retainSearchParamsFunction
---

# retainSearchParams

A search middleware that retains search params across navigations.

## Signature / Usage

```tsx
import { createRootRoute, retainSearchParams } from '@tanstack/react-router'

export const Route = createRootRoute({
  validateSearch: searchSchema,
  search: {
    middlewares: [retainSearchParams(['rootValue'])],
  },
})
```

```ts
retainSearchParams(true | string[])
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `true` | `boolean` | Retains all search params |
| `string[]` | `string[]` | Retains only the specified search param keys |

## Notes

- Configured inside a route's `search.middlewares` array; can be applied at the root route or any file route.
- Since `@tanstack/router-core` 1.173.0 (`@tanstack/react-router` 1.172.0), listing a key in `retainSearchParams` is a type error in every TypeScript version when neither the route nor its parents define a search schema. Using it on a route that inherits its search params from a parent, without its own `validateSearch`, type-checks. Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/packages/router-core/CHANGELOG.md (1.173.0)

## Related

- [stripSearchParams](./strip-search-params.md)
- [useSearch](./use-search.md)
