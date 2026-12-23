---
source: https://drei.docs.pmnd.rs/staging/resize
---

# Resize

Calculates a boundary box and scales its children so the highest dimension is constrained by 1. NB: proportions are preserved.

## Signature / Usage

```jsx
<Resize>
  <mesh />
</Resize>
```

You can also specify the dimension to be constrained by:

Adapted (not in the official docs): `<Box>` is self-closed.

```jsx
<Resize height>
  <Box args={[70, 40, 20]} />
</Resize>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| width | `boolean` | — | Constrained by width dimension (x axis) |
| height | `boolean` | — | Constrained by height dimension (y axis) |
| depth | `boolean` | — | Constrained by depth dimension (z axis) |
| box3 | `THREE.Box3` | — | You can optionally pass the Box3, otherwise will be computed |
| precise | `boolean` | `true` | See [Box3.setFromObject](https://threejs.org/docs/index.html?q=box3#api/en/math/Box3.setFromObject) |

Other `group` props are passed through.

## Notes

- Corrected from the official docs: the `height` example leaves `<Box>` unclosed, which is not valid JSX.
- If several of `width`, `height` and `depth` are set, `depth` wins over `height`, and `height` over `width`.
- Children are not a dependency of the measuring effect, so contents that change size later are not measured again on their own.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Resize.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/resize.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Center](./center.md)
- [Box](../shapes/mesh.md)
