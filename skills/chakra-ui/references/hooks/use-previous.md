# usePrevious

Used to get the previous value of a state or prop.

## Signature / Usage

The `usePrevious` hook returns the value from before the last change. It returns
`undefined` until the value changes.

```tsx
import { usePrevious } from "@chakra-ui/react"
```

```tsx
const [count, setCount] = useState(0)
const previous = usePrevious(count)
```

### Demo

```tsx
"use client"

import { Button, HStack, Stack, Text, usePrevious } from "@chakra-ui/react"
import { useState } from "react"

export const UsePreviousBasic = () => {
  const [count, setCount] = useState(0)
  const previous = usePrevious(count)

  return (
    <Stack align="flex-start" textStyle="sm">
      <HStack gap="4">
        <Text>Current: {count}</Text>
        <Text color="fg.muted">Previous: {previous ?? "none"}</Text>
      </HStack>
      <Button size="sm" variant="outline" onClick={() => setCount(count + 1)}>
        Increment
      </Button>
    </Stack>
  )
}
```

## Notes

- `usePrevious` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-previous.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-previous.mdx (published at https://chakra-ui.com/docs/utilities/use-previous, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-previous-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useUpdateEffect](./use-update-effect.md)
