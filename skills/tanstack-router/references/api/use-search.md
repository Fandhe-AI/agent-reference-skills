---
source: https://tanstack.com/router/latest/docs/api/router/useSearchHook
---

# useSearch

Returns the current search query parameters as an object for the current location.

## Signature / Usage

```tsx
import { useSearch } from '@tanstack/react-router'

function Component() {
  const search = useSearch({ from: '/posts/$postId' })

  const selected = useSearch({
    from: '/posts/$postId',
    select: (search) => search.postView,
  })
}
```

```ts
useSearch(options: UseSearchOptions): SearchObject | TSelected | undefined
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `from` | `string` | — | RouteID to match the search params from (required when `strict: true`) |
| `strict` | `boolean` | `true` | When `false`, loosens types to `Partial<FullSearchSchema>` |
| `shouldThrow` | `boolean` | `true` | When `false`, returns `undefined` if no match |
| `select` | `(search) => TSelected` | — | Transforms the returned search object |
| `structuralSharing` | `boolean` | — | Enables structural sharing (`replaceEqualDeep`) for the returned value, with or without `select` |

## Notes

- In React, configures whether structural sharing (`replaceEqualDeep`) is enabled for the value returned by `useSearch`, both when `select` is provided and when it is omitted.
- Source: https://tanstack.com/router/latest/docs/api/router/useSearchHook (pinned release-2026-12-05-1858, retrieved 2026-12-10)

## Related

- [useParams](./use-params.md)
- [useLoaderDeps](./use-loader-deps.md)
