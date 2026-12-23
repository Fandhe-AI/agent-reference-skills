---
source: https://drei.docs.pmnd.rs/gizmos/helper-use-helper
---

# Helper / useHelper

A hook for a quick way to add helpers to existing nodes in the scene. It handles removal of the helper on unmount and auto-updates it by default.

## Signature / Usage

```jsx
const mesh = useRef()
useHelper(mesh, BoxHelper, 'cyan')
useHelper(condition && mesh, BoxHelper, 'red') // you can pass false instead of the object ref to hide the helper

<mesh ref={mesh} ... />
```

or with `Helper`:

```jsx
<mesh>
  <boxGeometry />
  <meshBasicMaterial />

  <Helper type={BoxHelper} args={['royalblue']} />
  <Helper type={VertexNormalsHelper} args={[1, 0xff0000]} />
</mesh>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| object3D | `React.RefObject<Object3D> \| Falsey` | required | `useHelper`: target object; pass `false` to hide the helper |
| helperConstructor | `new (...args: any[]) => any` | required | `useHelper`: helper class |
| ...args | `remaining constructor arguments` | — | `useHelper`: arguments after the object |
| type | `helper class` | required | `Helper`: helper class |
| args | `remaining constructor arguments` | `[]` | `Helper`: arguments after the object |

`useHelper` returns a ref to the helper instance.

## Notes

- `BoxHelper` comes from `three`; `VertexNormalsHelper` comes from the three.js addons.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Helper.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/gizmos/helper-use-helper.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
