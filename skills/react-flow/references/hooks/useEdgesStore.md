# useEdgesStore

Subscribes to the `edgesStore` of React Flow with a Zustand selector. New in v13: one of six hooks that replace the removed `useStore`. Returns { edges, edgeLookup, connectionLookup }.

## Signature / Usage

```ts
function useEdgesStore(): EdgesStore;
function useEdgesStore<StateSlice>(selector: (state: EdgesStore) => StateSlice): StateSlice;
```

### Example

Adapted (not in the official docs): `nodeLookup` / `edgeLookup` are `Map`s, so the count uses `.size` (the official example calls `Object.keys()` on the map and, for edges, reads a nonexistent `edgesLookup`).

```tsx
import { useEdgesStore } from '@xyflow/react';
export function EdgeLookup() {
  const edgeLookup = useEdgesStore((state) => state.edgeLookup);
  return (
    <div>
      <p>There are {edgeLookup.size} edges in the flow.</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: EdgesStore) => StateSlice` | Optional; omit to subscribe to the whole store |

### Returns

`StateSlice` (or the whole `EdgesStore` when no selector is given)

## Notes

- No equality function argument any more: wrap the selector in `useShallow` (exported from `@xyflow/react`) or `useEqualSelector`.
- Use only when no dedicated hook fits; to read state on demand without subscribing use `useReactFlowStoreApi`.
- Source: https://reactflow.dev/api-reference/hooks/use-edges-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useReactFlowStoreApi.md](./useReactFlowStoreApi.md)
- [useEqualSelector.md](./useEqualSelector.md)
- [useStore.md](./useStore.md)
