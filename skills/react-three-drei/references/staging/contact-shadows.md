---
source: https://drei.docs.pmnd.rs/staging/contact-shadows
---

# ContactShadows

A [contact shadow](https://threejs.org/examples/#webgl_shadow_contact) implementation, facing upwards (positive Y) by default. `scale` can be a positive number or a 2D array `[x: number, y: number]`.

## Signature / Usage

```jsx
<ContactShadows opacity={1} scale={10} blur={1} far={10} resolution={256} color="#000000" />
```

Since this is a rather expensive effect you can limit the amount of frames it renders when your objects are static. For instance making it render only once:

```jsx
<ContactShadows frames={1} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| opacity | `number` | `1` | Opacity of the shadow plane |
| width | `number` | `1` | Width, multiplied by `scale` |
| height | `number` | `1` | Height, multiplied by `scale` |
| blur | `number` | `1` | Amount of blur |
| near | `number` | `0` | Near plane of the shadow camera |
| far | `number` | `10` | Far plane of the shadow camera |
| smooth | `boolean` | `true` | Runs a second, weaker blur pass |
| resolution | `number` | `512` | Buffer resolution |
| frames | `number` | `Infinity` | How many frames it renders |
| scale | `number \| [x: number, y: number]` | `10` | Size of the plane |
| color | `THREE.ColorRepresentation` | `'#000000'` | Shadow color |
| depthWrite | `boolean` | `false` | `depthWrite` of the plane material |

Other `group` props are passed through. `renderOrder` goes to the plane mesh.

## Notes

- It films the whole scene from the plane with an override material, so it needs neither lights nor `<Canvas shadows>`.
- The frame counter is a local variable, so it starts again at 0 whenever the component re-renders; `frames={1}` then renders the shadow once more.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/ContactShadows.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/contact-shadows.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [AccumulativeShadows](./accumulative-shadows.md)
- [Shadow](./shadow.md)
- [Stage](./stage.md)
