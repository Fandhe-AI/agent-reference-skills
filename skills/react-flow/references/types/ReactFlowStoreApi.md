# ReactFlowStoreApi

Return type of `useReactFlowStoreApi()`: the Zustand store API (`getState`, `setState`, `subscribe`) of each individual store, to read state on demand without subscribing the component.

## Signature / Usage

```typescript
export type ReactFlowStoreApi<NodeType extends Node = Node, EdgeType extends Edge = Edge> = {
  optionsStore: StoreApi<ReactFlowState<NodeType, EdgeType>>;
  viewportStore: StoreApi<ViewportStore>;
  connectionStore: StoreApi<ConnectionStore<NodeType>>;
  nodesStore: StoreApi<NodesStore<NodeType>>;
  edgesStore: StoreApi<EdgesStore<EdgeType>>;
  selectionStore: StoreApi<SelectionStore>;
};
```

### Example

```tsx
import { useReactFlowStoreApi } from '@xyflow/react';

const store = useReactFlowStoreApi();

// read the current state without re-rendering on changes
const { nodeLookup } = store.nodesStore.getState();
```

## Options / Props

| Store | State type | Hook |
|-------|------------|------|
| `nodesStore` | `NodesStore` | `useNodesStore` |
| `edgesStore` | `EdgesStore` | `useEdgesStore` |
| `viewportStore` | `ViewportStore` | `useViewportStore` |
| `optionsStore` | `ReactFlowState` | `useOptionsStore` |
| `connectionStore` | `ConnectionStore` | `useConnectionStore` |
| `selectionStore` | `SelectionStore` | `useSelectionStore` |

## Notes

- v13: replaces the single store of v12 (`useStoreApi().getState()`) with six stores.
- Source: https://reactflow.dev/api-reference/types/react-flow-store-api (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [NodesStore](./NodesStore.md)
- [EdgesStore](./EdgesStore.md)
- [ViewportStore](./ViewportStore.md)
- [ConnectionStore](./ConnectionStore.md)
- [SelectionStore](./SelectionStore.md)
