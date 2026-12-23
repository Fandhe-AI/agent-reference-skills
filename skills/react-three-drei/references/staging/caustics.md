---
source: https://drei.docs.pmnd.rs/staging/caustics
---

# Caustics

Caustics are swirls of light that appear when light passes through transmissive surfaces. This component uses a raymarching technique to project caustics onto a catcher plane. It is based on [github/N8python/caustics](https://github.com/N8python/caustics).

## Signature / Usage

It will create a transparent plane that blends the caustics of the objects it receives into your scene. It will only render once and not take resources any longer!

Make sure to use the `debug` flag to help you stage your contents. Like [ContactShadows](./contact-shadows.md) and [AccumulativeShadows](./accumulative-shadows.md) the plane faces Y up. It is recommended to use [leva](https://github.com/pmndrs/leva) to configure the props as some can be micro fractional depending on the models (intensity, worldRadius, ior and backsideIOR especially).

Adapted (not in the official docs): `<WineGlass>` is self-closed.

```jsx
<Caustics debug backside lightSource={[2.5, 5, -2.5]}>
  <Bottle />
  <WineGlass />
</Caustics>
```

Sometimes you want to combine caustics for even better visuals, or if you want to emulate multiple lightsources. Use the `causticsOnly` flag in such cases and it will use the model inside only for calculations. Since all loaders in Fiber should be cached there is no expense or memory overhead doing this.

```jsx
<Caustics backside lightSource={[2.5, 5, -2.5]} >
  <WineGlass />
</Caustics>
<Caustics causticsOnly backside lightSource={[-2.5, 5, 2.5]} ior={0.79} worldRadius={0.0124}>
  <WineGlass />
</Caustics>
```

The light source can either be defined by prop or by reference. Use the latter if you want to control the light source, for instance in order to move or animate it. Runtime caustics with frames set to `Infinity`, a low resolution and no backside can be feasible.

Adapted (not in the official docs): `<object3d>` is written as `<object3D>`.

```jsx
const lightSource = useRef()

<Caustics frames={Infinity} resolution={256} lightSource={lightSource} >
  <WineGlass />
</Caustics>
<object3D ref={lightSource} position={[2.5, 5, -2.5]} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| frames | `number` | `1` | How many frames it will render, set it to `Infinity` for runtime |
| debug | `boolean` | — | Enables visual cues to help you stage your scene |
| causticsOnly | `boolean` | `false` | Will display caustics only and skip the models |
| backside | `boolean` | `false` | Will include back faces and enable the `backsideIOR` prop |
| ior | `number` | `1.1` | The IOR refraction index |
| backsideIOR | `number` | `1.1` | The IOR refraction index for back faces (only available when `backside` is enabled) |
| worldRadius | `number` | `0.3125` | The texel size |
| intensity | `number` | `0.05` | Intensity of the projected caustics |
| color | `ReactThreeFiber.Color` | `'white'` | Caustics color |
| resolution | `number` | `2024` | Buffer resolution |
| lightSource | `[x: number, y: number, z: number] \| React.RefObject<THREE.Object3D>` | `[5, 5, 5]` | Camera position, it will point towards the contents bounds center |

Other `group` props are passed through.

## Notes

- Corrected from the official docs: the type comment gives `2048` as the default of `resolution`; the default is `2024` — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Caustics.tsx>
- Corrected from the official docs: `<object3d>` is not a valid element. Fiber only upper-cases the first letter of the element name (`Object3d`), which is not part of the `THREE` namespace, so the published example throws; the class is `Object3D` — `toPascalCase` in <https://registry.npmjs.org/@react-three/fiber/-/fiber-9.8.2.tgz> (`dist/events-*.esm.js`)
- Corrected from the official docs: the first example leaves `<WineGlass>` unclosed, which is not valid JSX.
- The published type marks `causticsOnly` and `backside` as required, so TypeScript asks for them, although both have a default.
- The frame counter is a local variable, so it starts again at 0 whenever the component re-renders; `frames={1}` then renders the caustics once more.
- `Bottle` and `WineGlass` stand for your own components. Adjacent elements in the examples need a parent or fragment.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Caustics.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/caustics.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [MeshTransmissionMaterial](../shaders/mesh-transmission-material.md)
- [AccumulativeShadows](./accumulative-shadows.md)
