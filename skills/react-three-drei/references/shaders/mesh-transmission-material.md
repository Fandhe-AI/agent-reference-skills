---
source: https://drei.docs.pmnd.rs/shaders/mesh-transmission-material
---

# MeshTransmissionMaterial

An improved THREE.MeshPhysicalMaterial. It acts like a normal PhysicalMaterial in terms of transmission support, thickness, ior, roughness, etc., but has chromatic aberration, noise-based roughness blur, (primitive) anisotropic blur support, and unlike the original it can "see" other transmissive or transparent objects which leads to improved visuals.

Although it should be faster than MPM keep in mind that it can still be expensive as it causes an additional render pass of the scene. Low samples and low resolution will make it faster. If you use roughness consider using a tiny resolution, for instance 32x32 pixels, it will still look good but perform much faster.

For performance and visual reasons the host mesh gets removed from the render-stack temporarily. If you have other objects that you don't want to see reflected in the material just add them to the parent mesh as children.

## Signature / Usage

```jsx
return (
  <mesh geometry={geometry} {...props}>
    <MeshTransmissionMaterial />
```

If each material rendering the scene on its own is too expensive you can share a buffer texture. Either by enabling `transmissionSampler` which would use the threejs-internal buffer that MeshPhysicalMaterials use. This might be faster, the downside is that no transmissive material can "see" other transparent or transmissive objects.

```jsx
<mesh geometry={torus}>
  <MeshTransmissionMaterial transmissionSampler />
</mesh>
<mesh geometry={sphere}>
  <MeshTransmissionMaterial transmissionSampler />
</mesh>
```

Or, by passing a texture to `buffer` manually, for instance using useFBO.

```jsx
const buffer = useFBO()
useFrame((state) => {
  state.gl.setRenderTarget(buffer)
  state.gl.render(state.scene, state.camera)
  state.gl.setRenderTarget(null)
})
return (
  <>
    <mesh geometry={torus}>
      <MeshTransmissionMaterial buffer={buffer.texture} />
    </mesh>
    <mesh geometry={sphere}>
      <MeshTransmissionMaterial buffer={buffer.texture} />
    </mesh>
```

Or a PerspectiveCamera.

```jsx
<PerspectiveCamera makeDefault fov={75} position={[10, 0, 15]} resolution={1024}>
  {(texture) => (
    <>
      <mesh geometry={torus}>
        <MeshTransmissionMaterial buffer={texture} />
      </mesh>
      <mesh geometry={sphere}>
        <MeshTransmissionMaterial buffer={texture} />
      </mesh>
    </>
  )}
```

This would mimic the default MeshPhysicalMaterial behaviour, these materials won't "see" one another, but at least they would pick up on everything else, including transmissive or transparent objects.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| transmission | `number` | `1` | Transmission |
| thickness | `number` | `0` | Thickness (refraction) |
| backsideThickness | `number` | `0` | Backside thickness (when backside is true) |
| backsideEnvMapIntensity | `number` | `1` | `envMapIntensity` used for the backside pass |
| roughness | `number` | `0` | Roughness (blur) |
| chromaticAberration | `number` | `0.05` | Chromatic aberration |
| anisotropicBlur | `number` | `0.1` | Anisotropic blur |
| anisotropy | `number` | — | Used as the value of `anisotropicBlur` when that prop is not set |
| distortion | `number` | `0` | Distortion |
| distortionScale | `number` | `0.5` | Distortion scale |
| temporalDistortion | `number` | `0` | Temporal distortion (speed of movement) |
| buffer | `THREE.Texture` | own FBO | The scene rendered into a texture (use it to share a texture between materials) |
| transmissionSampler | `boolean` | `false` | Use the three.js transmission sampler texture generated once for all transmissive materials; such materials can't see other transparent or transmissive objects and you have no control over the buffer and its resolution |
| backside | `boolean` | `false` | Render the backside of the material (more cost, better results) |
| resolution | `number` | fullscreen | Resolution of the local buffer |
| backsideResolution | `number` | `resolution` | Resolution of the local buffer for backfaces |
| samples | `number` | `10` | Refraction samples |
| background | `THREE.Texture \| THREE.Color` | — | Buffer scene background (a texture, a cubetexture or a color) |

Other `meshPhysicalMaterial` props are passed through.

## Notes

- The published type comments say `samples` defaults to `6` and `chromaticAberration` to `0.03`; v10.7.9 uses `10` and `0.05`.
- In v10.7.9 the host mesh is not removed during the buffer pass: its material is swapped for a material that renders nothing. Children of that mesh are therefore still rendered into the buffer, which differs from the description above (from reading the source, not run).
- The extra passes run only while the material uses its own buffer: they are skipped with `buffer`, with `transmissionSampler`, and when the material is invisible or `transmission` is `0`.
- In the `useFBO` example the meshes that sample `buffer.texture` are also drawn into `buffer`. WebGL does not allow sampling the render target being written, so hide those meshes during that pass (from reading the example, not run).
- The examples elide some closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshTransmissionMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/mesh-transmission-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useFBO](../misc/fbo-use-fbo.md)
- [PerspectiveCamera](../cameras/perspective-camera.md)
- [MeshRefractionMaterial](./mesh-refraction-material.md)
