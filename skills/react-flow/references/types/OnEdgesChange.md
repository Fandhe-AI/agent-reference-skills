# OnEdgesChange

エッジへの変更（追加・削除・選択など）が発生したときに呼び出されるコールバック型。

## 型定義

```typescript
type OnEdgesChange<EdgeType extends Edge = Edge> = (
  changes: EdgeChangeset<EdgeType>,
) => void;
```

## Parameters

| Name | Type | Description |
|------|------|-------------|
| `changes` | `EdgeChangeset<EdgeType>` | `EdgeChangeset` holding the edge changes (iterable; apply with `applyTo()`) |

## 使用例

```tsx
import { ReactFlow, type Edge, type OnEdgesChange } from '@xyflow/react';
import { useCallback, useState } from 'react';

export default function Flow() {
  const [edges, setEdges] = useState<Edge[]>([]);

  const onEdgesChange: OnEdgesChange = useCallback(
    (changes) => setEdges((eds) => changes.applyTo(eds)),
    [setEdges]
  );

  return <ReactFlow edges={edges} onEdgesChange={onEdgesChange} />;
}
```

## 注意点

- The standard pattern is to apply changes to the edge array with `changes.applyTo(edges)` (`applyEdgeChanges` was removed in v13)
- カスタムエッジ型を使う場合はジェネリクスで指定する: `OnEdgesChange<CustomEdgeType>`
- `useEdgesState` フックを使うと `onEdgesChange` ハンドラが自動的にセットアップされる
- Migration (v12 → v13): the handler receives an `EdgeChangeset` instead of an `EdgeChange[]` array; apply it with `changes.applyTo(edges)` (`applyEdgeChanges` is removed). Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/types/on-edges-change (fetched 2026-12-10)

## 関連

- [EdgeChangeset](./EdgeChangeset.md)
- [OnNodesChange](./OnNodesChange.md)
- [OnEdgesDelete](./OnEdgesDelete.md)
