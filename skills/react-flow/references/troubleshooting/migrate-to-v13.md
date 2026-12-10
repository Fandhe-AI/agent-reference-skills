# Migrate to v13

`@xyflow/react` v12 から v13 へのマイグレーションガイド。v13 はパフォーマンス改善が中心で、ほとんどのアプリは小さな変更で移行できる。React 18 と Zustand 5 が必須で、UMD ビルドは廃止された。

## Signature / Usage

### インストール

```bash
npm install @xyflow/react@latest
```

### Breaking Changes 一覧

| カテゴリ | 変更内容 |
|----------|----------|
| 要件 | React 18 以上、Zustand 5 (Zustand を使う場合) が必須。UMD ビルド廃止 |
| 変更ハンドリング | `onNodesChange` / `onEdgesChange` は `NodeChangeset` / `EdgeChangeset` を受け取る。`applyNodeChanges` / `applyEdgeChanges` は削除。変更の型名を改名 |
| ストア | `useStore` は `useNodesStore` / `useEdgesStore` / `useViewportStore` / `useOptionsStore` / `useConnectionStore` / `useSelectionStore` に分割。`useStoreApi` は `useReactFlowStoreApi` に改名 |
| スタイル | `colorMode` prop は削除 (自動検出 + `forceColorMode`)。CSS は `@layer xyflow` 内。pane の cursor は `::before` に移動 |
| クリック / ドラッグ閾値 | `nodeClickDistance` 削除。`paneClickDistance` → `paneDragThreshold` |
| ビューポート | 中断されたアニメーションは `false` で解決。`fitViewOptions.padding` の数値は px |
| 接続とハンドル | `onConnectEnd` / `onReconnectEnd` の `to` はフロー座標。`useHandleConnections` / `getHandleConnections` / `HandleConnection` 削除。`Handle` 型 → `HandleBounds`。`elevateEdgesOnSelect` 既定 `true` |

### 1. 要件

- Zustand 5 (プロジェクトで Zustand を使っている場合のみ): `npm update zustand@latest`。変更点は Zustand 公式の移行ガイドを参照
- React 18 以上: `npm install react@latest react-dom@latest`

### 2. 変更ハンドリング

`onNodesChange` / `onEdgesChange` は変更の配列ではなく `NodeChangeset` / `EdgeChangeset` を受け取る。changeset は iterable で `applyTo()` メソッドを持つ。`applyNodeChanges` / `applyEdgeChanges` は export されなくなった。

**Before:**

```js
import { applyNodeChanges, applyEdgeChanges } from '@xyflow/react';

const onNodesChange = (changes) => {
  setNodes((nds) => applyNodeChanges(changes, nds));
};

const onEdgesChange = (changes) => {
  setEdges((eds) => applyEdgeChanges(changes, eds));
};
```

**After:**

```js
const onNodesChange = (changes) => {
  setNodes((nds) => changes.applyTo(nds));
};

const onEdgesChange = (changes) => {
  setEdges((eds) => changes.applyTo(eds));
};
```

変更の型名からは `Node` / `Edge` 接頭辞が外れ、ノードとエッジで共有される (`NodeChange` / `EdgeChange` の union は残る):

- `NodeDimensionChange` → `DimensionChange`
- `NodePositionChange` → `PositionChange`
- `NodeSelectionChange`, `EdgeSelectionChange` → `SelectionChange`
- `NodeRemoveChange`, `EdgeRemoveChange` → `RemoveChange`
- `NodeAddChange`, `EdgeAddChange` → `AddChange`
- `NodeReplaceChange`, `EdgeReplaceChange` → `ReplaceChange`

### 3. ストアアクセス

`useStore` はなくなり、状態ごとのフックに置き換わった: `useNodesStore` (`NodesStore`)、`useEdgesStore` (`EdgesStore`)、`useViewportStore` (`ViewportStore`)、`useOptionsStore` (`ReactFlowState`)、`useConnectionStore` (`ConnectionStore`)、`useSelectionStore` (`SelectionStore`)。これらは等価関数を引数に取らない。`useShallow` (`@xyflow/react` から export) か新しい `useEqualSelector` を使う。

