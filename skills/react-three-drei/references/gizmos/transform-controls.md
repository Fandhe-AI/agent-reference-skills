---
source: https://drei.docs.pmnd.rs/gizmos/transform-controls
---

# TransformControls

An abstraction around [THREE.TransformControls](https://threejs.org/docs/#examples/en/controls/TransformControls).

You can wrap objects which then receive a transform gizmo.

## Signature / Usage

```jsx
<TransformControls mode="translate">
  <mesh />
</TransformControls>
```

You could also reference the object which might make it easier to exchange the target. Now the object does not have to be part of the same sub-graph. References can be plain objects or React.RefObjects.

```jsx
<TransformControls object={mesh} mode="translate" />
<mesh ref={mesh} />
```

If you are using other controls (Orbit, Trackball, etc), you will notice how they interfere, dragging one will affect the other. Default-controls will temporarily be disabled automatically when the user is pulling on the transform gizmo.

```jsx
<TransformControls mode="translate" />
<OrbitControls makeDefault />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| object | `THREE.Object3D \| React.RefObject<THREE.Object3D>` | wrapping group | Object to attach to |
| mode | `'translate' \| 'rotate' \| 'scale'` | — | Transform mode |
| enabled | `boolean` | — | Enable the gizmo |
| axis | `string \| null` | — | Active axis |
| space | `'world' \| 'local'` | — | Coordinate space |
| size | `number` | — | Gizmo size |
| showX / showY / showZ | `boolean` | — | Show the handle of each axis |
| translationSnap / rotationSnap / scaleSnap | `number \| null` | — | Snap increments |
| camera | `THREE.Camera` | state's `camera` | Camera used by the gizmo |
| domElement | `HTMLElement` | `events.connected`, else `gl.domElement` | Element receiving events |
| onChange / onMouseDown / onMouseUp / onObjectChange | `(e?: THREE.Event) => void` | — | Event callbacks |
| makeDefault | `boolean` | — | Register as state's `controls` |

Other `group` props are passed to the wrapping group.

## Notes

- `OrbitControls` has no page in the official docs of v10.7.9, so this skill does not cover it.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/TransformControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/gizmos/transform-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [PivotControls](./pivot-controls.md)
- [DragControls](./drag-controls.md)
- [Controls](../controls/introduction.md)
