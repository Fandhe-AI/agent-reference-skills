---
source: https://drei.docs.pmnd.rs/staging/camera-shake
---

# CameraShake

A component for applying a configurable camera shake effect. Currently only supports rotational camera shake. Pass a ref to receive the `ShakeController` API.

If you use shake in combination with controls make sure to set the `makeDefault` prop on your controls.

## Signature / Usage

Adapted (not in the official docs): the `controls` entry is removed from `config`; `CameraShake` has no such prop.

```js
const config = {
  maxYaw: 0.1, // Max amount camera can yaw in either direction
  maxPitch: 0.1, // Max amount camera can pitch in either direction
  maxRoll: 0.1, // Max amount camera can roll in either direction
  yawFrequency: 0.1, // Frequency of the yaw rotation
  pitchFrequency: 0.1, // Frequency of the pitch rotation
  rollFrequency: 0.1, // Frequency of the roll rotation
  intensity: 1, // initial intensity of the shake
  decay: false, // should the intensity decay over time
  decayRate: 0.65, // if decay = true this is the rate at which intensity will reduce at
}

<CameraShake {...config} />
```

```ts
interface ShakeController {
  getIntensity: () => number
  setIntensity: (val: number) => void
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| intensity | `number` | `1` | Initial intensity of the shake; later changes go through `setIntensity` |
| decay | `boolean` | — | Should the intensity decay over time |
| decayRate | `number` | `0.65` | If `decay = true` this is the rate at which intensity will reduce at |
| maxYaw | `number` | `0.1` | Max amount camera can yaw in either direction |
| maxPitch | `number` | `0.1` | Max amount camera can pitch in either direction |
| maxRoll | `number` | `0.1` | Max amount camera can roll in either direction |
| yawFrequency | `number` | `0.1` | Frequency of the yaw rotation |
| pitchFrequency | `number` | `0.1` | Frequency of the pitch rotation |
| rollFrequency | `number` | `0.1` | Frequency of the roll rotation |

### ShakeController

| Name | Type | Description |
| --- | --- | --- |
| getIntensity | `() => number` | Returns the current intensity |
| setIntensity | `(val: number) => void` | Sets the intensity, clamped between 0 and 1 |

## Notes

- Corrected from the official docs: the text and the example describe a `controls` prop; v10.7.9 does not have it and reads the default controls from the state (`useThree((state) => state.controls)`), which is why `makeDefault` is needed — <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CameraShake.tsx>
- The shake rotates the camera around the rotation stored at mount, which is refreshed on every `change` event of the default controls. Without default controls, other changes to `camera.rotation` are overwritten.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CameraShake.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/camera-shake.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Controls](../controls/introduction.md)
- [Float](./float.md)
