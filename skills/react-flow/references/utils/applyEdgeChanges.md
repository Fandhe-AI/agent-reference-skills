# applyEdgeChanges

> **Removed in v13**: `applyEdgeChanges` was removed in 13 (it is no longer exported from `@xyflow/react`). Use `changes.applyTo(edges)` on the `EdgeChangeset` received by `onEdgesChange`.

## Signature

```typescript
// v12
applyEdgeChanges(
  changes: EdgeChange<EdgeType>[],
  edges: EdgeType[]
): EdgeType[]

// v13
changes.applyTo(edges: EdgeType[]): EdgeType[]
```

## 使用例

Old API (v12):

```tsx
import { useState, useCallback } from 'react';
import { ReactFlow, applyEdgeChanges } from '@xyflow/react';
export default function Flow() {
  const [nodes, setNodes] = useState([]);
  const [edges, setEdges] = useState([]);
  const onEdgesChange = useCallback(
    (changes) => {
      setEdges((oldEdges) => applyEdgeChanges(changes, oldEdges));
    },
    [setEdges],
  );
  return (
    <ReactFlow nodes={nodes} edges={edges} onEdgesChange={onEdgesChange} />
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
  const onEdgesChange = useCallback(
    (changes) => {
      setEdges((oldEdges) => changes.applyTo(oldEdges));
    },
    [setEdges],
  );
  return (
    <ReactFlow nodes={nodes} edges={edges} onEdgesChange={onEdgesChange} />
  );
}
```

## 注意点

- Migration (v12 → v13): `onEdgesChange` now receives a `EdgeChangeset` instead of an array; call `changes.applyTo(...)`. The standalone util is no longer exported. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/utils/apply-edge-changes (fetched 2026-12-10)
- If you don't need custom behavior, `useEdgesState` wraps `changes.applyTo()` and `useState` for you.
- See `EdgeChangeset` for reading changes by type or by edge and for editing a changeset before applying it.

## 関連

- [EdgeChangeset](../types/EdgeChangeset.md)
- [useEdgesState](../hooks/useEdgesState.md)
- [applyNodeChanges.md](./applyNodeChanges.md)
