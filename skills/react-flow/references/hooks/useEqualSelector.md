# useEqualSelector

Wraps a selector with a custom equality check so a store hook only re-renders when the selected value is not equal to the previous one. Use it where the removed `equalityFn` argument of `useStore` was used. New in v13.

## Signature / Usage

```ts
useEqualSelector<S, U>(
  selector: (state: S) => U,
  isEqual: (a: U, b: U) => boolean
): (state: S) => U
```

### Example

```tsx
import { useEqualSelector, useNodesStore } from '@xyflow/react';

const selectedNodes = useNodesStore(useEqualSelector(nodesSelector, areEqual));
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: S) => U` | Selector that extracts a slice of store state |
| `isEqual` | `(a: U, b: U) => boolean` | Returns `true` when the previous and next slice are equal |

### Returns

`(state: S) => U` — a selector to pass to a `use...Store` hook

## Notes

- For plain shallow comparison use the exported `useShallow` instead: `useOptionsStore(useShallow((s) => ({ minZoom: s.minZoom, maxZoom: s.maxZoom })))`.
- Source: https://reactflow.dev/api-reference/hooks/use-equal-selector (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0); https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10)

## Related

- [useNodesStore.md](./useNodesStore.md)
- [useOptionsStore.md](./useOptionsStore.md)
- [useStore.md](./useStore.md)
