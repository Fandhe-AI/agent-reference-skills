---
source: https://drei.docs.pmnd.rs/gizmos/grid
---

# Grid

A y-up oriented, shader-based grid implementation.

## Signature / Usage

```jsx
<Grid />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| cellSize | `number` | `0.5` | Cell size |
| cellThickness | `number` | `0.5` | Cell thickness |
| cellColor | `THREE.ColorRepresentation` | black | Cell color |
| sectionSize | `number` | `1` | Section size |
| sectionThickness | `number` | `1` | Section thickness |
| sectionColor | `THREE.ColorRepresentation` | `#2080ff` | Section color |
| followCamera | `boolean` | `false` | Follow camera |
| infiniteGrid | `boolean` | `false` | Display the grid infinitely |
| fadeDistance | `number` | `100` | Fade distance |
| fadeStrength | `number` | `1` | Fade strength |
| fadeFrom | `number` | `1` (camera) | Fade from camera (1) or origin (0), or somewhere in between |
| side | `THREE.Side` | `THREE.BackSide` | Material side |
| args | `ConstructorParameters<typeof THREE.PlaneGeometry>` | — | Default plane-geometry arguments |

Other `mesh` props are passed through.

## Notes

- `side` exists in the implementation but not in the published type block.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Grid.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/gizmos/grid.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
