# Migrate to v13

Migration guide from `@xyflow/react` v12 to v13. v13 focuses on performance, and most apps migrate with small changes. React 18 and Zustand 5 are required, and the UMD build is discontinued.

## Signature / Usage

### Installation

```bash
npm install @xyflow/react@latest
```

### Breaking changes

| Category | Change |
|----------|----------|
| Requirements | React 18 or later and Zustand 5 (if you use Zustand) are required. UMD build discontinued |
| Change handling | `onNodesChange` / `onEdgesChange` receive a `NodeChangeset` / `EdgeChangeset`. `applyNodeChanges` / `applyEdgeChanges` are removed. Change types are renamed |
| Store | `useStore` is split into `useNodesStore` / `useEdgesStore` / `useViewportStore` / `useOptionsStore` / `useConnectionStore` / `useSelectionStore`. `useStoreApi` is renamed to `useReactFlowStoreApi` |
| Styles | The `colorMode` prop is removed (auto-detection + `forceColorMode`). CSS lives in `@layer xyflow`. The pane cursor moves to `::before` |
| Click / drag thresholds | `nodeClickDistance` removed. `paneClickDistance` → `paneDragThreshold` |
| Viewport | Interrupted animations resolve with `false`. A numeric `fitViewOptions.padding` is in px |
| Connections and handles | `to` in `onConnectEnd` / `onReconnectEnd` is in flow coordinates. `useHandleConnections` / `getHandleConnections` / `HandleConnection` removed. `Handle` type → `HandleBounds`. `elevateEdgesOnSelect` defaults to `true` |

### 1. Requirements

- Zustand 5 (only if your project uses Zustand): `npm update zustand@latest`. See the official Zustand migration guide for its changes
- React 18 or later: `npm install react@latest react-dom@latest`

### 2. Change handling

`onNodesChange` / `onEdgesChange` receive a `NodeChangeset` / `EdgeChangeset` instead of an array of changes. A changeset is iterable and has an `applyTo()` method. `applyNodeChanges` / `applyEdgeChanges` are no longer exported.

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

The change types lose their `Node` / `Edge` prefix and are shared by nodes and edges (the `NodeChange` / `EdgeChange` unions remain):

- `NodeDimensionChange` → `DimensionChange`
- `NodePositionChange` → `PositionChange`
- `NodeSelectionChange`, `EdgeSelectionChange` → `SelectionChange`
- `NodeRemoveChange`, `EdgeRemoveChange` → `RemoveChange`
- `NodeAddChange`, `EdgeAddChange` → `AddChange`
- `NodeReplaceChange`, `EdgeReplaceChange` → `ReplaceChange`

### 3. Store access

`useStore` is gone and replaced by one hook per slice: `useNodesStore` (`NodesStore`), `useEdgesStore` (`EdgesStore`), `useViewportStore` (`ViewportStore`), `useOptionsStore` (`ReactFlowState`), `useConnectionStore` (`ConnectionStore`), `useSelectionStore` (`SelectionStore`). These hooks do not take an equality function. Use `useShallow` (exported from `@xyflow/react`) or the new `useEqualSelector`.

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

