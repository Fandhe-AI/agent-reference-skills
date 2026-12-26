# useElementRect

Used to track the size and position of an element.

## Signature / Usage

The `useElementRect` hook returns a `ref` and the element's size and position.
It updates when the element resizes.

```tsx
import { useElementRect } from "@chakra-ui/react"
```

```tsx
const { ref, rect } = useElementRect()

return <Box ref={ref}>Width: {rect?.width}</Box>
```

`rect` is `null` until the element is measured.

### Demo

```tsx
"use client"

import { Box, Text, useElementRect } from "@chakra-ui/react"

export const UseElementRectBasic = () => {
  const { ref, rect } = useElementRect()

  return (
    <Box
      ref={ref}
      resize="horizontal"
      overflow="auto"
      width="64"
      minWidth="40"
      maxWidth="full"
      padding="4"
      borderWidth="1px"
      rounded="l2"
      textStyle="sm"
    >
      <Text>Drag the corner to resize.</Text>
      <Text color="fg.muted">
        {rect
          ? `${Math.round(rect.width)} × ${Math.round(rect.height)}`
          : "Measuring…"}
      </Text>
    </Box>
  )
}
```

## Options / Props

### Return value

| Value  | Type                             | Description                         |
| ------ | -------------------------------- | ----------------------------------- |
| `ref`  | `RefObject<HTMLElement \| null>` | Attach it to the element to measure |
| `rect` | `DOMRect \| null`                | The element's size and position     |

## Notes

- `useElementRect` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-element-rect.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-element-rect.mdx (published at https://chakra-ui.com/docs/utilities/use-element-rect, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-element-rect-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useMediaQuery](./use-media-query.md)
