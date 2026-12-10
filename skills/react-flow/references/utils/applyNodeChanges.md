# applyNodeChanges

> **Removed in v13**: `applyNodeChanges` was removed in 13 (it is no longer exported from `@xyflow/react`). Use `changes.applyTo(nodes)` on the `NodeChangeset` received by `onNodesChange`.

## Signature

```typescript
// v12
applyNodeChanges(
  changes: NodeChange<NodeType>[],
  nodes: NodeType[]
): NodeType[]

// v13
changes.applyTo(nodes: NodeType[]): NodeType[]
```

## 使用例

Old API (v12):

```tsx
import { useState, useCallback } from 'react';
import { ReactFlow, applyNodeChanges } from '@xyflow/react';
export default function Flow() {
  const [nodes, setNodes] = useState([]);
  const [edges, setEdges] = useState([]);
  const onNodesChange = useCallback(
    (changes) => {
      setNodes((oldNodes) => applyNodeChanges(changes, oldNodes));
    },
    [setNodes],
  );
  return (
    <ReactFlow nodes={nodes} edges={edges} onNodesChange={onNodesChange} />
  );
}
```

New API (v13):

```tsx
import { useState, useCallback } from 'react';
import { ReactFlow } from '@xyflow/react';
export default function Flow() {
  const [nodes, setNodes] = useState([]);
  const [edges, setEdges] = useState([]);
  const onNodesChange = useCallback(
    (changes) => {
      setNodes((oldNodes) => changes.applyTo(oldNodes));
    },
    [setNodes],
  );
  return (
    <ReactFlow nodes={nodes} edges={edges} onNodesChange={onNodesChange} />
  );
}
```

## 注意点

- Migration (v12 → v13): `onNodesChange` now receives a `NodeChangeset` instead of an array; call `changes.applyTo(...)`. The standalone util is no longer exported. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/utils/apply-node-changes (fetched 2026-12-10)
- If you don't need custom behavior, `useNodesState` wraps `changes.applyTo()` and `useState` for you.
- See `NodeChangeset` for reading changes by type or by node and for editing a changeset before applying it.

## 関連

- [NodeChangeset](../types/NodeChangeset.md)
- [useNodesState](../hooks/useNodesState.md)
- [applyEdgeChanges.md](./applyEdgeChanges.md)
