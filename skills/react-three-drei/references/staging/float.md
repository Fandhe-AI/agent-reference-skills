---
source: https://drei.docs.pmnd.rs/staging/float
---

# Float

This component makes its contents float or hover.

## Signature / Usage

```js
<Float
  speed={1} // Animation speed, defaults to 1
  rotationIntensity={1} // XYZ rotation intensity, defaults to 1
  floatIntensity={1} // Up/down float intensity, works like a multiplier with floatingRange,defaults to 1
  floatingRange={[1, 10]} // Range of y-axis values the object will float within, defaults to [-0.1,0.1]
>
  <mesh />
</Float>
```

If you have your frameloop set to `demand`, you can set `autoInvalidate` to `true`. This will ensure the animation will render while it is enabled.

```js
<Canvas frameloop="demand">
  <Float autoInvalidate>
    <mesh />
  </Float>
</Canvas>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| enabled | `boolean` | `true` | Enables the animation |
| speed | `number` | `1` | Animation speed, `0` stops it |
| rotationIntensity | `number` | `1` | XYZ rotation intensity |
| floatIntensity | `number` | `1` | Up/down float intensity, works like a multiplier with `floatingRange` |
| floatingRange | `[number?, number?]` | `[-0.1, 0.1]` | Range of y-axis values the object will float within |
| autoInvalidate | `boolean` | `false` | Requests the next frame while animating, for `frameloop="demand"` |

Other `group` props are passed through.

## Notes

- `enabled` is missing from the published example.
- The animation runs on an inner group, so `position` and `rotation` set on `Float` are kept.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Float.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/float.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [CameraShake](./camera-shake.md)
- [Environment](./environment.md)
