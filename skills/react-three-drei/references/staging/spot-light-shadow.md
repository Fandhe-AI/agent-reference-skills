---
source: https://drei.docs.pmnd.rs/staging/spot-light-shadow
---

# SpotLightShadow

A shadow caster that can help cast shadows of different patterns (textures) onto the scene.

## Signature / Usage

```jsx
<SpotLight>
  <SpotLightShadow
    distance={0.4} // Distance between the shadow caster and light
    alphaTest={0.5} // Sets the alpha value to be used when running an alpha test. See Material.alphaTest
    scale={1} //  Scale of the shadow caster plane
    map={undefined} // Texture - Pattern of the shadow
    shader={undefined} // Optional shader to run. Lets you add effects to the shadow map. See bellow
    width={512} // Width of the shadow map. The higher the more expnsive
    height={512} // Height of the shadow map. The higher the more expnsive
  />
</SpotLight>
```

An optional `shader` prop lets you run a custom shader to modify/add effects to your shadow texture. Treat the output of the shader like an alpha map where `1` is opaque and `0` is transparent.

```glsl
gl_FragColor = vec4(vec3(1.), 1.); // Opaque
gl_FragColor = vec4(vec3(0.), 1.); // Transparent
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| distance | `number` | `0.4` | Distance between the shadow caster and light, as a fraction of the distance to the target |
| alphaTest | `number` | `0.5` | Sets the alpha value to be used when running an alpha test. See `Material.alphaTest` |
| scale | `number` | `1` | Scale of the shadow caster plane |
| map | `Texture` | — | Pattern of the shadow |
| shader | `string` | — | Optional fragment shader to run. Lets you add effects to the shadow map |
| width | `number` | `512` | Width of the shadow map. The higher the more expensive |
| height | `number` | `512` | Height of the shadow map. The higher the more expensive |

### Uniforms and varyings of `shader`

| Type | Name | Notes |
| --- | --- | --- |
| `varying vec2` | `vUv` | UVs of the shadow casting plane |
| `uniform sampler2D` | `uShadowMap` | The texture provided to the `map` prop |
| `uniform float` | `uTime` | Current time |

## Notes

- It must be the direct child of [`SpotLight`](./spot-light.md), which hands it the light.
- `shader` is a complete fragment shader: declare the varying and the uniforms yourself and write to `gl_FragColor` inside `main()`.
- `uTime` counts the seconds since the component mounted.
- With `debug` on the `SpotLight` the caster plane becomes visible.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/SpotLight.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/spot-light-shadow.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [SpotLight](./spot-light.md)
- [useTexture](../loaders/texture-use-texture.md)
