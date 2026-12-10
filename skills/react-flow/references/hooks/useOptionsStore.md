# useOptionsStore

Subscribes to the `optionsStore` of React Flow with a Zustand selector. New in v13: one of six hooks that replace the removed `useStore`. Returns the shared settings and actions of the flow (`ReactFlowState`), e.g. `minZoom`, `nodesDraggable`.

## Signature / Usage

```ts
function useOptionsStore(): ReactFlowState;
function useOptionsStore<StateSlice>(selector: (state: ReactFlowState) => StateSlice): StateSlice;
```

### Example

```tsx
import { useOptionsStore } from '@xyflow/react';
export function OptionsLookup() {
  const minZoom = useOptionsStore((state) => state.minZoom);
  return (
    <div>
      <p>Current min zoom: {JSON.stringify(minZoom)}</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: ReactFlowState) => StateSlice` | Optional; omit to subscribe to the whole store |

### Returns

`StateSlice` (or the whole `ReactFlowState` when no selector is given)

## Notes

- No equality function argument any more: wrap the selector in `useShallow` (exported from `@xyflow/react`) or `useEqualSelector`.
- Use only when no dedicated hook fits; to read state on demand without subscribing use `useReactFlowStoreApi`.
- Source: https://reactflow.dev/api-reference/hooks/use-options-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useReactFlowStoreApi.md](./useReactFlowStoreApi.md)
- [useEqualSelector.md](./useEqualSelector.md)
- [useStore.md](./useStore.md)
