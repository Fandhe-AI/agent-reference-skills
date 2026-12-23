---
source: https://drei.docs.pmnd.rs/abstractions/screen-space
---

# ScreenSpace

Adds a `<group />` that aligns objects to screen space.

## Signature / Usage

```jsx
<ScreenSpace
  depth={1} // Distance from camera
>
  <Box>I'm in screen space</Box>
</ScreenSpace>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| depth | `number` | `-1` | Distance from camera |

Other `group` props are passed through.

## Notes

- The default of `depth` is `-1`, and the inner group is placed at `position-z = -depth`. A positive `depth`, as in the example, places the children in front of the camera.
- The example puts a string inside `<Box>`. `@react-three/fiber` 9.8.2 ignores text nodes, so the string is not rendered (no error is thrown). Use [Text](./text.md) to draw text.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/ScreenSpace.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/screen-space.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ScreenSizer](./screen-sizer.md)
- [Billboard](./billboard.md)
