# SelectionStore

State slice returned by `useSelectionStore()`: information about the selection box drawn by the user.

## Signature / Usage

```typescript
type SelectionStore = {
  userSelectionRect: SelectionRect | null;
};
```

### Example

Adapted (not in the official docs): adds a `null` check for `userSelectionRect` and uses the CSS function `translate(...)` instead of `transform(...)`.

```tsx
import { useSelectionStore, type SelectionStore } from '@xyflow/react';

const inspectorTransformSelector = ({ userSelectionRect }: SelectionStore) =>
  userSelectionRect
    ? `translate(${userSelectionRect.startX}px, ${userSelectionRect.startY - 10}px)`
    : undefined;

export function SelectionBoxInspector() {
  const transform = useSelectionStore(inspectorTransformSelector);
  const selectionWidth = useSelectionStore(state => state.userSelectionRect?.width);
  const selectionHeight = useSelectionStore(state => state.userSelectionRect?.height);

  if (!transform) return null;

  return (
    <p style={{ transform }}>
      {selectionWidth} x {selectionHeight}
    </p>
  );
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `userSelectionRect` | `SelectionRect \| null` | Selection box currently drawn by the user |

## Notes

- Corrected from the official docs: `userSelectionRect` is typed `SelectionRect | null` but the API page's example reads its fields without a null check and uses a non-existent CSS function `transform(...)`; the example guards against `null` and uses `translate(...)`.
- State shape of the store returned by `useSelectionStore()` (v13).
- Source: https://reactflow.dev/api-reference/types/selection-store (fetched 2026-12-10); https://github.com/xyflow/xyflow/blob/%40xyflow/react%4013.0.3/packages/react/CHANGELOG.md (13.0.0)

## Related

- [ReactFlowStoreApi](./ReactFlowStoreApi.md)
