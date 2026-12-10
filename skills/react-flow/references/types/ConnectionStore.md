# ConnectionStore

State slice returned by `useConnectionStore()`; for example to highlight nodes that are part of an active connection.

## Signature / Usage

```typescript
type ConnectionStore<NodeType extends Node = Node> = {
  connection: ConnectionState<InternalNode<NodeType>>;
  connectionClickStartHandle: (Pick<HandleBounds, "nodeId" | "id"> & Required<Pick<HandleBounds, "type">>) | null;
};
```

### Example

Adapted (not in the official docs): compares node ids (`fromNode.id` / `toNode?.id`) instead of the position objects `from` / `to`.

```tsx
import { useConnectionStore, type ConnectionStore, type NodeProps } from '@xyflow/react';

const nodeActiveSelector = (state: ConnectionStore, id: string) =>
  state.connection.inProgress ? state.connection.fromNode.id === id || state.connection.toNode?.id === id : true;

export function CustomNode({ id }: NodeProps) {
  const active = useConnectionStore(state => nodeActiveSelector(state, id));

  return (
    <div style={{ opacity: active ? 1 : 0.5 }}>
      <p>...</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `connection` | `ConnectionState<InternalNode<NodeType>>` | Current connection state |
| `connectionClickStartHandle` | `(Pick<HandleBounds, "nodeId" \| "id"> & Required<Pick<HandleBounds, "type">>) \| null` | Start handle of a click-to-connect interaction |

## Notes

- Corrected from the official docs: the API page's selector compares `state.connection.from` / `.to` (position objects) with a node `id`, which never matches, so every node would render as inactive during a connection. The example compares `fromNode.id` / `toNode?.id` instead.
- State shape of the store returned by `useConnectionStore()` (v13).
- Source: https://reactflow.dev/api-reference/types/connection-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
