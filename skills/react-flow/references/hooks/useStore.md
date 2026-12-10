# useStore

> **Removed in v13**: `useStore` is no longer part of the public API. Use `useNodesStore` / `useEdgesStore` / `useViewportStore` / `useOptionsStore` / `useConnectionStore` / `useSelectionStore` (this page is kept as the v12 and earlier documentation).

Zustand のセレクターパターンを使用して React Flow の内部状態の変化を購読する低レベルフック。

## Signature

```ts
useStore<StateSlice>(
  selector: (state: ReactFlowState) => StateSlice,
  equalityFn?: (a: StateSlice, b: StateSlice) => boolean
): StateSlice
```

## Parameters

| Name | Type | Description |
|------|------|-------------|
| `selector` | `(state: ReactFlowState) => StateSlice` | 購読する内部状態のスライスを抽出するセレクター関数 |
| `equalityFn` | `(a: StateSlice, b: StateSlice) => boolean` | 不要な再レンダリングを防ぐ比較関数（省略時は `Object.is` 相当） |

## Returns

セレクターの戻り値の型 (`StateSlice`) — 選択した状態スライス

## 使用例

```tsx
import { ReactFlow, useStore } from '@xyflow/react';

const nodesLengthSelector = (state) => state.nodes.length ?? 0;

function NodesLengthDisplay() {
  const nodesLength = useStore(nodesLengthSelector);
  return <div>The current number of nodes is: {nodesLength}</div>;
}
```

## 注意点

- **他に手段がない場合のみ使用すること**。`useReactFlow`、`useViewport`、`useNodes` など専用フックが利用できる場合はそちらを優先する
- セレクター関数はコンポーネント外で定義するかメモ化することで、不要な再レンダリングを防ぐ
- 内部状態のメソッド（例: `setMinZoom`）を選択してアクションをディスパッチすることも可能
- オンデマンドで値を計算したい場合は `useStoreApi` と組み合わせる
- Migration (v12 → v13): `useStore` is no longer part of the public API; the store was split into six stores with one hook each (`useNodesStore` etc.), which take no equality function. Replace `useStore(selector, shallow)` with e.g. `useOptionsStore(useShallow(selector))` or `useEqualSelector`. Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://reactflow.dev/api-reference/hooks/use-store (fetched 2026-12-10)
- Migration example (v12 → v13), from the official guide: `useStore((state) => state.nodeLookup)` becomes `useNodesStore((state) => state.nodeLookup)`; `useStore((s) => ({ minZoom: s.minZoom, maxZoom: s.maxZoom }), shallow)` becomes `useOptionsStore(useShallow((s) => ({ minZoom: s.minZoom, maxZoom: s.maxZoom })))`.

## 関連

- [useStoreApi.md](./useStoreApi.md)
- [useReactFlow.md](./useReactFlow.md)
