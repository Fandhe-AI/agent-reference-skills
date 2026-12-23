---
source: https://drei.docs.pmnd.rs/staging/sparkles
---

# Sparkles

Floating, glowing particles.

## Signature / Usage

Adapted (not in the official docs): the `args` of the official Storybook story are written as JSX props.

```jsx
<Sparkles color="orange" size={5} opacity={1} count={100} speed={0.3} noise={1} />
```

Custom shaders are allowed. Sparkles will use the following attributes and uniforms:

```glsl
attribute float size;
attribute float speed;
attribute float opacity;
attribute vec3 noise;
attribute vec3 color;
```

```json
{ "time": 0, "pixelRatio": 1 }
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| count | `number` | `100` | Number of particles |
| speed | `number \| Float32Array` | `1` | Speed of particles |
| opacity | `number \| Float32Array` | `1` | Opacity of particles |
| color | `THREE.ColorRepresentation \| Float32Array` | white | Color of particles |
| size | `number \| Float32Array` | random between 0 and 1 | Size of particles |
| scale | `number \| [number, number, number] \| THREE.Vector3` | `1` | The space the particles occupy |
| noise | `number \| [number, number, number] \| THREE.Vector3 \| Float32Array` | `1` | Movement factor |
| children | `React.ReactNode` | — | Your own material, replaces the default one |

Other `points` props are passed through.

## Notes

- Corrected from the official docs: the type comment gives `100` as the default of `color`; without `color` the particles are white — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Sparkles.tsx>
- The published page shows only the prop types, so the usage example comes from <https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/Sparkles.stories.tsx>.
- The per-particle arrays for `size`, `opacity`, `speed` and `noise` are rebuilt only when that prop changes, not when `count` does. Give `Sparkles` a `key` that depends on `count` if you change it at runtime (from reading the source, not run).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Sparkles.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/sparkles.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Stars](./stars.md)
- [Points](../performances/points.md)