`useStoreApi` is renamed to `useReactFlowStoreApi` (to avoid confusion with Zustand's own hooks), and because the store is split you pick the store to read from:

```js
const store = useReactFlowStoreApi();
const nodesStoreState = store.nodesStore.getState();
```

From the returned `ReactFlowStoreApi` you can call `getState()` on each of `store.nodesStore` / `edgesStore` / `viewportStore` / `optionsStore` / `connectionStore` / `selectionStore`.

### 4. Styles and colorMode

**`colorMode` prop removed**: the color mode is auto-detected from the `data-theme` attribute or a `dark` / `light` class name higher up the DOM tree. To force a mode, use the `forceColorMode` prop (`ColorMode`).

```jsx
<ReactFlow nodes={nodes} edges={edges} forceColorMode="dark" />
```

**CSS layers**: the bundled styles (`style.css`, `base.css`, and the new `xy-theme.css`) all live in a CSS layer named `xyflow`. If your own styles also use layers (for example with Tailwind CSS), place the `xyflow` layer after Tailwind's base and before utilities. Declare the layer order once at the top:

```css
@layer theme, base, xyflow, components, utilities;

@import 'tailwindcss';
@import '@xyflow/react/style.css';
```

**Pane cursor moved to a pseudo-element**: the grab / grabbing cursors are set on `::before` instead of the pane itself. If you customize them, target the pseudo-element.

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

### 5. Click and drag thresholds

- `nodeClickDistance` is removed. A node click fires unless the drag moved the node or the pointer was released outside the node. If you set the same value as `nodeDragThreshold`, just delete it. If you only set `nodeClickDistance`, use that value for `nodeDragThreshold`
- `paneClickDistance` is replaced by `paneDragThreshold`, which works like `nodeDragThreshold`. Panning used to start on pointer down; now neither panning nor selection starts until the pointer moves more than `paneDragThreshold` px, and anything less counts as a click that fires `onPaneClick`

### 6. Viewport

Animated viewport functions such as `fitView` / `setCenter` resolve with `false` when a user interaction or another viewport change interrupts them before they finish (the promise used to never settle). No change is needed if you do not pass `duration` or do not await the result.

```js
const reached = await fitView({ duration: 800 });

if (!reached) {
  // the user interrupted the animation or the viewport wasn't ready
}
```

In `FitViewOptions`, a unitless numeric `padding` is interpreted as px (previously a relative unit: 0.1 ≈ 4.5%, 0.5 ≈ 16.7%, 1 ≈ 25%, 2 ≈ 33%; use a percentage string instead). The default padding of `fitView` / `fitBounds` is 5%.

### 7. Connections and handles

- `onConnectEnd` / `onReconnectEnd` receive `to` in flow coordinates rather than screen coordinates (it is in the last argument, `FinalConnectionState`)
- `useHandleConnections` and `getHandleConnections` are removed. Use `useNodeConnections` and `getNodeConnections({ nodeId, type, handleId })` from `useReactFlow` (`id` → `handleId`, `type` is optional). Both return `NodeConnection[]`. The `HandleConnection` type is also removed
- The `Handle` type is renamed to `HandleBounds` (to avoid a clash with the `<Handle />` component). This affects you if you typed `fromHandle` / `toHandle` of `ConnectionState`
- `elevateEdgesOnSelect` defaults to `true` (selected edges, or edges whose connected node is selected, are raised to the front)

### 8. New features (excerpt)

- Performance: split internal stores, single node / edge subscriptions (`useNode` / `useEdge`), built with React Compiler
- `NodeChangeset` / `EdgeChangeset` utilities (`changes.getForNode('node-1')`, `changes.getByType('remove')`)
- Styles: the shorter `@xyflow/react/style.css` import (`dist/style.css` still works), `@xyflow/react/xy-theme.css`
- New hooks: `useNode`, `useEdge`, `useInternalNodes`, `useEqualSelector`
- `useReactFlow().changeParent(nodeId, parentId)`: changes a node's parent while keeping its position on screen
- Parent nodes no longer have to come before their children in the array

### Migrating the change handlers (v12 → v13)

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

- Source: https://reactflow.dev/learn/troubleshooting/migrate-to-v13 (fetched 2026-12-10), https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.1.0/packages/react/CHANGELOG.md (13.0.0 – 13.1.0, fetched 2026-12-23)
- The `package.json` of `@xyflow/react` 13.1.0 (`@xyflow/system` 1.0.2) has `react >=18` as a peer dependency and `zustand ^5.0.15` as a dependency
- That `applyNodeChanges` / `applyEdgeChanges` are not exported was checked in `packages/react/src/index.ts` of 13.1.0. The API reference site still has a page noting their removal (`utils/apply-node-changes`)
- 13.0.0 changes not in the guide (CHANGELOG): removal of the `lib` ("react") entry of the internal store. 13.0.1 to 13.0.3 are patches (npm README, the coordinates announced on arrow-key moves now use the position after the move, `EdgeToolbar` `zIndex`, a corrected MiniMap `zoomStep` default in the docs). 13.1.0 is a minor release that adds `useEdgesData` and the `width` / `height` props of `<MiniMap />`; its patches include excluding the attribution text from text selections (#6188)
- The pages for v12 and earlier (`useStore` / `useStoreApi` / `useHandleConnections` / `HandleConnection` / `Handle` / `applyNodeChanges` / `applyEdgeChanges`) are kept as v12 descriptions, and each page states its v13 status at the top and in Notes

## Related

- [./migrate-to-v12.md](./migrate-to-v12.md)
- [./common-errors.md](./common-errors.md)
- [../types/NodeChangeset.md](../types/NodeChangeset.md)
- [../hooks/useReactFlowStoreApi.md](../hooks/useReactFlowStoreApi.md)