**Before:**

```js
import { useStore } from '@xyflow/react';

const nodeLookup = useStore((state) => state.nodeLookup);
```

**After:**

```js
import { useNodesStore } from '@xyflow/react';

const nodeLookup = useNodesStore((state) => state.nodeLookup);
```

**Before:**

```js
import { useStore } from '@xyflow/react';
import { shallow } from 'zustand/shallow';

const { minZoom, maxZoom } = useStore(
  (s) => ({ minZoom: s.minZoom, maxZoom: s.maxZoom }),
  shallow,
);
```

**After:**

```js
import { useOptionsStore, useShallow } from '@xyflow/react';

const { minZoom, maxZoom } = useOptionsStore(
  useShallow((s) => ({ minZoom: s.minZoom, maxZoom: s.maxZoom })),
);
```

`useStoreApi` は `useReactFlowStoreApi` に改名され (Zustand 本体のフックとの混同を避けるため)、ストアが分割されたためどのストアかを指定して読む:

```js
const store = useReactFlowStoreApi();
const nodesStoreState = store.nodesStore.getState();
```

返り値 `ReactFlowStoreApi` から `store.nodesStore` / `edgesStore` / `viewportStore` / `optionsStore` / `connectionStore` / `selectionStore` の各 `getState()` を呼べる。

### 4. スタイルと colorMode

**`colorMode` prop の削除**: カラーモードは `data-theme` 属性、または DOM ツリー上位の `dark` / `light` クラス名から自動検出される。固定する場合は `forceColorMode` prop (`ColorMode`) を使う。

```jsx
<ReactFlow nodes={nodes} edges={edges} forceColorMode="dark" />
```

**CSS レイヤー**: 同梱スタイル (`style.css`、`base.css`、新しい `xy-theme.css`) はすべて `xyflow` という CSS layer に入る。自前のスタイルもレイヤーを使う場合 (Tailwind CSS など) は、`xyflow` レイヤーを Tailwind の base の後・utilities の前に置く。レイヤー順は先頭で 1 回宣言する:

```css
@layer theme, base, xyflow, components, utilities;

@import 'tailwindcss';
@import '@xyflow/react/style.css';
```

**pane の cursor は擬似要素へ移動**: grab / grabbing の cursor は pane 自身ではなく `::before` に設定される。カスタマイズしている場合は擬似要素を対象にする。

Before:

```css
.react-flow__pane.draggable { cursor: default; }
.react-flow__pane.dragging { cursor: move; }
```

After:

```css
.react-flow__pane.draggable::before { cursor: default; }
.react-flow__pane.dragging::before { cursor: move; }
```

### 5. クリックとドラッグの閾値

- `nodeClickDistance` は削除。ノードのクリックは「ドラッグでノードが動いた」か「ポインターがノード外で離された」場合を除いて発火する。`nodeDragThreshold` と同じ値を設定していた場合は削除でよい。`nodeClickDistance` だけを設定していた場合は、その値を `nodeDragThreshold` に使う
- `paneClickDistance` は `paneDragThreshold` に置き換わり、`nodeDragThreshold` と同様に動く。以前は押下した時点でパンが始まっていたが、今はポインターが `paneDragThreshold` px を超えて動くまでパンも選択も始まらず、それ未満は `onPaneClick` を発火するクリックとして扱われる

### 6. ビューポート

`fitView` / `setCenter` などのアニメーション付きビューポート関数は、完了前にユーザー操作や別のビューポート変更で中断されると `false` で解決する (以前は promise が決着しなかった)。`duration` を渡さない、または結果を await しないなら変更は不要。

```js
const reached = await fitView({ duration: 800 });

if (!reached) {
  // the user interrupted the animation or the viewport wasn't ready
}
```

`FitViewOptions` の `padding` は、単位なしの数値を px として解釈する (旧: 相対単位。0.1 ≈ 4.5%、0.5 ≈ 16.7%、1 ≈ 25%、2 ≈ 33%。パーセント文字列を使う)。`fitView` / `fitBounds` の既定 padding は 5%。

