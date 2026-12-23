# useReactFlow

ノード・エッジの操作やビューポート制御、フロー状態の照会が可能な `ReactFlowInstance` を返す。

## Signature

```ts
useReactFlow<
  NodeType extends Node = Node,
  EdgeType extends Edge = Edge
>(): ReactFlowInstance<NodeType, EdgeType>
```

## Parameters

なし

## Returns

`ReactFlowInstance` — 以下のメソッド・プロパティを持つオブジェクト。

### ノード・エッジ操作

| Method | Signature | Description |
|--------|-----------|-------------|
| `getNodes` | `() => Node[]` | 全ノードを返す |
| `setNodes` | `(payload: Node[] \| ((nodes: Node[]) => Node[])) => void` | ノード配列を更新する |
| `addNodes` | `(payload: Node \| Node[]) => void` | ノードを追加する |
| `getNode` | `(id: string) => Node \| undefined` | ID でノードを取得する |
| `getInternalNode` | `(id: string) => InternalNode \| undefined` | ID で内部ノードを取得する |
| `updateNode` | `(id: string, update: Partial<Node> \| ((node: Node) => Partial<Node>), options?: { replace: boolean }) => void` | ノードのプロパティを更新する |
| `updateNodeData` | `(id: string, dataUpdate: Partial<...> \| ((node: Node) => Partial<...>), options?: { replace: boolean }) => void` | ノードの `data` を更新する |
| `getEdges` | `() => Edge[]` | 全エッジを返す |
| `setEdges` | `(payload: Edge[] \| ((edges: Edge[]) => Edge[])) => void` | エッジ配列を更新する |
| `addEdges` | `(payload: Edge \| Edge[]) => void` | エッジを追加する |
| `getEdge` | `(id: string) => Edge \| undefined` | ID でエッジを取得する |
| `updateEdge` | `(id: string, update: Partial<Edge> \| ((edge: Edge) => Partial<Edge>), options?: { replace: boolean }) => void` | エッジのプロパティを更新する |
| `updateEdgeData` | `(id: string, dataUpdate: Partial<...> \| ((edge: Edge) => Partial<...>), options?: { replace: boolean }) => void` | エッジの `data` を更新する |
| `changeParent` | `(nodeId: string, parentId: string \| null) => void` | Changes a node's parent (its on-screen position is preserved; v13) |
| `deleteElements` | `(params: DeleteElementsOptions) => Promise<{ deletedNodes: Node[]; deletedEdges: Edge[] }>` | ノード・エッジを削除する |
| `toObject` | `() => ReactFlowJsonObject<Node, Edge>` | ノード・エッジ・ビューポートを JSON オブジェクトとして返す |

### 接続・交差

| Method | Signature | Description |
|--------|-----------|-------------|
| `getNodeConnections` | `({ type?, nodeId, handleId? }) => NodeConnection[]` | Gets the connections of a node (v13; successor to `getHandleConnections`) |
| `getNodesBounds` | `(nodes: (string \| Node \| InternalNode)[]) => Rect` | 指定ノード群のバウンディングボックスを返す |
| `getIntersectingNodes` | `(node: Node \| Rect \| { id: string }, partially?: boolean, nodes?: Node[]) => Node[]` | 交差しているノードを返す |
| `isNodeIntersecting` | `(node: Node \| Rect \| { id: string }, area: Rect, partially?: boolean) => boolean` | ノードが指定エリアと交差するか判定する |

### ビューポート操作

