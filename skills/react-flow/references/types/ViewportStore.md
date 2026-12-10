# ViewportStore

State slice returned by `useViewportStore()`; for example to read the current zoom level inside a node.

## 型定義

```typescript
type ViewportStore = {
  paneDragging: boolean;
  transform: Transform;
  width: number;
  height: number;
};
```

## プロパティ

| Name | Type | Description |
|------|------|-------------|
| `paneDragging` | `boolean` | Whether the pane is being dragged |
| `transform` | `Transform` | `[x, y, zoom]` |
| `width` | `number` | Flow container width |
| `height` | `number` | Flow container height |

## 使用例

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

## 注意点

- State shape of the store returned by `useViewportStore()` (v13). Lookups are `Map`s.
- Source: https://reactflow.dev/api-reference/types/viewport-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## 関連

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
