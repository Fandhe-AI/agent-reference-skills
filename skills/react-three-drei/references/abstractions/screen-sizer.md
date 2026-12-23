---
source: https://drei.docs.pmnd.rs/abstractions/screen-sizer
---

# ScreenSizer

Adds a `<object3D />` that scales objects to screen space.

## Signature / Usage

```jsx
<ScreenSizer
  scale={1} // scale factor
>
  <Box
    args={[100, 100, 100]} // will render roughly as a 100px box
  />
</ScreenSizer>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| scale | `number` | `1` | Scale factor; 1 equals one pixel |

Other `object3D` props are passed through.

## Notes

- `Box` in the example is a Drei shape component (not covered by this skill yet).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- In v10.7.9 a `scale` other than `1` is applied twice (from reading the source, not run): `calculateScaleFactor(pos, scale, ...)` already returns a factor that grows with `scale`, and the result is then multiplied by `scale` again (`obj.scale.setScalar(sf * scale)`). For example, `scale={2}` yields about 4x the size, not 2x. See <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/calculateScaleFactor.ts>.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/ScreenSizer.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/screen-sizer.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ScreenSpace](./screen-space.md)
