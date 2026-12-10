# NodeChange

A discriminated union of all possible ways a node can change. Used with the `onNodesChange` callback to update flow state.

## 型定義

```typescript
type NodeChange<NodeType extends Node = Node> =
  | DimensionChange
  | PositionChange
  | SelectionChange
  | RemoveChange
  | AddChange<NodeType>
  | ReplaceChange<NodeType>
  | UpdateChange<NodeType>
  | DataChange<NodeType['data']>;

type DimensionChange = {
  id: string;
  type: 'dimensions';
  dimensions?: Dimensions;
  resizing?: boolean;
  setAttributes?: boolean | 'width' | 'height';
};

type PositionChange = {
  id: string;
  type: 'position';
  position?: XYPosition;
  positionAbsolute?: XYPosition;
  dragging?: boolean;
};

type SelectionChange = {
  id: string;
  type: 'select';
  selected: boolean;
};

type RemoveChange = {
  id: string;
  type: 'remove';
};

type AddChange<NodeType extends Node = Node> = {
  id: string;
  item: NodeType;
  type: 'add';
  index?: number;
};

type ReplaceChange<NodeType extends Node = Node> = {
  id: string;
  item: NodeType;
  type: 'replace';
};

type UpdateChange<NodeType extends Node = Node> = {
  id: string;
  item: Partial<NodeType>;
  type: 'update';
};

type DataChange<Data = Record<string, unknown>> =
  | { id: string; type: 'data'; data: Partial<Data>; replace?: false }
  | { id: string; type: 'data'; data: Data; replace: true };
```

## プロパティ

### DimensionChange (`type: "dimensions"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node whose dimensions changed |
| `type` | `"dimensions"` | Change type discriminant |
| `dimensions` | `Dimensions` | New width and height values |
| `resizing` | `boolean` | Whether the node is actively being resized |
| `setAttributes` | `boolean \| "width" \| "height"` | Which dimension attributes to update |

### PositionChange (`type: "position"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the moved node |
| `type` | `"position"` | Change type discriminant |
| `position` | `XYPosition` | New position relative to parent |
| `positionAbsolute` | `XYPosition` | New absolute position in the viewport |
| `dragging` | `boolean` | Whether the node is currently being dragged |

### SelectionChange (`type: "select"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node whose selection state changed |
| `type` | `"select"` | Change type discriminant |
| `selected` | `boolean` | New selection state |

### RemoveChange (`type: "remove"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node to remove |
| `type` | `"remove"` | Change type discriminant |

### AddChange (`type: "add"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node being added |
| `item` | `NodeType` | The node object being added |
| `type` | `"add"` | Change type discriminant |
| `index` | `number` | Position in the nodes array to insert |

### ReplaceChange (`type: "replace"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node to replace |
| `item` | `NodeType` | The replacement node object |
| `type` | `"replace"` | Change type discriminant |

### UpdateChange (`type: "update"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node to update |
| `item` | `Partial<NodeType>` | Properties merged into the node |
| `type` | `"update"` | Change type discriminant |

### DataChange (`type: "data"`)

| Name | Type | Description |
|------|------|-------------|
| `id` | `string` | ID of the node whose `data` changes |
| `data` | `Partial<Data>` \| `Data` | Merged into the existing `data`, or the complete new `data` when `replace` is `true` |
| `replace` | `boolean` | `true` replaces `data` instead of merging |
| `type` | `"data"` | Change type discriminant |

## 使用例

```tsx
import { useCallback } from 'react';
import { ReactFlow, type Node, type OnNodesChange } from '@xyflow/react';

export default function Flow() {
  const [nodes, setNodes] = useState<Node[]>(initialNodes);

  const onNodesChange: OnNodesChange = useCallback(
    (changes) => setNodes((nds) => changes.applyTo(nds)),
    [],
  );

  return <ReactFlow nodes={nodes} onNodesChange={onNodesChange} />;
}
```

## 注意点

- `type` プロパティが各バリアントの判別子となる。`switch` 文や型ガードで安全に処理できる
- v13: apply changes to the node array with `changes.applyTo(nodes)` (`applyNodeChanges` was removed)
- The `onNodesChange` callback receives a `NodeChangeset` (an iterable of changes)
- Migration (v12 → v13): the change types lost their `Node` / `Edge` prefix and are shared by nodes and edges: `NodeDimensionChange` → `DimensionChange`, `NodePositionChange` → `PositionChange`, `NodeSelectionChange` / `EdgeSelectionChange` → `SelectionChange`, `NodeRemoveChange` / `EdgeRemoveChange` → `RemoveChange`, `NodeAddChange` / `EdgeAddChange` → `AddChange`, `NodeReplaceChange` / `EdgeReplaceChange` → `ReplaceChange`. The `NodeChange` / `EdgeChange` unions remain. `onNodesChange` now receives a `NodeChangeset` (see NodeChangeset.md). Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/node-change (fetched 2026-12-10)
- `UpdateChange` and `DataChange` are in the v13.0.3 source (`packages/system/src/changes/types.ts`) union and are listed above, but the API page lists only the first six variants; `AddChange` has an `id` in the source (the API page omits it). Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/system/src/changes/types.ts

## 関連

- [./Node.md](./Node.md)
