# useReactFlowStoreApi

Returns the Zustand store APIs of React Flow's individual stores so state can be read or updated on demand without subscribing. v13 name of the removed `useStoreApi` (the single store was split into six).

## Signature / Usage

```ts
useReactFlowStoreApi<NodeType extends Node = Node, EdgeType extends Edge = Edge>(): ReactFlowStoreApi<NodeType, EdgeType>
```

### Example

```tsx
import { useState, useCallback } from 'react';
import { ReactFlow, useReactFlowStoreApi } from '@xyflow/react';

const NodesLengthDisplay = () => {
  const [nodesLength, setNodesLength] = useState(0);
  const store = useReactFlowStoreApi();

  const onClick = useCallback(() => {
    const { nodes } = store.nodesStore.getState();
    const length = nodes.length || 0;

    setNodesLength(length);
  }, [store]);

  return (
    <div>
      <p>The current number of nodes is: {nodesLength}</p>
      <button onClick={onClick}>Update node length.</button>
    </div>
  );
};

function Flow() {
  return (
    <ReactFlow nodes={nodes}>
      <NodesLengthDisplay />
    </ReactFlow>
  );
}
```

## Options / Props

| Name | Type |
|------|------|
| `optionsStore` | `StoreApi<ReactFlowState<NodeType, EdgeType>>` |
| `viewportStore` | `StoreApi<ViewportStore>` |
| `connectionStore` | `StoreApi<ConnectionStore<NodeType>>` |
| `nodesStore` | `StoreApi<NodesStore<NodeType>>` |
| `edgesStore` | `StoreApi<EdgesStore<EdgeType>>` |
| `selectionStore` | `StoreApi<SelectionStore>` |

## Notes

- Use only when no dedicated hook (`useReactFlow`, `useViewport`, ...) fits. Accepts generic type arguments of custom node and edge types.
- Computing a value on demand (this hook) versus subscribing to it (`useNodesStore`) is a trade-off between heavy event handlers and unnecessary re-renders.
- Source: https://reactflow.dev/api-reference/hooks/use-react-flow-store-api (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [useNodesStore.md](./useNodesStore.md)
- [useStoreApi.md](./useStoreApi.md)
- [../types/ReactFlowStoreApi.md](./../types/ReactFlowStoreApi.md)
