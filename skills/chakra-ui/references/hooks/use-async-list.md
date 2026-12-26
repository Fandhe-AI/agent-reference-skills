# useAsyncList

Used to load, filter, and paginate a list of items.

## Signature / Usage

The `useAsyncList` hook loads items with your `load` function and tracks the
loading state, errors, and pages.

```tsx
import { useAsyncList } from "@chakra-ui/react"
```

```tsx
const list = useAsyncList({
  async load({ signal, cursor }) {
    const res = await fetch(`/api/items?cursor=${cursor ?? ""}`, { signal })
    const json = await res.json()
    return { items: json.items, cursor: json.next }
  },
})
```

Return the items, or an object with `items` and the `cursor` for the next page.
Leave out `cursor` when there are no more pages.

### Demo

```tsx
"use client"

import { Button, Spinner, Stack, Text, useAsyncList } from "@chakra-ui/react"

const fruits = [
  "Apple",
  "Banana",
  "Cherry",
  "Grape",
  "Kiwi",
  "Lemon",
  "Mango",
  "Orange",
  "Peach",
  "Pear",
  "Plum",
  "Strawberry",
]

const PAGE_SIZE = 4

export const UseAsyncListBasic = () => {
  const list = useAsyncList<string, number>({
    async load({ cursor = 0 }) {
      await new Promise((resolve) => setTimeout(resolve, 600))
      const next = cursor + PAGE_SIZE
      return {
        items: fruits.slice(cursor, next),
        cursor: next < fruits.length ? next : undefined,
      }
    },
  })

  return (
    <Stack align="flex-start" gap="1" textStyle="sm">
      {list.items.map((item) => (
        <Text key={item}>{item}</Text>
      ))}
      {list.loading ? (
        <Spinner size="sm" />
      ) : list.hasMore ? (
        <Button size="xs" variant="outline" mt="2" onClick={list.loadMore}>
          Load more
        </Button>
      ) : null}
    </Stack>
  )
}
```

### Examples

#### Filtering

Use the `filterText` option to load items that match a search. Changing it loads
the first page again.

```tsx
const [query, setQuery] = useState("")
const list = useAsyncList({ filterText: query, load })
```

#### Dependencies

Use the `dependencies` option to reload the list when other values change, like
the selected tab.

```tsx
const list = useAsyncList({ dependencies: [tab], load })
```

## Options / Props

| Option         | Description                                        |
| -------------- | -------------------------------------------------- |
| `load`         | Loads the items for the current filter and cursor. |
| `filterText`   | The text to filter by. Defaults to `""`.           |
| `dependencies` | Values that reload the list when they change.      |

### Return value

| Value      | Description                             |
| ---------- | --------------------------------------- |
| `items`    | The items loaded so far.                |
| `loading`  | Whether a load is running.              |
| `empty`    | Whether there are no items.             |
| `error`    | The error from the latest load, if any. |
| `cursor`   | Where the next page starts.             |
| `hasMore`  | Whether there are more pages.           |
| `loadMore` | Loads the next page and adds its items. |
| `reload`   | Loads the first page again.             |
| `abort`    | Cancels the running load.               |

## Notes

- In 3.38.0 (read from the source at the tag), providing `load` after it was omitted does not by itself start a load: the loading effect depends on `filterText`, `dependencies` and `reload()`. A change to this is on `main` and unreleased.
- `fetch` does not reject on HTTP error statuses, and the official `load` snippet does not check `res.ok`. Throw from `load` on a non-OK response so that `error` is set (the hook stores what `load` rejects with).
- `useAsyncList` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-async-list.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-async-list.mdx (published at https://chakra-ui.com/docs/utilities/use-async-list, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-async-list-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useControllableState](./use-controllable-state.md)
- [Combobox](../components/collections/combobox.md)
