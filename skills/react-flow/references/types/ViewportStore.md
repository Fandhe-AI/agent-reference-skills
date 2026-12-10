# ViewportStore

State slice returned by `useViewportStore()`; for example to read the current zoom level inside a node.

## Signature / Usage

```typescript
type ViewportStore = {
  paneDragging: boolean;
  transform: Transform;
  width: number;
  height: number;
};
```

### Example

```tsx
import { useViewportStore, type ViewportStore } from '@xyflow/react';

const zoomSelector = (state: ViewportStore) => state.transform[2];

export function ViewportLookup() {
  const zoom = useViewportStore(zoomSelector);

  return (
    <div>
      <p>{zoom > 1 ? 'Zoomed in' : 'Zoomed out'}</p>
    </div>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `paneDragging` | `boolean` | Whether the pane is being dragged |
| `transform` | `Transform` | `[x, y, zoom]` |
| `width` | `number` | Flow container width |
| `height` | `number` | Flow container height |

## Notes

- State shape of the store returned by `useViewportStore()` (v13).
- Source: https://reactflow.dev/api-reference/types/viewport-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
