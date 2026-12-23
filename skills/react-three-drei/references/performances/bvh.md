---
source: https://drei.docs.pmnd.rs/performances/bvh
---

# Bvh

An abstraction around [gkjohnson/three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) to speed up raycasting exponentially. Use this component to wrap your scene, a sub-graph, a model or single mesh, and it will automatically compute boundsTree and assign acceleratedRaycast. This component is side-effect free, once unmounted or disabled it will revert to the original raycast.

## Signature / Usage

```jsx
<Canvas>
  <Bvh firstHitOnly>
    <Scene />
  </Bvh>
</Canvas>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| enabled | `boolean` | `true` | Enable the BVH |
| firstHitOnly | `boolean` | `false` | Use `.raycastFirst` to retrieve hits which is generally faster |
| strategy | `SplitStrategy` | `SAH` | Split strategy; `SAH` is slowest to construct, fastest runtime, least memory |
| verbose | `boolean` | `false` | Print out warnings encountered during tree construction |
| setBoundingBox | `boolean` | `true` | Set the bounding box for the geometry once the BVH has been constructed |
| maxDepth | `number` | `40` | The maximum depth to allow the tree to build to |
| maxLeafTris | `number` | `10` | The number of triangles to aim for in a leaf node |
| indirect | `boolean` | `false` | Experimental. Keep the index buffer (or lack thereof) and store the BVH layout in a separate buffer |

Other `group` props are passed through.

## Notes

- The published type block names the option `splitStrategy?: 'CENTER' | 'AVERAGE' | 'SAH'`. v10.7.9 has `strategy?: SplitStrategy`; pass the `CENTER`, `AVERAGE` or `SAH` constant exported by `three-mesh-bvh`.
- The published description of `indirect` says "If false" twice. According to the `three-mesh-bvh` 0.8.3 README the geometry index is modified unless `indirect` is `true`.
- The tree is built once, in a mount effect; later prop changes and meshes added afterwards are not processed. Meshes that already have a `boundsTree` or a custom `raycast` are skipped.
- "once unmounted or disabled it will revert to the original raycast" holds only for unmounting in v10.7.9: the effect has an empty dependency array, so setting `enabled={false}` after mount does not restore the original raycast.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Bvh.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/bvh.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
