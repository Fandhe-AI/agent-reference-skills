---
source: https://drei.docs.pmnd.rs/staging/center
---

# Center

Group `children` together and -offset them by half of their bounding box.

## Signature / Usage

```jsx
<Center top left>
  <mesh />
</Center>
```

Optionally you can define `onCentered` which calls you back when contents have been measured. This would allow you to easily scale to fit. The following for instance fits a model to screen height.

Adapted (not in the official docs): the closing lines are added.

```jsx
function ScaledModel() {
  const viewport = useThree((state) => state.viewport)
  return (
    <Center onCentered={({ container, height }) => container.scale.setScalar(viewport.height / height)}>
      <Model />
    </Center>
  )
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| top | `boolean` | — | Place the contents above the origin |
| right | `boolean` | — | Place the contents to the right of the origin (+x) |
| bottom | `boolean` | — | Place the contents below the origin |
| left | `boolean` | — | Place the contents to the left of the origin (-x) |
| front | `boolean` | — | Place the contents in front of the origin (+z) |
| back | `boolean` | — | Place the contents behind the origin (-z) |
| disable | `boolean` | — | Disable all axes |
| disableX | `boolean` | — | Disable x-axis centering |
| disableY | `boolean` | — | Disable y-axis centering |
| disableZ | `boolean` | — | Disable z-axis centering |
| object | `THREE.Object3D \| null` | — | Object to compute box3 from; the children by default |
| precise | `boolean` | `true` | Precision, see [Box3.setFromObject](https://threejs.org/docs/index.html?q=box3#api/en/math/Box3.setFromObject) |
| onCentered | `(props: OnCenterCallbackProps) => void` | — | Callback, fires in the useLayoutEffect phase, after measurement |
| cacheKey | `any` | `0` | Change it to measure again |

Other `group` props are passed through.

### OnCenterCallbackProps

| Name | Type | Description |
| --- | --- | --- |
| parent | `THREE.Object3D` | The next parent above `<Center>` |
| container | `THREE.Object3D` | The outmost container group of the `<Center>` component |
| width / height / depth | `number` | Size of the bounding box |
| boundingBox | `THREE.Box3` | The measured box |
| boundingSphere | `THREE.Sphere` | Its bounding sphere |
| center | `THREE.Vector3` | Center of the box |
| verticalAlignment / horizontalAlignment / depthAlignment | `number` | Offset applied by the alignment props |

## Notes

- `cacheKey` is missing from the published props. Children are not a dependency of the measuring effect, so contents that change size later are measured again only when `cacheKey` or another prop listed above changes.
- An inline `onCentered` is a new function on every render, so it measures on every render; memoize it with `useCallback` if that is expensive.
- Adapted: the published last example stops before its closing `)` and `}`. `Model` stands for your own component.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Center.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/center.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Bounds](./bounds.md)
- [Resize](./resize.md)
- [Text3D](../abstractions/text3d.md)
