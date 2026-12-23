---
source: https://drei.docs.pmnd.rs/misc/use-box-projected-env
---

# useBoxProjectedEnv

The cheapest possible way of getting reflections in threejs. This will box-project the current environment map onto a plane. It returns an object that you need to spread over its material. The spread object contains a ref, onBeforeCompile and customProgramCacheKey. If you combine it with drei/CubeCamera you can "film" a single frame of the environment and feed it to the material, thereby getting realistic reflections at no cost. Align it with the position and scale properties.

## Signature / Usage

```jsx
const projection = useBoxProjectedEnv(
  [0, 0, 0], // Position
  [1, 1, 1] // Scale
)

<CubeCamera frames={1}>
  {(texture) => (
    <mesh>
      <planeGeometry />
      <meshStandardMaterial envMap={texture} {...projection} />
    </mesh>
  )}
</CubeCamera>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| position | `ReactThreeFiber.Vector3` | `new THREE.Vector3()` | Position of the projection box |
| size | `ReactThreeFiber.Vector3` | `new THREE.Vector3()` | Size of the projection box |

## Notes

- On mount, the hook sets `needsUpdate` on the material through the `ref` in the spread object.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useBoxProjectedEnv.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-box-projected-env.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [CubeCamera](../cameras/cube-camera.md)
