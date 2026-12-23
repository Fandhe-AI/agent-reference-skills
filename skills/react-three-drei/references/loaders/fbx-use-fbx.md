---
source: https://drei.docs.pmnd.rs/loaders/fbx-use-fbx
---

# Fbx / useFBX

A convenience hook that uses `useLoader` and `FBXLoader`:

## Signature / Usage

```jsx
useFBX(url)

function SuzanneFBX() {
  let fbx = useFBX('suzanne/suzanne.fbx')
  return <primitive object={fbx} />
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| path | `string` | required | FBX file URL: argument of `useFBX`, `path` prop of `Fbx` |

`Fbx` also accepts the [Clone](../abstractions/clone.md) props except `object`.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- `useFBX` returns a `Group`; the `Fbx` component renders a clone of its first child only.
- `useFBX.preload(path)` and `useFBX.clear(input)` are also available.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Fbx.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/fbx-use-fbx.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Clone](../abstractions/clone.md)
- [useGLTF](./gltf-use-gltf.md)
