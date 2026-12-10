# SelectionStore

State slice returned by `useSelectionStore()`: information about the selection box drawn by the user.

## 型定義

```typescript
type SelectionStore = {
  userSelectionRect: SelectionRect | null;
};
```

## プロパティ

| Name | Type | Description |
|------|------|-------------|
| `userSelectionRect` | `SelectionRect \| null` | Selection box currently drawn by the user |

## 使用例

```tsx
import { useSelectionStore, type SelectionStore } from '@xyflow/react';

const inspectorTransformSelector = ({ userSelectionRect }: SelectionStore) => 
  `transform(${userSelectionRect.startX}px, ${userSelectionRect.startY - 10}px)`;

export function SelectionBoxInspector() {
  const transform = useSelectionStore(inspectorTransformSelector);
  const selectionWidth = useSelectionStore(state => state.userSelectionRect.width);
  const selectionHeight = useSelectionStore(state => state.userSelectionRect.height);

  return (
    <p style={{ transform }}>
      {selectionWidth} x {selectionHeight}
    </p>
  );
}
```

## 注意点

- `userSelectionRect` is typed `SelectionRect | null` but the official example reads its fields without a null check. Kept verbatim from the API page; guard against `null` in real code.
- State shape of the store returned by `useSelectionStore()` (v13). Lookups are `Map`s.
- Source: https://reactflow.dev/api-reference/types/selection-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## 関連

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
