# useNodes

フロー内の全ノードの配列を返す。選択・移動を含むあらゆるノード変化で再レンダリングが発生する。

## Signature

```ts
useNodes<NodeType extends Node = Node>(): NodeType[]
```

## Parameters

なし

## Returns

`NodeType[]` — フロー内の全ノードの配列

## 使用例

```tsx
import { useNodes } from '@xyflow/react';

export default function NodeCounter() {
  const nodes = useNodes();
  return <div>There are currently {nodes.length} nodes!</div>;
}
```

カスタム型を使う場合:

```tsx
const nodes = useNodes<CustomNodeType>();
```

## 注意点

- **Performance warning**: the component re-renders on **every node change**, including selection and movement. If you need only a specific slice (e.g. just the node count), consider `useNodesStore` (v13; v12 uses `useStore`), or `useNode` for a single node
- `<ReactFlow>` または `<ReactFlowProvider>` の子コンポーネント内でのみ使用可能

## 関連

- [useEdges.md](./useEdges.md)
- [useNodesState.md](./useNodesState.md)
- [useNodesStore.md](./useNodesStore.md)
- [useNode.md](./useNode.md)
- [useStore.md](./useStore.md)
