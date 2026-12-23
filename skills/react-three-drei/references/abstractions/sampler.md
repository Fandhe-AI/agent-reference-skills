---
source: https://drei.docs.pmnd.rs/abstractions/sampler
---

# Sampler

Declarative abstraction around MeshSurfaceSampler & InstancedMesh.
It samples points from the passed mesh and transforms an InstancedMesh's matrix to distribute instances on the points.

Check the demos & code for more.

## Signature / Usage

You can either pass a Mesh and InstancedMesh as children:

```tsx
// This simple example scatters 1000 spheres on the surface of the sphere mesh.
<Sampler
  weight={'normal'} // the name of the attribute to be used as sampling weight
  transform={transformPoint} // a function that transforms each instance given a sample. See the examples for more.
  count={16} // Number of samples
>
  <mesh>
    <sphereGeometry args={[2]} />
  </mesh>

  <instancedMesh args={[null, null, 1_000]}>
    <sphereGeometry args={[0.1]} />
  </instancedMesh>
</Sampler>
```

or use refs when you can't compose declaratively:

Adapted (not in the official docs): close the elements, attach the `instances` ref and pass a mesh to `useRef`.

```tsx
const { nodes } = useGLTF('my/mesh/url')
const mesh = useRef(nodes.MyMesh)
const instances = useRef()

return <>
  <instancedMesh ref={instances} args={[null, null, 1_000]}>
    <sphereGeometry args={[0.1]} />
  </instancedMesh>

  <Sampler mesh={mesh} instances={instances} />
</>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| mesh | `React.RefObject<Mesh>` | first `Mesh` child | Mesh to sample from; does not need to be in the scene graph |
| instances | `React.RefObject<InstancedMesh>` | first instanced child | InstancedMesh to transform |
| weight | `string` | — | Name of the attribute used as sampling weight |
| transform | `(payload: TransformPayload, i: number) => void` | — | Mutates `payload.dummy` for each instance; `position`, `normal`, `color` and `sampledMesh` are provided |
| count | `number` | `16` | Number of samples |

## Notes

- The number of instances that are placed is `count` (default 16). The `1000` in the example comment is the capacity of the `instancedMesh`, not the number of samples.
- The ref example is adapted: the published snippet leaves `<sphereGeometry>` and `<Sampler>` unclosed, never attaches the `instances` ref, and passes `nodes` (not a mesh) to `useRef`. Replace `MyMesh` with the name of the mesh in your model.
- `transformPoint` in the first example is a function you write.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Sampler.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/sampler.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ComputedAttribute](./computed-attribute.md)
