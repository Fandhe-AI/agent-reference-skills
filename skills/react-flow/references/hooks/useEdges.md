# useEdges

Returns an array of all current edges in the flow; re-renders the component whenever any edge changes.

## Signature

```ts
useEdges<EdgeType extends Edge = Edge>(): EdgeType[]
```

## Parameters

なし

## Returns

`EdgeType[]` — フロー内の全エッジの配列

## 使用例

```tsx
import { useEdges } from '@xyflow/react';

export default function EdgeCounter() {
  const edges = useEdges();
  return <div>There are currently {edges.length} edges!</div>;
}
```

カスタム型を使う場合:

```tsx
const edges = useEdges<CustomEdgeType>();
```

## 注意点

- **Performance warning**: the component re-renders on every edge change, however small. If you need only a specific slice (e.g. just the edge count), consider `useEdgesStore` (v13; v12 uses `useStore`), or `useEdge` for a single edge
- `<ReactFlow>` または `<ReactFlowProvider>` の子コンポーネント内でのみ使用可能

## 関連

- [useNodes.md](./useNodes.md)
- [useEdgesState.md](./useEdgesState.md)
- [useEdgesStore.md](./useEdgesStore.md)
- [useEdge.md](./useEdge.md)
- [useStore.md](./useStore.md)
