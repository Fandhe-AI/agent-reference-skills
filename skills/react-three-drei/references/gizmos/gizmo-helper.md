---
source: https://drei.docs.pmnd.rs/gizmos/gizmo-helper
---

# GizmoHelper

Used by widgets that visualize and control camera position.

Two example gizmos are included: GizmoViewport and GizmoViewcube, and `useGizmoContext` makes it easy to create your own.

Make sure to set the `makeDefault` prop on your controls, in that case you do not have to define the onTarget and onUpdate props.

## Signature / Usage

```jsx
<GizmoHelper
  alignment="bottom-right" // widget alignment within scene
  margin={[80, 80]} // widget margins (X, Y)
  onUpdate={/* called during camera animation  */}
  onTarget={/* return current camera target (e.g. from orbit controls) to center animation */}
  renderPriority={/* use renderPriority to prevent the helper from disappearing if there is another useFrame(..., 1)*/}
>
  <GizmoViewport axisColors={['red', 'green', 'blue']} labelColor="black" />
  {/* alternative: <GizmoViewcube /> */}
</GizmoHelper>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| alignment | `'top-left' \| 'top-right' \| 'bottom-right' \| 'bottom-left' \| 'bottom-center' \| 'center-right' \| 'center-left' \| 'center-center' \| 'top-center'` | `'bottom-right'` | Widget alignment within scene |
| margin | `[number, number]` | `[80, 80]` | Widget margins (X, Y) |
| renderPriority | `number` | `1` | Priority of the HUD render |
| onUpdate | `() => void` | — | Called during camera animation |
| onTarget | `() => Vector3` | — | Return the current camera target to center the animation |

## Notes

- In the example, `onUpdate={/* ... */}`, `onTarget={/* ... */}` and `renderPriority={/* ... */}` are placeholders: a comment alone is not a valid JSX attribute value. Replace them or remove the attributes.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/GizmoHelper.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/gizmos/gizmo-helper.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Controls](../controls/introduction.md)
- [OrthographicCamera](../cameras/orthographic-camera.md)
