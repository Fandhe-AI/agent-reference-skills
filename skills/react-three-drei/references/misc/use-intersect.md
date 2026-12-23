---
source: https://drei.docs.pmnd.rs/misc/use-intersect
---

# useIntersect

A very cheap frustum check that gives you a reference you can observe in order to know if the object has entered the view or is outside of it. This relies on [THREE.Object3D.onBeforeRender](https://threejs.org/docs/#api/en/core/Object3D.onBeforeRender) so it only works on objects that are effectively rendered, like meshes, lines, sprites. It won't work on groups, object3d's, bones, etc.

## Signature / Usage

```jsx
const ref = useIntersect((visible) => console.log('object is visible', visible))
return <mesh ref={ref} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| onChange | `(visible: boolean) => void` | required | Called when visibility changes |

The hook returns the ref to attach to the object.

## Notes

- The object's `onBeforeRender` is replaced while the component is mounted and restored on unmount.
- The initial state is "not visible", so the first call is `onChange(true)`; nothing is called for an object that starts outside the view.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useIntersect.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-intersect.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
