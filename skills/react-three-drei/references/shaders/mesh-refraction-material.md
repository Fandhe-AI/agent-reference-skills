---
source: https://drei.docs.pmnd.rs/shaders/mesh-refraction-material
---

# MeshRefractionMaterial

A convincing Glass/Diamond refraction material.

## Signature / Usage

If you want it to reflect other objects in the scene you best pair it with a cube-camera.

```jsx
<CubeCamera>
  {(texture) => (
    <mesh geometry={diamondGeometry} {...props}>
      <MeshRefractionMaterial envMap={texture} />
    </mesh>
  )}
</CubeCamera>
```

Otherwise just pass it an environment map.

```jsx
const texture = useLoader(RGBELoader, "/textures/royal_esplanade_1k.hdr")
return (
  <mesh geometry={diamondGeometry} {...props}>
    <MeshRefractionMaterial envMap={texture} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| envMap | `THREE.CubeTexture \| THREE.Texture` | required | Environment map |
| bounces | `number` | `3` | Number of ray-cast bounces, it can be expensive to have too many |
| ior | `number` | `2.4` | Refraction index |
| fresnel | `number` | `0` | Fresnel (strip light) |
| aberrationStrength | `number` | `0` | RGB shift intensity, can be expensive |
| color | `ReactThreeFiber.Color` | `'white'` | Color |
| fastChroma | `boolean` | `true` | If this is on it uses fewer ray casts for the RGB shift sacrificing physical accuracy |

Other `shaderMaterial` props are passed through.

## Notes

- The published type comment says `bounces` defaults to `2`; v10.7.9 uses `3`.
- The BVH is built from the parent geometry once, on mount; later geometry changes are not picked up.
- Changing `aberrationStrength` between `0` and a positive value, or toggling `fastChroma`, creates a new material that does not get the BVH again (from reading the source, not run). Remount the component instead.
- Do not pass a `ref`: it replaces the internal ref that the per-frame update reads, which then is `null` (from reading the source, not run).
- `RGBELoader` in the last example is deprecated since three r180 in favor of `HDRLoader`. See <https://github.com/mrdoob/three.js/blob/r180/examples/jsm/loaders/RGBELoader.js>.
- The last example elides its closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/MeshRefractionMaterial.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/materials/MeshRefractionMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/mesh-refraction-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [CubeCamera](../cameras/cube-camera.md)
- [MeshTransmissionMaterial](./mesh-transmission-material.md)
