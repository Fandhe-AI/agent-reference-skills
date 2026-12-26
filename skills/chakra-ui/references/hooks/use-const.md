# useConst

Used to create a value once and keep it for every render.

## Signature / Usage

The `useConst` hook creates a value on the first render and returns the same
value after that. Unlike `useMemo`, it never recomputes it.

```tsx
import { useConst } from "@chakra-ui/react"
```

```tsx
const store = useConst(() => createStore())
```

### Demo

```tsx
"use client"

import { Button, Stack, Text, useConst } from "@chakra-ui/react"
import { useState } from "react"

export const UseConstBasic = () => {
  const [renders, setRenders] = useState(1)
  const createdOnRender = useConst(() => renders)

  return (
    <Stack align="flex-start" textStyle="sm">
      <Text>Value created on render {createdOnRender}</Text>
      <Text color="fg.muted">Rendered {renders} times</Text>
      <Button
        size="sm"
        variant="outline"
        onClick={() => setRenders(renders + 1)}
      >
        Re-render
      </Button>
    </Stack>
  )
}
```

## Notes

- `useConst` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-const.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-const.mdx (published at https://chakra-ui.com/docs/utilities/use-const, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-const-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useCallbackRef](./use-callback-ref.md)
