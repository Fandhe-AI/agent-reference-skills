---
source: https://drei.docs.pmnd.rs/staging/stars
---

# Stars

Adds a blinking shader-based starfield to your scene.

## Signature / Usage

```jsx
<Stars radius={100} depth={50} count={5000} factor={4} saturation={0} fade speed={1} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| radius | `number` | `100` | Radius of the inner sphere |
| depth | `number` | `50` | Depth of the area where stars are placed, outside `radius` |
| count | `number` | `5000` | Number of stars |
| factor | `number` | `4` | Size factor |
| saturation | `number` | `0` | Saturation of the colors, 0 to 1 |
| fade | `boolean` | `false` | Soft, faded dots |
| speed | `number` | `1` | Speed of the blinking |

## Notes

- It accepts no other props; wrap it in a `<group>` to transform it.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Stars.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/stars.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Sky](./sky.md)
- [Sparkles](./sparkles.md)
