---
source: https://drei.docs.pmnd.rs/gizmos/pivot-controls
---

# PivotControls

Controls for rotating and translating objects. These controls will stick to the object the transform and by offsetting or anchoring it forms a pivot. This control has HTML annotations for some transforms and supports `[tab]` for rounded values while dragging.

## Signature / Usage

```jsx
<PivotControls>
  <mesh />
</PivotControls>
```

You can use Pivot as a controlled component, switch `autoTransform` off in that case and now you are responsible for applying the matrix transform yourself. You can also leave `autoTransform` on and apply the matrix to foreign objects, in that case Pivot will be able to control objects that are not parented within.

Adapted (not in the official docs): take the local matrix from the first argument of `onDrag`.

```jsx
const matrix = new THREE.Matrix4()
return (
  <PivotControls
    ref={ref}
    matrix={matrix}
    autoTransform={false}
    onDrag={(localMatrix) => matrix.copy(localMatrix)}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| enabled | `boolean` | `true` | Enables/disables the control |
| scale | `number` | `1` | Scale of the gizmo |
| lineWidth | `number` | `4` | Width of the gizmo lines, this is a THREE.Line2 prop |
| fixed | `boolean` | `false` | If true it remains constant in size, scale is now in pixels |
| offset | `[number, number, number]` | `[0, 0, 0]` | Pivot does not act as a group, it won't shift contents but can offset in position |
| rotation | `[number, number, number]` | `[0, 0, 0]` | Starting rotation |
| matrix | `THREE.Matrix4` | — | Starting matrix |
| anchor | `[number, number, number]` | — | Anchor point, like [BBAnchor](../staging/bb-anchor.md), each axis can be between -1/0/+1 |
| autoTransform | `boolean` | `true` | Automatically apply the local transform on drag |
| activeAxes | `[boolean, boolean, boolean]` | `[true, true, true]` | Allows you to switch individual axes off |
| disableAxes | `boolean` | `false` | Disable translation via axes arrows |
| disableSliders | `boolean` | `false` | Disable translation via axes planes |
| disableRotations | `boolean` | `false` | Disable rotation |
| disableScaling | `boolean` | `false` | Disable scaling |
| translationLimits | `[[number, number] \| undefined, ...] (x, y, z)` | — | Translation limits |
| rotationLimits | `[[number, number] \| undefined, ...] (x, y, z)` | — | Rotation limits |
| scaleLimits | `[[number, number] \| undefined, ...] (x, y, z)` | — | Scale limits |
| axisColors | `[string \| number, string \| number, string \| number]` | `['#ff2060', '#20df80', '#2080ff']` | RGB colors |
| hoveredColor | `string \| number` | `'#ffff40'` | Color of the hovered item |
| annotations | `boolean` | `false` | HTML value annotations |
| annotationsClass | `string` | — | CSS classname applied to the HTML annotations |
| onDragStart | `(props: OnDragStartProps) => void` | — | Drag start event; `props` has `component`, `axis`, `origin` and `directions` |
| onDrag | `(l: THREE.Matrix4, deltaL: THREE.Matrix4, w: THREE.Matrix4, deltaW: THREE.Matrix4) => void` | — | Drag event |
| onDragEnd | `() => void` | — | Drag end event |
| depthTest | `boolean` | `true` | Set this to false if you want the gizmo to be visible through faces |
| renderOrder | `number` | `500` | Render order of pivot control |
| opacity | `number` | `1` | Gizmo opacity |
| visible | `boolean` | `true` | Gizmo visibility |
| userData | `{ [key: string]: any }` | — | User data |
| children | `React.ReactNode` | — | Contents |

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The published type block differs from v10.7.9: it gives `2.5` as the default of `lineWidth` (actual `4`), types `onDragStart` as `() => void` (it receives the drag start information) and omits `translationLimits`, `rotationLimits` and `scaleLimits`.
- The controlled example is adapted: the published snippet destructures `({ matrix })` from the `onDrag` argument, but the first argument is the local `THREE.Matrix4` itself. Its closing tags are elided, as published.
- `scaleLimits` has no effect in v10.7.9: the `config` object passed through context includes `translationLimits` and `rotationLimits` but not `scaleLimits` (it appears only in the `useMemo` dependency array), so `ScalingSphere.tsx` always reads `undefined` from context and falls back to `[1e-5, undefined]`. See <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/pivotControls/ScalingSphere.tsx>.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/pivotControls/index.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/pivotControls/context.ts>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/gizmos/pivot-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [DragControls](./drag-controls.md)
- [TransformControls](./transform-controls.md)
