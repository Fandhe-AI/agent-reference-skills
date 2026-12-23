---
source: https://drei.docs.pmnd.rs/misc/wireframe
---

# Wireframe

Renders an Antialiased, shader based wireframe on or around a geometry.

## Signature / Usage

Adapted (not in the official docs): the `//` comment among the JSX children is written as a JSX comment.

```jsx
<mesh>
  <geometry />
  <material />

  <Wireframe /> {/* Will apply wireframe on top of existing material on this mesh */}
</mesh>
```

Or pass a geometry:

Adapted (not in the official docs): `geometry={geometry | geometryRef}` is written as `geometry={geometryRef}`.

```jsx
<Wireframe
  geometry={geometryRef} // Will create the wireframe based on input geometry.

  // Other props
  simplify={false} // Remove some edges from wireframes
  fill={"#00ff00"} // Color of the inside of the wireframe
  fillMix={0} // Mix between the base color and the Wireframe 'fill'. 0 = base; 1 = wireframe
  fillOpacity={0.25} // Opacity of the inner fill
  stroke={"#ff0000"} // Color of the stroke
  strokeOpacity={1} // Opacity of the stroke
  thickness={0.05} // Thinkness of the lines
  colorBackfaces={false} // Whether to draw lines that are facing away from the camera
  backfaceStroke={"#0000ff"} // Color of the lines that are facing away from the camera
  dashInvert={true} // Invert the dashes
  dash={false} // Whether to draw lines as dashes
  dashRepeats={4} // Number of dashes in one seqment
  dashLength={0.5} // Length of each dash
  squeeze={false} // Narrow the centers of each line segment
  squeezeMin={0.2} // Smallest width to squueze to
  squeezeMax={1} // Largest width to squeeze from
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| geometry | `THREE.BufferGeometry \| React.RefObject<THREE.BufferGeometry>` | — | Geometry to draw; without it the parent object's geometry is used |
| simplify | `boolean` | `false` | Remove some edges |
| fill / stroke / backfaceStroke | `ColorRepresentation` | `'#00ff00'` / `'#ff0000'` / `'#0000ff'` | Colors |
| fillMix / fillOpacity / strokeOpacity | `number` | `0` / `0.25` / `1` | Mix and opacities |
| thickness | `number` | `0.05` | Line thickness |
| colorBackfaces | `boolean` | `false` | Color lines facing away from the camera |
| dash / dashInvert | `boolean` | `false` / `true` | Dashed lines |
| dashRepeats / dashLength | `number` | `4` / `0.5` | Dash count and length |
| squeeze | `boolean` | `false` | Narrow segment centers |
| squeezeMin / squeezeMax | `number` | `0.2` / `1` | Squeeze range |

## Notes

- Without `geometry` it must be a child of a mesh, line or points object.
- Indexed geometry is converted to non-indexed geometry in place, with a console warning. `WireframeGeometry` is not supported.
- `<geometry />` and `<material />` stand for your own geometry and material.
- In the published examples, the `//` comment among the JSX children would be rendered as text, so it is a JSX comment here; `geometry={geometry | geometryRef}` means "either one" but evaluates as a bitwise OR, so `geometryRef` is passed.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Wireframe.tsx>, <https://github.com/pmndrs/drei/blob/v10.7.9/src/materials/WireframeMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/wireframe.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
