# OnNodesChange

ノードへの変更（移動・選択・追加・削除など）が発生したときに呼び出されるコールバック型。

## 型定義

```typescript
type OnNodesChange<NodeType extends Node = Node> = (
  changes: NodeChangeset<NodeType>,
) => void;
```

## Parameters

| Name | Type | Description |
|------|------|-------------|
| `changes` | `NodeChangeset<NodeType>` | ノードへの変更を保持する `NodeChangeset`（iterable。`applyTo()` で適用） |

## 使用例

```tsx
import { ReactFlow, type Node, type OnNodesChange } from '@xyflow/react';
import { useCallback, useState } from 'react';

export default function Flow() {
  const [nodes, setNodes] = useState<Node[]>([]);

  const onNodesChange: OnNodesChange = useCallback(
    (changes) => setNodes((nds) => changes.applyTo(nds)),
    [setNodes]
  );

  return <ReactFlow nodes={nodes} onNodesChange={onNodesChange} />;
}
```

## 注意点

- v13: `changes` は `NodeChangeset`。`changes.applyTo(nodes)` で適用する（`applyNodeChanges` は削除）
- カスタムノード型を使う場合はジェネリクスで指定する: `OnNodesChange<CustomNodeType>`
- `useNodesState` フックを使うと `onNodesChange` ハンドラが自動的にセットアップされる
- ノード位置の変更（ドラッグ）も `NodeChange` として通知される
- Migration (v12 → v13): the handler receives a `NodeChangeset` instead of a `NodeChange[]` array. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/on-nodes-change (fetched 2026-12-10)

## 関連

- [NodeChangeset](./NodeChangeset.md)
- [OnEdgesChange](./OnEdgesChange.md)
- [OnNodesDelete](./OnNodesDelete.md)
