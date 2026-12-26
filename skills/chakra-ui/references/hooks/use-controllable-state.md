# useControllableState

Used to build components that can be controlled or uncontrolled.

## Signature / Usage

The `useControllableState` hook works like `useState`, but the parent can
control the value. Chakra components use it to support both `value` and
`defaultValue`.

```tsx
import { useControllableState } from "@chakra-ui/react"
```

```tsx
const [value, setValue] = useControllableState({
  value: props.value,
  defaultValue: props.defaultValue,
  onChange: props.onValueChange,
})
```

When `value` is set, the parent controls it and `setValue` only calls
`onChange`. Otherwise the hook keeps its own state.

### Demo

```tsx
"use client"

import {
  HStack,
  IconButton,
  Stack,
  Text,
  useControllableState,
} from "@chakra-ui/react"
import { useState } from "react"
import { LuMinus, LuPlus } from "react-icons/lu"

interface CounterProps {
  value?: number
  defaultValue?: number
  onValueChange?: (value: number) => void
}

const Counter = (props: CounterProps) => {
  const [count, setCount] = useControllableState({
    value: props.value,
    defaultValue: props.defaultValue ?? 0,
    onChange: props.onValueChange,
  })

  return (
    <HStack>
      <IconButton
        aria-label="Decrease"
        size="xs"
        variant="outline"
        onClick={() => setCount((prev) => prev - 1)}
      >
        <LuMinus />
      </IconButton>
      <Text minW="8" textAlign="center">
        {count}
      </Text>
      <IconButton
        aria-label="Increase"
        size="xs"
        variant="outline"
        onClick={() => setCount((prev) => prev + 1)}
      >
        <LuPlus />
      </IconButton>
    </HStack>
  )
}

export const UseControllableStateBasic = () => {
  const [value, setValue] = useState(10)

  return (
    <Stack gap="4" textStyle="sm">
      <Stack gap="1">
        <Text color="fg.muted">Uncontrolled</Text>
        <Counter defaultValue={0} />
      </Stack>
      <Stack gap="1">
        <Text color="fg.muted">Controlled (parent value: {value})</Text>
        <Counter value={value} onValueChange={setValue} />
      </Stack>
    </Stack>
  )
}
```

## Options / Props

| Option         | Type                            | Description                                                    |
| -------------- | ------------------------------- | -------------------------------------------------------------- |
| `value`        | `T`                             | The controlled value                                           |
| `defaultValue` | `T \| (() => T)`                | The initial value when uncontrolled                            |
| `onChange`     | `(value: T) => void`            | Called with the new value                                      |
| `shouldUpdate` | `(prev: T, next: T) => boolean` | Return `false` to skip an update. Defaults to `prev !== next`. |

### Return value

A `[value, setValue]` pair, like `useState`.

## Notes

- `useControllableState` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-controllable-state.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-controllable-state.mdx (published at https://chakra-ui.com/docs/utilities/use-controllable-state, fetched 2026-12-26).
- Demo code is verbatim from https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/compositions/src/examples/use-controllable-state-basic.tsx (added after the 3.38.0 tag, fetched 2026-12-26).

## Related

- [useDisclosure](./use-disclosure.md)
