---
source: https://drei.docs.pmnd.rs/staging/stage
---

# Stage

Creates a "stage" with proper studio lighting, 0/0/0 top-centred, model-shadows, ground-shadows and optional zoom to fit. Make sure to set `makeDefault` on your controls when `adjustCamera` is true!

## Signature / Usage

By default it gives you contact shadows and auto-centering.

```jsx
<Stage adjustCamera intensity={0.5} shadows="contact" environment="city">
  <mesh />
</Stage>
```

For a little more realistic results enable accumulative shadows, which requires that the canvas, and models, can handle shadows.

```jsx
<Canvas shadows>
  <Stage shadows="accumulative">
    <mesh castShadow />
  </Stage>
</Canvas>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| preset | `'rembrandt' \| 'portrait' \| 'upfront' \| 'soft' \| { main: [x: number, y: number, z: number]; fill: [x: number, y: number, z: number] }` | `'rembrandt'` | Lighting setup |
| shadows | `boolean \| 'contact' \| 'accumulative' \| StageShadows` | `'contact'` | Controls the ground shadows |
| adjustCamera | `boolean \| number` | `true` | Optionally wraps and thereby centers the models using [`<Bounds>`](./bounds.md), can also be a margin (`true` is margin `1`) |
| environment | `PresetsType \| Partial<EnvironmentProps> \| null` | `'city'` | The default environment; `null` turns it off |
| intensity | `number` | `0.5` | The lighting intensity |
| center | `Partial<CenterProps>` | — | To adjust centering, see [Center](./center.md) |

### StageShadows

Accepts the props of [AccumulativeShadows](./accumulative-shadows.md), [RandomizedLight](./randomized-light.md) and [ContactShadows](./contact-shadows.md), and:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| type | `'contact' \| 'accumulative'` | required | Kind of ground shadow |
| offset | `number` | `0` | Shadow plane offset |
| bias | `number` | `-0.0001` | Shadow bias |
| normalBias | `number` | `0` | Shadow normal bias |
| size | `number` | `1024` | Shadow map size |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- Third-party CDN: the default `environment="city"` is an [Environment](./environment.md) preset, loaded from `https://raw.githack.com/pmndrs/drei-assets/456060a26bbeb8fdf79326f224b6d99b8bcce736/hdri/`. Presets are not meant for production and may fail; pass `environment={{ files: ... }}` with a file you host, or `null`.
- Corrected from the official docs: the published type of `environment` leaves out `null`, which v10.7.9 accepts — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Stage.tsx>
- `shadows={true}` only makes the main light cast shadows; the ground shadow needs `'contact'`, `'accumulative'` or an object with `type`.
- By default the contents are centered on the origin on all three axes and the ground shadow lies below them, at minus half their height.
- `group` props are accepted by the type but not applied: the remaining props go to `Bounds`, which ignores them.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Stage.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/stage.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Environment](./environment.md)
- [Bounds](./bounds.md)
- [Center](./center.md)
- [ContactShadows](./contact-shadows.md)
- [AccumulativeShadows](./accumulative-shadows.md)
