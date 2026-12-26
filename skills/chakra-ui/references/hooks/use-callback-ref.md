# useCallbackRef

Used to keep a function stable while it reads the latest values.

## Signature / Usage

The `useCallbackRef` hook returns a function that never changes, but always
calls your latest callback. It works like React's `useEffectEvent`.

```tsx
import { useCallbackRef } from "@chakra-ui/react"
```

```tsx
const onTick = useCallbackRef(() => {
  console.log(count)
})

useEffect(() => {
  const id = setInterval(onTick, 1000)
  return () => clearInterval(id)
}, [onTick])
```

The interval starts once, and `onTick` still logs the latest `count`.

> Call it in event handlers and effects, not during render.

## Notes

- `useCallbackRef` is exported from `@chakra-ui/react` 3.38.0 (checked in `packages/react/src/hooks/use-callback-ref.ts` at commit `f0387b6e8`).
- Source: https://github.com/chakra-ui/chakra-ui/blob/ad10f4a83ef851bfae52db67787a070c95ba4ed6/apps/www/content/docs/utilities/use-callback-ref.mdx (published at https://chakra-ui.com/docs/utilities/use-callback-ref, fetched 2026-12-26).

## Related

- [useControllableState](./use-controllable-state.md)
