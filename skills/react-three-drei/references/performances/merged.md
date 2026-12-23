---
source: https://drei.docs.pmnd.rs/performances/merged
---

# Merged

This creates instances for existing meshes and allows you to use them cheaply in the same scene graph. Each type will cost you exactly one draw call, no matter how many you use. `meshes` has to be a collection of pre-existing THREE.Mesh objects.

## Signature / Usage

```jsx
<Merged meshes={[box, sphere]}>
  {(Box, Sphere) => (
    <>
      <Box position={[-2, -2, 0]} color="red" />
      <Box position={[-3, -3, 0]} color="tomato" />
      <Sphere scale={0.7} position={[2, 1, 0]} color="green" />
      <Sphere scale={0.7} position={[3, 2, 0]} color="teal" />
    </>
  )}
</Merged>
```

You may also use object notation, which is good for loaded models.

```jsx
function Model({ url }) {
  const { nodes } = useGLTF(url)
  return (
    <Merged meshes={nodes}>
      {({ Screw, Filter, Pipe }) => (
        <>
          <Screw />
          <Filter position={[1, 2, 3]} />
          <Pipe position={[4, 5, 6]} />
        </>
      )}
    </Merged>
  )
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| meshes | `THREE.Mesh[] \| Record<string, THREE.Object3D>` | required | Meshes to instance |
| children | `(...instances) => React.ReactNode` | required | Render function; receives one component per mesh (array) or an object keyed like `meshes` |

Other [Instances](./instances.md) props are passed to every `Instances` it creates.

## Notes

- With object notation, keys whose value is not a mesh are removed with `delete` from the object you pass. Passing the `nodes` of `useGLTF` therefore also changes the cached result.
- The page has no `sourcecode` entry upstream; `Merged` is implemented in `Instances.tsx`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Instances.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/merged.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Instances](./instances.md)
- [useGLTF](../loaders/gltf-use-gltf.md)
