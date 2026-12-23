---
source: https://drei.docs.pmnd.rs/misc/use-camera
---

# useCamera

A hook for the rare case when you are using non-default cameras for heads-up-displays or portals, and you need events/raytracing to function properly (raycasting uses the default camera otherwise).

## Signature / Usage

```jsx
<mesh raycast={useCamera(customCamera)} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| camera | `Camera \| React.RefObject<Camera>` | required | Camera used for raycasting |
| props | `Partial<Raycaster>` | — | Applied to the internal raycaster |

## Notes

- The returned function is created on the first render; passing a different `camera` or `props` later has no effect.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useCamera.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-camera.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
