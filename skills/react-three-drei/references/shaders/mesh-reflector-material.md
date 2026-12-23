---
source: https://drei.docs.pmnd.rs/shaders/mesh-reflector-material
---

# MeshReflectorMaterial

Easily add reflections and/or blur to any mesh. It takes surface roughness into account for a more realistic effect. This material extends from [THREE.MeshStandardMaterial](https://threejs.org/docs/#api/en/materials/MeshStandardMaterial) and accepts all its props.

## Signature / Usage

```jsx
<mesh>
  <planeGeometry />
  <MeshReflectorMaterial
    blur={[0, 0]} // Blur ground reflections (width, height), 0 skips blur
    mixBlur={0} // How much blur mixes with surface roughness (default = 1)
    mixStrength={1} // Strength of the reflections
    mixContrast={1} // Contrast of the reflections
    resolution={256} // Off-buffer resolution, lower=faster, higher=better quality, slower
    mirror={0} // Mirror environment, 0 = texture colors, 1 = pick up env colors
    depthScale={0} // Scale the depth factor (0 = no depth, default = 0)
    minDepthThreshold={0.9} // Lower edge for the depthTexture interpolation (default = 0)
    maxDepthThreshold={1} // Upper edge for the depthTexture interpolation (default = 0)
    depthToBlurRatioBias={0.25} // Adds a bias factor to the depthTexture before calculating the blur amount [blurFactor = blurTexture * (depthTexture + bias)]. It accepts values between 0 and 1, default is 0.25. An amount > 0 of bias makes sure that the blurTexture is not too sharp because of the multiplication with the depthTexture
    distortion={1} // Amount of distortion based on the distortionMap texture
    distortionMap={distortionTexture} // The red channel of this texture is used as the distortion map. Default is null
    reflectorOffset={0.2} // Offsets the virtual camera that projects the reflection. Useful when the reflective surface is some distance from the object's origin (default = 0)
  />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| resolution | `number` | `256` | Off-buffer resolution, lower is faster, higher is better quality and slower |
| blur | `[number, number] \| number` | `[0, 0]` | Blur of the reflection (width, height), `0` skips blur; a number is used for both |
| mixBlur | `number` | `0` | How much blur mixes with surface roughness |
| mixStrength | `number` | `1` | Strength of the reflections |
| mixContrast | `number` | `1` | Contrast of the reflections |
| mirror | `number` | `0` | Mirror environment, 0 = texture colors, 1 = pick up env colors |
| depthScale | `number` | `0` | Scale of the depth factor, 0 = no depth |
| minDepthThreshold | `number` | `0.9` | Lower edge for the depthTexture interpolation |
| maxDepthThreshold | `number` | `1` | Upper edge for the depthTexture interpolation |
| depthToBlurRatioBias | `number` | `0.25` | Bias added to the depthTexture before calculating the blur amount |
| distortion | `number` | `1` | Amount of distortion based on the distortionMap texture |
| distortionMap | `THREE.Texture` | — | Texture whose red channel is used as the distortion map |
| reflectorOffset | `number` | `0` | Offsets the virtual camera that projects the reflection |

## Notes

- The comments in the official example give different defaults for three props. In v10.7.9 `mixBlur` is `0` (not `1`), `minDepthThreshold` is `0.9` and `maxDepthThreshold` is `1` (not `0`).
- Because `mixBlur` defaults to `0`, set it above `0` for `blur` to show (from reading the source, not run).
- The depth settings take effect only when `depthScale > 0`, and `distortion` only when a `distortionMap` is given.
- The reflection plane normal is the local `+Z` axis of the parent mesh.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshReflectorMaterial.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/materials/MeshReflectorMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/mesh-reflector-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useTexture](../loaders/texture-use-texture.md)
