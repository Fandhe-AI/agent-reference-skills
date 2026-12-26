# useMediaQuery

Used to check if CSS media queries match.

## Signature / Usage

The `useMediaQuery` hook takes a list of media queries and returns whether each
one matches. It updates when they change.

```tsx
import { useMediaQuery } from "@chakra-ui/react"
```

```tsx
const [isWide, prefersDark] = useMediaQuery([
  "(min-width: 768px)",
  "(prefers-color-scheme: dark)",
])
```

> For styles, use [responsive style props](../styling/concepts/responsive-design.md)
> instead. This hook is for values you need in JavaScript.

### Demo

```tsx
"use client"

import { Badge, HStack, Stack, Text, useMediaQuery } from "@chakra-ui/react"

export const UseMediaQueryBasic = () => {
  const [isWide, prefersReducedMotion] = useMediaQuery([
    "(min-width: 768px)",
    "(prefers-reduced-motion: reduce)",
  ])

  return (
    <Stack textStyle="sm">
      <HStack>
        <Text>Wider than 768px</Text>
        <Badge>{String(isWide)}</Badge>
      </HStack>
      <HStack>
        <Text>Prefers reduced motion</Text>
        <Badge>{String(prefersReducedMotion)}</Badge>
      </HStack>
    </Stack>
  )
}
```

### Examples

#### Server-side rendering

On the server, each query returns its `fallback` value, or `false`. Set `ssr` to
`false` to check the queries on the first client render.

```tsx
const [isWide] = useMediaQuery(["(min-width: 768px)"], {
  fallback: [true],
  ssr: false,
})
```

## Options / Props

| Option      | Type                        | Default | Description                              |
| ----------- | --------------------------- | ------- | ---------------------------------------- |
| `fallback`  | `boolean[]`                 | `[]`    | The values to use on the server          |
| `ssr`       | `boolean`                   | `true`  | Wait for the client to check the queries |
| `getWindow` | `() => Window \| undefined` |         | Returns the `window` to use              |

## Notes

- `useMediaQuery` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-media-query.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-media-query.mdx (published at https://chakra-ui.com/docs/utilities/use-media-query, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-media-query-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useBreakpoint](./use-breakpoint.md)
- [Responsive Design](../styling/concepts/responsive-design.md)
