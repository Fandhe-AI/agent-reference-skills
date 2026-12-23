---
source: https://drei.docs.pmnd.rs/portals/hud
---

# Hud

Renders a heads-up-display (HUD). Each HUD is a scene on top of the previous. That scene is inside a React `createPortal` and is completely isolated, you can have your own cameras in there, environments, etc. The first HUD (`renderpriotity === 1`) will clear the scene and render the default scene, it needs to be the first to execute! Make sure to be explicit about the `renderpriority` of your HUDs.

## Signature / Usage

```jsx
{
  /* Renders on top of the default scene with a perspective camera */
}
;<Hud>
  <PerspectiveCamera makeDefault position={[0, 0, 10]} />
  <mesh>
    <ringGeometry />
  </mesh>
</Hud>

{
  /* Renders on top of the previous HUD with an orthographic camera */
}
;<Hud renderPriority={2}>
  <OrthographicCamera makeDefault position={[0, 0, 10]} />
  <mesh>
    <boxGeometry />
  </mesh>
</Hud>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| children | `React.ReactNode` | required | Any React node |
| renderPriority | `number` | `1` | Render priority |

## Notes

- `renderpriotity` and `renderpriority` in the introduction are typos in the official docs; the prop is `renderPriority`.
- Only the HUD with `renderPriority === 1` renders the default scene. Since a positive priority turns off React Three Fiber's automatic render, keep one HUD at priority `1` (from reading the source, not run).
- Events of a HUD portal use priority `renderPriority + 1`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Hud.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/hud.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [View](./view.md)
- [PerspectiveCamera](../cameras/perspective-camera.md)
- [OrthographicCamera](../cameras/orthographic-camera.md)
- [GizmoHelper](../gizmos/gizmo-helper.md)
