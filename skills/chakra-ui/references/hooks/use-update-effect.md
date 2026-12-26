# useUpdateEffect

Used to run an effect on updates, but not on mount.

## Signature / Usage

The `useUpdateEffect` hook works like `useEffect`, but skips the first render.

```tsx
import { useUpdateEffect } from "@chakra-ui/react"
```

```tsx
useUpdateEffect(() => {
  saveSettings(settings)
}, [settings])
```

### Demo

```tsx
"use client"

import { Button, Stack, Text, useUpdateEffect } from "@chakra-ui/react"
import { useState } from "react"

export const UseUpdateEffectBasic = () => {
  const [count, setCount] = useState(0)
  const [updates, setUpdates] = useState(0)

  useUpdateEffect(() => {
    setUpdates((prev) => prev + 1)
  }, [count])

  return (
    <Stack align="flex-start" textStyle="sm">
      <Text>Count: {count}</Text>
      <Text color="fg.muted">Effect ran {updates} times (not on mount)</Text>
      <Button size="sm" variant="outline" onClick={() => setCount(count + 1)}>
        Increment
      </Button>
    </Stack>
  )
}
```

## Notes

- `useUpdateEffect` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-update-effect.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-update-effect.mdx (published at https://chakra-ui.com/docs/utilities/use-update-effect, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-update-effect-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [usePrevious](./use-previous.md)
