---
source: https://tanstack.com/query/latest/docs/reference/QueriesObserver
---

# QueriesObserver

The `QueriesObserver` enables monitoring of multiple queries simultaneously, allowing developers to subscribe to state changes across several query operations.

## Signature / Usage

```tsx
const observer = new QueriesObserver(queryClient, [
  { queryKey: ['post', 1], queryFn: fetchPost },
  { queryKey: ['post', 2], queryFn: fetchPost },
])

const unsubscribe = observer.subscribe((result) => {
  console.log(result)
})
```

## Methods

| Name | Description |
|------|-------------|
| `subscribe(callback)` | Registers a callback function that executes when query results change. Returns an unsubscribe function to terminate the subscription |

## Notes

- The options for the `QueriesObserver` are exactly the same as those of `useQueries`
- When the queries passed to `getOptimisticResult` match the observed ones, those results also become the current result, so a later `setQueries` call with the same queries does not notify listeners about them
- Source: https://raw.githubusercontent.com/TanStack/query/release-2026-12-08-0832/docs/framework/react/reference/classes/QueriesObserver.md (tag `release-2026-12-08-0832`, fetched 2026-12-10)

## Related

- [useQueries](./use-queries.md)
- [QueryObserver](./query-observer.md)
