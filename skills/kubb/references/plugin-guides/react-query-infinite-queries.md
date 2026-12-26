# plugin-react-query: Infinite queries

## Signature / Usage

Generate `useInfiniteQuery` hooks for paginated endpoints, and stop once the last page arrives.

### Generate infinite hooks

Set [`infinite`](../plugins/plugin-react-query.md#infinite) next to `hooks: true`. Only operations with a query parameter named by `infinite.queryParam` get an infinite hook, which sends each page param as that parameter.

```typescript [kubb.config.ts]
pluginReactQuery({
  hooks: true,
  infinite: { queryParam: 'page', initialPageParam: 0, nextParam: 'pagination.next.cursor' },
})
```

```typescript [Generated]
// src/gen/hooks/useFindPetsByTagsInfinite.ts, shortened
return infiniteQueryOptions({
  queryKey,
  queryFn: ({ signal, pageParam }) => findPetsByTags({ ...config, query: { ...query, page: pageParam }, signal: config.signal ?? signal, throwOnError: true }).unwrap(),
  initialPageParam: 0,
  getNextPageParam: (lastPage) => lastPage?.['pagination']?.['next']?.['cursor'],
})
```

```typescript [Usage]
const { data, fetchNextPage, hasNextPage } = useFindPetsByTagsInfinite({ query: { tags: ['dog'] } })
```

- Give `initialPageParam` the type of the query parameter.
- The infinite key adds `infinite: true`, so it never shares a cache entry with the plain query.
- Add [`suspense: {}`](../plugins/plugin-react-query.md#suspense) to get `useFindPetsByTagsSuspenseInfinite`.

### Read the next page from the response

The generated `getNextPageParam` comes from the first of these options you set:

| Option                                                                                                          | Generated `getNextPageParam`                                                                |
| --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [`getNextPageParam`](../plugins/plugin-react-query.md#infinitegetnextpageparam) | Your function's source, copied as written. It cannot use variables from the config file.    |
| [`nextParam`](../plugins/plugin-react-query.md#infinitenextparam)               | Reads that path on the last page, such as `lastPage?.['pagination']?.['next']?.['cursor']`. |
| [`cursorParam`](../plugins/plugin-react-query.md#infinitecursorparam)           | Deprecated. Reads that top-level field.                                                     |
| None                                                                                                            | Counts pages up from `initialPageParam` until a page is an empty array.                     |

`getPreviousPageParam`, `previousParam`, and `cursorParam` set the previous page in the same order. With [`returnType: 'full'`](../plugins/plugin-react-query.md#returntype), the `nextParam` and `cursorParam` accessors read from `lastPage.data`.

### hasNextPage never turns false

Generation prints this warning when none of `getNextPageParam`, `nextParam`, or `cursorParam` is set and the response schema is not an array:

```text
findPetsByTags: the default infinite page params expect an array response and never end for this one. Set `infinite.getNextPageParam` (or `nextParam`) to read the next page from the response.
```

Set `nextParam` to the cursor path, or `getNextPageParam` to compute the next page. Setting only `previousParam` or `getPreviousPageParam` hides the warning, but the page count still never ends.

Next, see every [`infinite` option](../plugins/plugin-react-query.md#infinite), including `definePageParam` for a typed `getNextPageParam`.

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-react-query/guides/infinite-queries (`packages/plugin-react-query/docs/guides/infinite-queries.md` of `@kubb/plugin-react-query@5.14.14`, retrieved 2026-12-26)

## Related

- [react-query-calling-operations](./react-query-calling-operations.md)
- [react-query-query-keys](./react-query-query-keys.md)
- [plugin-react-query](../plugins/plugin-react-query.md)