### 7. 接続とハンドル

- `onConnectEnd` / `onReconnectEnd` は `to` をスクリーン座標ではなくフロー座標で受け取る (最後の引数 `FinalConnectionState` にある)
- `useHandleConnections` と `getHandleConnections` は削除。`useNodeConnections` と `useReactFlow` の `getNodeConnections({ nodeId, type, handleId })` を使う (`id` → `handleId`、`type` は任意)。どちらも `NodeConnection[]` を返す。`HandleConnection` 型も削除
- `Handle` 型は `HandleBounds` に改名 (`<Handle />` コンポーネントとの衝突回避)。`ConnectionState` の `fromHandle` / `toHandle` に型を付けていた場合が対象
- `elevateEdgesOnSelect` の既定は `true` (選択した、または接続ノードが選択されたエッジが前面に出る)

### 8. 新機能 (抜粋)

- パフォーマンス: 内部ストアの分割、単一ノード / エッジの購読 (`useNode` / `useEdge`)、React Compiler でのビルド
- `NodeChangeset` / `EdgeChangeset` のユーティリティ (`changes.getForNode('node-1')`、`changes.getByType('remove')`)
- スタイル: `@xyflow/react/style.css` の短い import (`dist/style.css` も引き続き有効)、`@xyflow/react/xy-theme.css`
- 新しいフック: `useNode`、`useEdge`、`useInternalNodes`、`useEqualSelector`
- `useReactFlow().changeParent(nodeId, parentId)`: 画面上の位置を保ったまま親ノードを変更する
- 親ノードを子ノードより前に並べる必要がなくなった

### 変更ハンドラーの移行 (v12 → v13)

```tsx
import { useState, useCallback } from 'react';
import { ReactFlow, type Node, type Edge, type OnNodesChange, type OnEdgesChange } from '@xyflow/react';

export default function Flow() {
  const [nodes, setNodes] = useState<Node[]>([]);
  const [edges, setEdges] = useState<Edge[]>([]);

  const onNodesChange: OnNodesChange = useCallback(
    (changes) => setNodes((nds) => changes.applyTo(nds)),
    [],
  );
  const onEdgesChange: OnEdgesChange = useCallback(
    (changes) => setEdges((eds) => changes.applyTo(eds)),
    [],
  );

  return (
    <ReactFlow
      nodes={nodes}
      edges={edges}
      onNodesChange={onNodesChange}
      onEdgesChange={onEdgesChange}
    />
  );
}
```

## Notes

- Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0 – 13.0.3)
- `@xyflow/react` 13.0.3 (`@xyflow/system` 1.0.1) の `package.json` は `react >=18` を peer dependency、`zustand ^5.0.15` を dependency に持つ
- `applyNodeChanges` / `applyEdgeChanges` が export されないことは 13.0.3 の `packages/react/src/index.ts` で確認した。API reference サイトには削除済みである旨のページが残っている (`utils/apply-node-changes`)
- ガイドに載っていない 13.0.0 の変更 (CHANGELOG): 内部ストアの `lib` ("react") エントリの削除。13.0.1〜13.0.3 はパッチ (npm の README、矢印キー移動時にアナウンスする座標を移動後に変更、`EdgeToolbar` の `zIndex`、MiniMap `zoomStep` の既定値の記載修正)
- v12 以前のページ (`useStore` / `useStoreApi` / `useHandleConnections` / `HandleConnection` / `Handle` / `applyNodeChanges` / `applyEdgeChanges`) は v12 までの記述として残してあり、各ページ冒頭と Notes に v13 での扱いを明記している

## Related

- [./migrate-to-v12.md](./migrate-to-v12.md)
- [./common-errors.md](./common-errors.md)
- [../types/NodeChangeset.md](../types/NodeChangeset.md)
- [../hooks/useReactFlowStoreApi.md](../hooks/useReactFlowStoreApi.md)
