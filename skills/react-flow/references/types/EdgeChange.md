# EdgeChange

A discriminated union of all possible ways an edge can change. Used with the `onEdgesChange` callback to update flow state.

## 型定義

```typescript
type EdgeChange<EdgeType extends Edge = Edge> =
  | AddChange<EdgeType>
  | RemoveChange
  | ReplaceChange<EdgeType>
  | SelectionChange;

type AddChange<EdgeType extends Edge = Edge> = {
  item: EdgeType;
  type: 'add';
  index?: number;
};

type RemoveChange = {
  id: string;
  type: 'remove';
};

type ReplaceChange<EdgeType extends Edge = Edge> = {
  id: string;
  item: EdgeType;
  type: 'replace';
};

type SelectionChange = {
  id: string;
  type: 'select';
  selected: boolean;
};
```

## プロパティ

### AddChange (`type: "add"`)

| Name | Type | Description |
|------|------|-------------|
| `item` | `EdgeType` | The edge object being added |
| `type` | `"add"` | Change type discriminant |
| `index` | `number` | Position in the edges array to insert |

### RemoveChange (`type: "remove"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge to remove |
| `type` | `"remove"` | Change type discriminant |

### ReplaceChange (`type: "replace"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge being replaced |
| `item` | `EdgeType` | The replacement edge object |
| `type` | `"replace"` | Change type discriminant |

### SelectionChange (`type: "select"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge whose selection state changed |
| `type` | `"select"` | Change type discriminant |
| `selected` | `boolean` | New selection state |

## 使用例

```tsx
import { useCallback } from 'react';
import { ReactFlow, type Edge, type OnEdgesChange } from '@xyflow/react';

export default function Flow() {
  const [edges, setEdges] = useState<Edge[]>(initialEdges);

  const onEdgesChange: OnEdgesChange = useCallback(
    (changes) => setEdges((eds) => changes.applyTo(eds)),
    [],
  );

  return <ReactFlow edges={edges} onEdgesChange={onEdgesChange} />;
}
```

## 注意点

- `type` プロパティが判別子となる。`switch` 文や型ガードで安全にハンドリングできる
- v13: `changes.applyTo(edges)` で変更をエッジ配列に適用できる（`applyEdgeChanges` は削除）
- `NodeChange` と異なり、`EdgeChange` には `dimensions` や `position` 変更は含まれない
- Migration (v12 → v13): the change variants are the shared `SelectionChange`, `RemoveChange`, `AddChange` and `ReplaceChange` (formerly `Edge*Change`); see NodeChange.md. `onEdgesChange` receives an `EdgeChangeset`. In the v13.0.3 source the union also has `UpdateChange` and `DataChange`. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/edge-change (fetched 2026-12-10)

## 関連

- [./Edge.md](./Edge.md)
- [./NodeChange.md](./NodeChange.md)
