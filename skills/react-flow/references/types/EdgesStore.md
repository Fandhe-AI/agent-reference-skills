# EdgesStore

State slice returned by `useEdgesStore()`: lookups for edges by id and connections by node id.

## Signature / Usage

```typescript
type EdgesStore<EdgeType extends Edge = Edge> = {
  edges: EdgeType[];
  edgeLookup: EdgeLookup<EdgeType>;
  connectionLookup: ConnectionLookup;
};
```

### Example

```tsx
import { useEdgesStore, type EdgesStore } from '@xyflow/react';

const edgeCountSelector = (state: EdgesStore) => state.edges.length

export function EdgesInspector() {
  const count = useEdgesStore(edgeCountSelector);

  return (
    <div>
      <p>There are {count} total edges</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `edges` | `EdgeType[]` | Edges array |
| `edgeLookup` | `EdgeLookup<EdgeType>` | Edges by id |
| `connectionLookup` | `ConnectionLookup` | Connections by node id |

## Notes

- State shape of the store returned by `useEdgesStore()` (v13). Lookups are `Map`s.
- Source: https://reactflow.dev/api-reference/types/edges-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
