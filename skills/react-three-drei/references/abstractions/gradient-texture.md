---
source: https://drei.docs.pmnd.rs/abstractions/gradient-texture
---

# GradientTexture

A declarative THREE.Texture which attaches to "map" by default. You can use this to create gradient backgrounds.

## Signature / Usage

```jsx
<mesh>
  <planeGeometry />
  <meshBasicMaterial>
    <GradientTexture
      stops={[0, 1]} // As many stops as you want
      colors={['aquamarine', 'hotpink']} // Colors need to match the number of stops
      size={1024} // Size is optional, default = 1024
    />
  </meshBasicMaterial>
</mesh>
```

Radial gradient.

Adapted (not in the official docs): import from `@react-three/drei`.

```jsx
import { GradientTexture, GradientType } from '@react-three/drei'
;<mesh>
  <planeGeometry />
  <meshBasicMaterial>
    <GradientTexture
      stops={[0, 0.5, 1]} // As many stops as you want
      colors={['aquamarine', 'hotpink', 'yellow']} // Colors need to match the number of stops
      size={1024} // Size (height) is optional, default = 1024
      width={1024} // Width of the canvas producing the texture, default = 16
      type={GradientType.Radial} // The type of the gradient, default = GradientType.Linear
      innerCircleRadius={0} // Optional, the radius of the inner circle of the gradient, default = 0
      outerCircleRadius={'auto'} // Optional, the radius of the outer circle of the gradient, default = auto
    />
  </meshBasicMaterial>
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| stops | `Array<number>` | required | As many stops as you want |
| colors | `Array<THREE.ColorRepresentation>` | required | Colors need to match the number of stops |
| attach | `string` | `map` | Property the texture attaches to |
| size | `number` | `1024` | Canvas height |
| width | `number` | `16` | Width of the canvas producing the texture |
| type | `GradientType` | `GradientType.Linear` | `Linear` or `Radial` |
| innerCircleRadius | `number` | `0` | Radius of the inner circle of a radial gradient |
| outerCircleRadius | `string \| number` | `'auto'` | Radius of the outer circle of a radial gradient |

## Notes

- The radial example is adapted: the published snippet imports from `./GradientTexture`. Both `GradientTexture` and `GradientType` are exported by `@react-three/drei`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/GradientTexture.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/gradient-texture.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
