# LightProbe

**Deprecated since r188.** Light probes are no longer evaluated by `WebGLRenderer` or `WebGPURenderer`, so adding one to a scene has no effect. Use [LightProbeGrid](https://threejs.org/docs/pages/LightProbeGrid.html) or `Scene.environment` instead.

Stores information about light passing through 3D space using spherical harmonics, rather than emitting light directly.

## Signature / Usage

The replacement for baked local irradiance is `LightProbeGrid` (import shown for `WebGPURenderer`; with `WebGLRenderer`, import from `LightProbeGridWebGL.js`):

```js
import { LightProbeGrid } from 'three/addons/lighting/LightProbeGrid.js';
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `sh` | `SphericalHarmonics3` | — | Spherical harmonics encoding the lighting data |
| `intensity` | `number` | `1` | The light probe's strength |

## Properties

| Name | Type | Description |
|------|------|-------------|
| `.sh` | `SphericalHarmonics3` | The spherical harmonics encoding lighting information |
| `.isLightProbe` | `boolean` (readonly) | Always `true`; use for type testing |

## Notes

- Has no effect on shading since r188; do not add it to a scene.
- Migration (r187 → r188): `LightProbe` is deprecated and no longer contributes to lighting. Use `Scene.environment`, or a `LightProbeGrid` (`LightProbeGridWebGL` with `WebGLRenderer`, from `three/addons/lighting/LightProbeGridWebGL.js`) for baked local irradiance. A `1x1x1` grid matches the old `LightProbe` but only lights surfaces inside its bounds, so size it to cover the area it should light (https://github.com/mrdoob/three.js/pull/35615).
- Migration (r187 → r188): `LightProbeGenerator` and `LightProbeHelper` are deprecated as well: the generator returns an empty `LightProbe` and the helper renders nothing (https://github.com/mrdoob/three.js/pull/35615).
- Migration (r186 → r187): `type` is now `'LightProbe'`, which fixes JSON round trips (https://github.com/mrdoob/three.js/pull/34859).
- Source: https://threejs.org/docs/pages/LightProbe.html (three.js r188, `src/lights/LightProbe.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Light](./Light.md)
- [AmbientLightProbe](./AmbientLightProbe.md)
- [HemisphereLightProbe](./HemisphereLightProbe.md)
