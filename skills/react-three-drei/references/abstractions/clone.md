---
source: https://drei.docs.pmnd.rs/abstractions/clone
---

# Clone

Declarative abstraction around THREE.Object3D.clone. This is useful when you want to create a shallow copy of an existing fragment (and Object3D, Groups, etc) into your scene, for instance a group from a loaded GLTF. This clone is now re-usable, but it will still refer to the original geometries and materials.

## Signature / Usage

You create a shallow clone by passing a pre-existing object to the `object` prop.

```jsx
const { nodes } = useGLTF(url)
return (
  <Clone object={nodes.table} />
```

Or, multiple objects:

```jsx
<Clone object={[nodes.foo, nodes.bar]} />
```

You can dynamically insert objects, these will apply to anything that isn't a group or a plain object3d (meshes, lines, etc):

```jsx
<Clone object={nodes.table} inject={<meshStandardMaterial color="green" />} />
```

Or make inserts conditional:

Adapted (not in the official docs): remove the braces that wrap the `inject` function twice.

```jsx
<Clone object={nodes.table} inject={
  (object) => (object.name === 'table' ? <meshStandardMaterial color="green" /> : null)
} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| object | `THREE.Object3D \| THREE.Object3D[]` | required | Any pre-existing THREE.Object3D (groups, meshes, ...), or an array of objects |
| children | `React.ReactNode` | — | Children will be placed within the object, or within the group that holds arrayed objects |
| deep | `boolean \| 'materialsOnly' \| 'geometriesOnly'` | `false` | Can clone materials and/or geometries deeply |
| keys | `string[]` | built-in list | The property keys it will shallow-clone (material, geometry, visible, ...) |
| inject | `MeshProps \| React.ReactNode \| ((object: THREE.Object3D) => React.ReactNode)` | — | Can either spread over props or fill in JSX children, applies to every mesh within |
| castShadow | `boolean` | — | Short access castShadow, applied to every mesh within |
| receiveShadow | `boolean` | — | Short access receiveShadow, applied to every mesh within |

## Notes

- The conditional-insert example is adapted: the published snippet wraps the function in two pairs of braces (`inject={ {(object) => ...} }`), which is a syntax error. `inject` takes the function itself.
- The default `keys` list is defined in `createSpread` in the source. Objects containing a skinned mesh are cloned with `SkeletonUtils.clone` first.
- `useGLTF` in the example is a Drei loader hook (not covered by this skill yet).
- The first example elides the closing parenthesis of `return (`, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Clone.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/clone.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
