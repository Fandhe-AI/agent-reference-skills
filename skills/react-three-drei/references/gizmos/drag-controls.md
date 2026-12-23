---
source: https://drei.docs.pmnd.rs/gizmos/drag-controls
---

# DragControls

You can use DragControls to make objects draggable in your scene. It supports locking the drag to specific axes, setting drag limits, and custom drag start, drag, and drag end events.

## Signature / Usage

```jsx
<DragControls>
  <mesh />
</DragControls>
```

You can utilize DragControls as a controlled component by toggling `autoTransform` off, which then requires you to manage the matrix transformation manually. Alternatively, keeping `autoTransform` enabled allows you to apply the matrix to external objects, enabling DragControls to manage objects that are not directly parented within it.

```jsx
const matrix = new THREE.Matrix4()
return (
  <DragControls
    ref={ref}
    matrix={matrix}
    autoTransform={false}
    onDrag={(localMatrix) => matrix.copy(localMatrix)}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| autoTransform | `boolean` | `true` | Automatically apply the local transform on drag |
| matrix | `THREE.Matrix4` | — | The matrix to control |
| axisLock | `'x' \| 'y' \| 'z'` | — | Lock the drag to a specific axis |
| dragLimits | `[[number, number] \| undefined, [number, number] \| undefined, [number, number] \| undefined]` | — | Limits |
| onHover | `(hovering: boolean) => void` | — | Hover event |
| onDragStart | `(origin: THREE.Vector3) => void` | — | Drag start event |
| onDrag | `(localMatrix, deltaLocalMatrix, worldMatrix, deltaWorldMatrix: THREE.Matrix4) => void` | — | Drag event |
| onDragEnd | `() => void` | — | Drag end event |
| dragConfig | `DragConfig` | `{ filterTaps: true, threshold: 1 }` | Merged into the drag options of `@use-gesture/react` |
| children | `React.ReactNode` | required | Contents |

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- `dragConfig` exists in the implementation but not in the published type block.
- While dragging, the default controls (`state.controls`) are disabled.
- The controlled example elides its closing tags, as published.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/DragControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/gizmos/drag-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [PivotControls](./pivot-controls.md)
- [TransformControls](./transform-controls.md)
