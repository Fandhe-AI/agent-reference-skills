# useNodesStore

Subscribes to the `nodesStore` of React Flow with a Zustand selector. New in v13: one of six hooks that replace the removed `useStore`. Returns { nodes, nodeLookup, parentLookup, nodesInitialized }.

## Signature / Usage

```ts
function useNodesStore(): NodesStore;
function useNodesStore<StateSlice>(selector: (state: NodesStore) => StateSlice): StateSlice;
```

### Example

Adapted (not in the official docs): `nodeLookup` / `edgeLookup` are `Map`s, so the count uses `.size` (the official example calls `Object.keys()` on the map and, for edges, reads a nonexistent `edgesLookup`).

```tsx
import { useNodesStore, type NodesStore } from '@xyflow/react';
export function NodeLookup() {
  const nodeLookup = useNodesStore((state: NodesStore) => state.nodeLookup);
  return (
    <div>
      <p>There are {nodeLookup.size} nodes in the flow.</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: NodesStore) => StateSlice` | Optional; omit to subscribe to the whole store |

### Returns

`StateSlice` (or the whole `NodesStore` when no selector is given)

## Notes

- No equality function argument any more: wrap the selector in `useShallow` (exported from `@xyflow/react`) or `useEqualSelector`.
- Use only when no dedicated hook fits; to read state on demand without subscribing use `useReactFlowStoreApi`.
- Source: https://reactflow.dev/api-reference/hooks/use-nodes-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useReactFlowStoreApi.md](./useReactFlowStoreApi.md)
- [useEqualSelector.md](./useEqualSelector.md)
- [useStore.md](./useStore.md)
