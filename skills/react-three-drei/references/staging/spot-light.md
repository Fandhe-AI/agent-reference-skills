---
source: https://drei.docs.pmnd.rs/staging/spot-light
---

# SpotLight

A Volumetric spotlight.

## Signature / Usage

```jsx
<SpotLight
  distance={5}
  angle={0.15}
  attenuation={5}
  anglePower={5} // Diffuse-cone anglePower (default: 5)
/>
```

Optionally you can provide a depth-buffer which converts the spotlight into a soft particle.

Adapted (not in the official docs): the closing line is added.

```jsx
function Foo() {
  const depthBuffer = useDepthBuffer()
  return <SpotLight depthBuffer={depthBuffer} />
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| distance | `number` | `5` | Distance of the light and length of the cone |
| angle | `number` | `0.15` | Angle of the light |
| attenuation | `number` | `5` | Distance over which the cone fades |
| anglePower | `number` | `5` | Diffuse-cone anglePower |
| radiusTop | `number` | `0.1` | Radius of the cone at the light |
| radiusBottom | `number` | `angle * 7` | Radius of the cone at the far end |
| opacity | `number` | `1` | Opacity of the cone |
| color | `string \| number` | `'white'` | Color of the light and the cone |
| volumetric | `boolean` | `true` | Draw the cone |
| depthBuffer | `DepthTexture` | — | Depth texture, see [useDepthBuffer](../misc/use-depth-buffer.md) |
| debug | `boolean` | `false` | Show a `spotLightHelper` |
| children | `React.ReactNode` | — | A single [SpotLightShadow](./spot-light-shadow.md) |

Other `spotLight` props are passed through.

## Notes

- The light has `castShadow` on by default; shadows also need `<Canvas shadows>`.
- `children` are cloned with a reference to the light, so pass exactly one element.
- Adapted: the published second example stops before its closing `}`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/SpotLight.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/materials/SpotLightMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/spot-light.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [SpotLightShadow](./spot-light-shadow.md)
- [useDepthBuffer](../misc/use-depth-buffer.md)
