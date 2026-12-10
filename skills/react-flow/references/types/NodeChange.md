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
  | ReplaceChange<NodeType>;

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
  item: NodeType;
  type: 'add';
  index?: number;
};

type ReplaceChange<NodeType extends Node = Node> = {
  id: string;
  item: NodeType;
  type: 'replace';
};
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
- v13: `changes.applyTo(nodes)` で変更をノード配列に適用できる（`applyNodeChanges` は削除）
- `onNodesChange` コールバックには `NodeChangeset`（変更の iterable）が渡される
- Migration (v12 → v13): the change types lost their `Node` / `Edge` prefix and are shared by nodes and edges: `NodeDimensionChange` → `DimensionChange`, `NodePositionChange` → `PositionChange`, `NodeSelectionChange` / `EdgeSelectionChange` → `SelectionChange`, `NodeRemoveChange` / `EdgeRemoveChange` → `RemoveChange`, `NodeAddChange` / `EdgeAddChange` → `AddChange`, `NodeReplaceChange` / `EdgeReplaceChange` → `ReplaceChange`. The `NodeChange` / `EdgeChange` unions remain. `onNodesChange` now receives a `NodeChangeset` (see NodeChangeset.md). Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/node-change (fetched 2026-12-10)
- In the v13.0.3 source (`packages/system/src/changes/types.ts`) the unions additionally contain `UpdateChange` (`type: 'update'`, `item: Partial<Node>`) and `DataChange` (`type: 'data'`, merged or replaced `data`); the API page lists only the six variants above. Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/system/src/changes/types.ts

## 関連

- [./Node.md](./Node.md)
