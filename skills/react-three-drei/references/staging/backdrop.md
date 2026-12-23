---
source: https://drei.docs.pmnd.rs/staging/backdrop
---

# Backdrop

A curved plane, like a studio backdrop. This is for presentational purposes, to break up light and shadows more interestingly.

## Signature / Usage

```jsx
<Backdrop
  floor={0.25} // Stretches the floor segment, 0.25 by default
  segments={20} // Mesh-resolution, 20 by default
>
  <meshStandardMaterial color="#353540" />
</Backdrop>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| floor | `number` | `0.25` | Stretches the floor segment |
| segments | `number` | `20` | Mesh resolution |
| receiveShadow | `boolean` | — | Passed to the inner mesh |
| children | `React.ReactNode` | — | Material of the backdrop mesh |

Other `group` props are passed through.

## Notes

- `receiveShadow` is not in the published example; set it to let the backdrop catch shadows.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Backdrop.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/backdrop.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Stage](./stage.md)
- [ContactShadows](./contact-shadows.md)