| Method | Signature | Description |
|--------|-----------|-------------|
| `getViewport` | `() => Viewport` | 現在のビューポートを返す |
| `setViewport` | `(viewport: Viewport, options?: ViewportHelperFunctionOptions) => Promise<boolean>` | ビューポートを設定する |
| `getZoom` | `() => number` | 現在のズームレベルを返す |
| `zoomIn` | `(options?: ViewportHelperFunctionOptions) => Promise<boolean>` | 1.2倍ズームインする |
| `zoomOut` | `(options?: ViewportHelperFunctionOptions) => Promise<boolean>` | 1/1.2倍ズームアウトする |
| `zoomTo` | `(zoomLevel: number, options?: ViewportHelperFunctionOptions) => Promise<boolean>` | 指定レベルにズームする |
| `setCenter` | `(x: number, y: number, options?: ViewportHelperFunctionOptions & { zoom?: number }) => Promise<boolean>` | ビューポートを指定座標に中央揃えする |
| `fitView` | `(options?: FitViewOptions) => Promise<boolean>` | Fits the view to the nodes (resolves with `false` if the animation is interrupted; v13) |
| `fitBounds` | `(bounds: Rect, options?: ViewportHelperFunctionOptions & { padding?: number }) => Promise<boolean>` | 指定矩形にビューをフィットさせる |
| `screenToFlowPosition` | `(clientPosition: XYPosition, options?: { snapToGrid?: boolean; snapGrid?: SnapGrid }) => XYPosition` | スクリーン座標をフロー座標に変換する |
| `flowToScreenPosition` | `(flowPosition: XYPosition) => XYPosition` | フロー座標をスクリーン座標に変換する |

### プロパティ

| Property | Type | Description |
|----------|------|-------------|
| `viewportInitialized` | `boolean` | ビューポートが DOM にマウントされ初期化済みであれば `true` |

## 使用例

```tsx
import { useCallback } from 'react';
import { useReactFlow } from '@xyflow/react';

export function NodeCounter() {
  const { getNodes, fitView } = useReactFlow();

  const handleFit = useCallback(() => {
    fitView({ padding: 0.2, duration: 400 });
  }, [fitView]);

  return (
    <button onClick={handleFit}>
      Fit {getNodes().length} nodes
    </button>
  );
}
```

## 注意点

- `<ReactFlowProvider>` または `<ReactFlow>` の子コンポーネント内でのみ使用可能
- `useNodes` / `useEdges` と異なり、**状態変化時に自動で再レンダリングしない**
- 初回レンダリング時は未初期化のため、`useEffect` や `useCallback` の依存配列に含めること
- カスタムノード型・エッジ型のジェネリクス引数に対応
- `screenToFlowPosition` options: `snapToGrid?: boolean` and `snapGrid?: SnapGrid` (added in @xyflow/react 12.10.2, [xyflow/xyflow#5722](https://github.com/xyflow/xyflow/pull/5722)). Source: https://reactflow.dev/api-reference/types/react-flow-instance (fetched 2026-11-14), https://github.com/xyflow/xyflow/blob/%40xyflow/react%4012.10.2/packages/react/CHANGELOG.md
- Since @xyflow/react 12.12.1 ([xyflow/xyflow#6090](https://github.com/xyflow/xyflow/pull/6090)): `getIntersectingNodes` and `isNodeIntersecting` respect `nodeOrigin` when a node object is passed instead of `{ id }`. Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4012.12.1/packages/react/CHANGELOG.md (fetched 2026-11-14)
- 13.1.0 ([xyflow/xyflow#6164](https://github.com/xyflow/xyflow/pull/6164)): `getIntersectingNodes` and `isNodeIntersecting` no longer report nodes without a size (e.g. hidden or not yet measured nodes) as intersecting. Source: https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/CHANGELOG.md (fetched 2026-12-23)
- Migration (v12 → v13): `getHandleConnections` is removed; use `getNodeConnections({ nodeId, type, handleId })` (`id` is renamed to `handleId`, `type` is optional). Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (fetched 2026-12-10)
- v13 adds `changeParent(nodeId: string, parentId: string | null): void`, which changes the parent of a node while it keeps its position on screen (no manual coordinate update). Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/hooks/use-react-flow (fetched 2026-12-10)
- Migration (v12 → v13): animated viewport functions (`fitView`, `setCenter`, ...) resolve with `false` when a user interaction or another viewport change interrupts the animation (before, the promise never settled); `true` means the viewport reached its target. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (fetched 2026-12-10)

## 関連

- [useReactFlowStoreApi.md](./useReactFlowStoreApi.md)
- [useNodesStore.md](./useNodesStore.md)
- [useStore.md](./useStore.md)
- [useStoreApi.md](./useStoreApi.md)
- [useViewport.md](./useViewport.md)
- [useNodes.md](./useNodes.md)
- [useEdges.md](./useEdges.md)
