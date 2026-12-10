# useConnectionStore

Subscribes to the `connectionStore` of React Flow with a Zustand selector. New in v13: one of six hooks that replace the removed `useStore`. Returns { connection, connectionClickStartHandle }.

## Signature / Usage

```ts
function useConnectionStore(): ConnectionStore;
function useConnectionStore<StateSlice>(selector: (state: ConnectionStore) => StateSlice): StateSlice;
```

### Example

```tsx
import { useConnectionStore } from '@xyflow/react';
export function NodeLookup() {
  const connection = useConnectionStore((state) => state.connection);
  return (
    <div>
      <p>Current connection: {JSON.stringify(connection)}</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: ConnectionStore) => StateSlice` | Optional; omit to subscribe to the whole store |

### Returns

`StateSlice` (or the whole `ConnectionStore` when no selector is given)

## Notes

- No equality function argument any more: wrap the selector in `useShallow` (exported from `@xyflow/react`) or `useEqualSelector`.
- Use only when no dedicated hook fits; to read state on demand without subscribing use `useReactFlowStoreApi`.
- Source: https://reactflow.dev/api-reference/hooks/use-connection-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useReactFlowStoreApi.md](./useReactFlowStoreApi.md)
- [useEqualSelector.md](./useEqualSelector.md)
- [useStore.md](./useStore.md)
