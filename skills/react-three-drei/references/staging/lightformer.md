---
source: https://drei.docs.pmnd.rs/staging/lightformer
---

# Lightformer

This component draws flat rectangles, circles or rings, mimicking the look of a light-former. You can set the output `intensity`, which will effect emissiveness once you put it into an HDRI [`<Environment>`](./environment.md), where it mostly belong. It will act like a real light without the expense, you can have as many as you want.

## Signature / Usage

Adapted (not in the official docs): the comment on `target` gives the default of v10.7.9, and the closing tag is added.

```jsx
<Environment>
  <Lightformer
    form="rect" // circle | ring | rect (optional, default = rect)
    intensity={1} // power level (optional = 1)
    color="white" // (optional = white)
    scale={[10, 5]} // Scale it any way you prefer (optional = [1, 1])
    target={[0, 0, 0]} // Target position (optional = [0, 0, 0])
  />
</Environment>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| form | `'circle' \| 'ring' \| 'rect' \| 'plane' \| 'box' \| any` | `'rect'` | Shape, or a geometry component of your own |
| intensity | `number` | `1` | Power level, multiplies the color |
| color | `ReactThreeFiber.Color` | `'white'` | Color |
| scale | `number \| [number, number, number] \| [number, number]` | `1` | Scale it any way you prefer |
| target | `boolean \| [number, number, number] \| THREE.Vector3` | `[0, 0, 0]` | Target position; `true` is the origin, `false` turns aiming off |
| args | `any[]` | — | Arguments of the geometry |
| map | `THREE.Texture` | — | Map of the default material |
| toneMapped | `boolean` | `false` | `toneMapped` of the default material |
| light | `Partial<ThreeElements['pointLight']>` | — | Adds a real `pointLight` with these props |
| children | `React.ReactNode` | — | Replaces the default material |

Other `mesh` props are passed through.

## Notes

- Corrected from the official docs: the comment gives `undefined` as the default of `target`; it is `[0, 0, 0]`, so a light-former faces the origin unless `rotation` is set — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Lightformer.tsx>
- `target` is ignored when `rotation` is set. `color` and `intensity` are not applied when you pass `children` or `material`.
- Adapted: the published example stops before `</Environment>`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Lightformer.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/lightformer.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Environment](./environment.md)
