# ConnectionStore

State slice returned by `useConnectionStore()`; for example to highlight nodes that are part of an active connection.

## 型定義

```typescript
type ConnectionStore = {
  connection: ConnectionState<InternalNode<NodeType>>;
  connectionClickStartHandle: (Pick<HandleBounds, "nodeId" | "id"> & Required<Pick<HandleBounds, "type">>) | null;
};
```

## プロパティ

| Name | Type | Description |
|------|------|-------------|
| `connection` | `ConnectionState<InternalNode<NodeType>>` | Current connection state |
| `connectionClickStartHandle` | `(Pick<HandleBounds, "nodeId" \| "id"> & Required<Pick<HandleBounds, "type">>) \| null` | Start handle of a click-to-connect interaction |

## 使用例

```tsx
import { useConnectionStore, type ConnectionStore, type NodeProps } from '@xyflow/react';

const nodeActiveSelector = (state: ConnectionStore, id: string) =>
  state.connection.inProgress ? state.connection.from === id || state.connection.to === id : true;

export function CustomNode({ id }: NodeProps) {
  const active = useConnectionStore(state => nodeActiveSelector(state, id));

  return (
    <div style={{ opacity: active ? 1 : 0.5 }}>
      <p>...</p>
    </div>
  );
}
```

## 注意点

- The official example's selector compares `state.connection.from` / `.to` (positions) with a node `id`; `fromNode` / `toNode` hold the nodes. Kept verbatim from the API page.
- State shape of the store returned by `useConnectionStore()` (v13). Lookups are `Map`s.
- Source: https://reactflow.dev/api-reference/types/connection-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## 関連

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
