---
source: https://drei.docs.pmnd.rs/abstractions/billboard
---

# Billboard

Adds a `<group />` that always faces the camera.

## Signature / Usage

```jsx
<Billboard
  follow={true}
  lockX={false}
  lockY={false}
  lockZ={false} // Lock the rotation on the z axis (default=false)
>
  <Text fontSize={1}>I'm a billboard</Text>
</Billboard>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| follow | `boolean` | `true` | Face the camera every frame |
| lockX | `boolean` | `false` | Lock the rotation on the x axis |
| lockY | `boolean` | `false` | Lock the rotation on the y axis |
| lockZ | `boolean` | `false` | Lock the rotation on the z axis |

Other `group` props are passed to the outer group.

## Notes

- `<Text>` in the example is documented on [Text](./text.md).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Billboard.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/billboard.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Text](./text.md)
- [ScreenSpace](./screen-space.md)
