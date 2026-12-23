---
source: https://drei.docs.pmnd.rs/staging/shadow
---

# Shadow

A cheap canvas-texture-based circular gradient.

## Signature / Usage

```jsx
<Shadow
  color="black"
  colorStop={0}
  opacity={0.5}
  fog={false} // Reacts to fog (default=false)
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| color | `Color \| number \| string` | `'black'` | Color of the gradient |
| colorStop | `number` | `0` | Where the gradient starts to fade, 0 to 1 |
| opacity | `number` | `0.5` | Opacity |
| fog | `boolean` | `false` | Reacts to fog |
| depthWrite | `boolean` | `false` | `depthWrite` of the material |

Other `mesh` props are passed through.

## Notes

- It does not react to lights or objects; position and scale it yourself. It lies flat (`rotation-x={-Math.PI / 2}`) by default.
- The gradient is drawn with `document.createElement('canvas')`, so it needs a DOM.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Shadow.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/shadow.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ContactShadows](./contact-shadows.md)
