# useViewportStore

Subscribes to the `viewportStore` of React Flow with a Zustand selector. New in v13: one of six hooks that replace the removed `useStore`. Returns { paneDragging, transform, width, height }.

## Signature / Usage

```ts
function useViewportStore(): ViewportStore;
function useViewportStore<StateSlice>(selector: (state: ViewportStore) => StateSlice): StateSlice;
```

### Example

```tsx
import { useViewportStore } from '@xyflow/react';
export function ViewportLookup() {
  const transform = useViewportStore((state) => state.transform);
  return (
    <div>
      <p>Current viewport transform: {JSON.stringify(transform)}</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: ViewportStore) => StateSlice` | Optional; omit to subscribe to the whole store |

### Returns

`StateSlice` (or the whole `ViewportStore` when no selector is given)

## Notes

- No equality function argument any more: wrap the selector in `useShallow` (exported from `@xyflow/react`) or `useEqualSelector`.
- Use only when no dedicated hook fits; to read state on demand without subscribing use `useReactFlowStoreApi`.
- Source: https://reactflow.dev/api-reference/hooks/use-viewport-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useReactFlowStoreApi.md](./useReactFlowStoreApi.md)
- [useEqualSelector.md](./useEqualSelector.md)
- [useStore.md](./useStore.md)
