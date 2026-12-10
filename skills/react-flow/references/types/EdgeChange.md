# EdgeChange

A discriminated union of all possible ways an edge can change. Used with the `onEdgesChange` callback to update flow state.

## 型定義

```typescript
type EdgeChange<EdgeType extends Edge = Edge> =
  | AddChange<EdgeType>
  | RemoveChange
  | ReplaceChange<EdgeType>
  | SelectionChange
  | UpdateChange<EdgeType>
  | DataChange<NonNullable<EdgeType['data']>>;

type AddChange<EdgeType extends Edge = Edge> = {
  id: string;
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

type UpdateChange<EdgeType extends Edge = Edge> = {
  id: string;
  item: Partial<EdgeType>;
  type: 'update';
};

type DataChange<Data = Record<string, unknown>> =
  | { id: string; type: 'data'; data: Partial<Data>; replace?: false }
  | { id: string; type: 'data'; data: Data; replace: true };
```

## プロパティ

### AddChange (`type: "add"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge being added |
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

### UpdateChange (`type: "update"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge to update |
| `item` | `Partial<EdgeType>` | Properties merged into the edge |
| `type` | `"update"` | Change type discriminant |

### DataChange (`type: "data"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the edge whose `data` changes |
| `data` | `Partial<Data>` \| `Data` | Merged into the existing `data`, or the complete new `data` when `replace` is `true` |
| `replace` | `boolean` | `true` replaces `data` instead of merging |
| `type` | `"data"` | Change type discriminant |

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
- v13: apply changes to the edge array with `changes.applyTo(edges)` (`applyEdgeChanges` was removed)
- `NodeChange` と異なり、`EdgeChange` には `dimensions` や `position` 変更は含まれない
- Migration (v12 → v13): the change variants are the shared `SelectionChange`, `RemoveChange`, `AddChange` and `ReplaceChange` (formerly `Edge*Change`); see NodeChange.md. `onEdgesChange` receives an `EdgeChangeset`. `UpdateChange` and `DataChange` come from the v13.0.3 source (`packages/system/src/changes/types.ts`), as does the `id` of `AddChange`; the API page lists only four variants. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/edge-change (fetched 2026-12-10)

## 関連

- [./Edge.md](./Edge.md)
- [./NodeChange.md](./NodeChange.md)
