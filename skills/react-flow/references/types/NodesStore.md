# NodesStore

State slice returned by `useNodesStore()`: the `nodes` array plus lookups of internal nodes by id and of child nodes by parent id.

## Signature / Usage

```typescript
type NodesStore<NodeType extends Node = Node> = {
  nodes: NodeType[];
  nodeLookup: NodeLookup<InternalNode<NodeType>>;
  parentLookup: ParentLookup<InternalNode<NodeType>>;
  nodesInitialized: boolean;
};
```

### Example

```tsx
import { useNodesStore, type NodesStore } from '@xyflow/react';

const nodeCountSelector = (state: NodesStore) => state.nodes.length;

export function NodesInspector() {
  const count = useNodesStore(nodeCountSelector);

  return (
    <div>
      <p>There are {count} total nodes</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `nodes` | `NodeType[]` | Nodes array |
| `nodeLookup` | `NodeLookup<InternalNode<NodeType>>` | Internal nodes by id |
| `parentLookup` | `ParentLookup<InternalNode<NodeType>>` | Child nodes by parent id |
| `nodesInitialized` | `boolean` | Whether all nodes have been measured |

## Notes

- State shape of the store returned by `useNodesStore()` (v13). Lookups are `Map`s.
- Source: https://reactflow.dev/api-reference/types/nodes-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
