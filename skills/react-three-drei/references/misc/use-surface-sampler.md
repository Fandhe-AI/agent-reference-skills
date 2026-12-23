---
source: https://drei.docs.pmnd.rs/misc/use-surface-sampler
---

# useSurfaceSampler

A hook to obtain the result of the [`<Sampler />`](../abstractions/sampler.md) as a buffer. Useful for driving anything other than `InstancedMesh` via the Sampler.

## Signature / Usage

```js
const buffer = useSurfaceSampler(
  mesh, // Mesh to sample
  count, // [Optional] Number of samples (default: 16)
  transform, // [Optional] Transformation function. Same as in `<Sampler />`
  weight, // [Optional] Same as in `<Sampler />`
  instancedMesh // [Optional] Instanced mesh to scatter
)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| mesh | `React.RefObject<Mesh>` | required | Mesh to sample |
| count | `number` | `16` | Number of samples |
| transform | `TransformFn` | — | Transformation function, same as in `<Sampler />` |
| weight | `string` | — | Name of the weight attribute |
| instanceMesh | `React.RefObject<InstancedMesh> \| null` | — | Instanced mesh to scatter |

The hook returns an `InstancedBufferAttribute` with 16 values (one matrix) per sample.

## Notes

- The page has no `sourcecode` entry upstream; the hook is implemented in `Sampler.tsx`.
- The sampling effect depends on `transform` and stores a new buffer in state. Pass a stable function: an inline `transform` changes on every render, so the effect and the re-render trigger each other endlessly.
- With `transform`, the hook does not place `dummy` at the sample; set `dummy.position` from `position` yourself.
- The buffer is allocated from the first `count`; a larger `count` later does not enlarge it.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Sampler.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-surface-sampler.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Sampler](../abstractions/sampler.md)
