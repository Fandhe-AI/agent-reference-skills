# useBreakpoint

Used to read the current breakpoint and pick values for it.

## Signature / Usage

The `useBreakpoint` hook returns the name of the current breakpoint. The
`useBreakpointValue` hook returns the value for the current breakpoint.

```tsx
import { useBreakpoint, useBreakpointValue } from "@chakra-ui/react"
```

```tsx
const breakpoint = useBreakpoint()
const columns = useBreakpointValue({ base: 1, md: 2, lg: 4 })
```

> For styles, use [responsive style props](../styling/concepts/responsive-design.md)
> instead. These hooks are for values you need in JavaScript.

### Demo

```tsx
"use client"

import { Code, Text, useBreakpoint } from "@chakra-ui/react"

export const UseBreakpointBasic = () => {
  const breakpoint = useBreakpoint()

  return (
    <Text textStyle="sm">
      Current breakpoint: <Code>{breakpoint}</Code>
    </Text>
  )
}
```

### Examples

#### Responsive value

Pass an object with a value for each breakpoint. The value for the largest
matching breakpoint is returned.

```tsx
"use client"

import { Center, SimpleGrid, useBreakpointValue } from "@chakra-ui/react"

export const UseBreakpointValue = () => {
  const columns = useBreakpointValue({ base: 1, md: 2, lg: 4 })

  return (
    <SimpleGrid columns={columns} gap="2" width="full">
      {Array.from({ length: 4 }, (_, index) => (
        <Center key={index} h="16" bg="bg.muted" rounded="l2" textStyle="sm">
          {columns} {columns === 1 ? "column" : "columns"}
        </Center>
      ))}
    </SimpleGrid>
  )
}
```

You can also pass an array, with one value per breakpoint starting from `base`.

```tsx
const columns = useBreakpointValue([1, 2, 3, 4])
```

#### Specific breakpoints

Use the `breakpoints` option to only check some breakpoints.

```tsx
const breakpoint = useBreakpoint({ breakpoints: ["base", "md", "lg"] })
```

#### Server-side rendering

On the server, the hooks return the `fallback` breakpoint, which is `"base"` by
default. Set `ssr` to `false` to read the breakpoint on the first client render.

```tsx
const breakpoint = useBreakpoint({ fallback: "md" })
const columns = useBreakpointValue({ base: 1, lg: 4 }, { ssr: false })
```

## Options / Props

`useBreakpointValue` takes these as its second argument, except `breakpoints`.

| Option        | Type                        | Default  | Description                                |
| ------------- | --------------------------- | -------- | ------------------------------------------ |
| `fallback`    | `BreakpointName`            | `"base"` | The breakpoint to use on the server        |
| `ssr`         | `boolean`                   | `true`   | Wait for the client to read the breakpoint |
| `getWindow`   | `() => Window \| undefined` |          | Returns the `window` to use                |
| `breakpoints` | `BreakpointName[]`          |          | The breakpoints to check                   |

See [breakpoints](../theming/design-tokens/breakpoints.md) for the default breakpoint names
and sizes.

## Notes

- `useBreakpoint` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-breakpoint.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-breakpoint.mdx (published at https://chakra-ui.com/docs/utilities/use-breakpoint, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-breakpoint-basic.tsx, https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-breakpoint-value.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useMediaQuery](./use-media-query.md)
- [Responsive Design](../styling/concepts/responsive-design.md)
