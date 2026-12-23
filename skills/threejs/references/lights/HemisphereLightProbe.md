# HemisphereLightProbe

**Removed in r157** (PR https://github.com/mrdoob/three.js/pull/26715, "Remove AmbientLightProbe, HemisphereLightProbe"). Kept here as a legacy page for code written against r156 or earlier; it does not exist in r188. `LightProbe` and `LightProbeGenerator` are deprecated since r188 and have no effect, so use `Scene.environment` or a `LightProbeGrid` (see [LightProbe](./LightProbe.md)).

A light probe variant that approximated hemisphere indirect lighting (sky color from above, ground color from below) using spherical harmonics. Extended [LightProbe](./LightProbe.md).

## Signature / Usage

```js
const lightProbe = new THREE.HemisphereLightProbe('lightskyblue', 'saddlebrown', 1);
scene.add(lightProbe);
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `skyColor` | `number \| Color \| string` | `0x000000` | The sky (upper hemisphere) color |
| `groundColor` | `number \| Color \| string` | `0x000000` | The ground (lower hemisphere) color |
| `intensity` | `number` | `1` | The light probe's strength |

## Properties

| Name | Type | Description |
|------|------|-------------|
| `.isHemisphereLightProbe` | `boolean` (readonly) | Always `true`; use for type testing |
| `.sh` | `SphericalHarmonics3` | Spherical harmonics encoding the lighting information (inherited from LightProbe) |

## Notes

- Removed in r157 (https://github.com/mrdoob/three.js/pull/26715). Since r188 `LightProbe` is deprecated too; use `Scene.environment` or a `LightProbeGrid` (https://github.com/mrdoob/three.js/pull/35615).
- Does not emit light directly; encodes hemisphere lighting into spherical harmonics coefficients.
- Source: `src/lights/HemisphereLightProbe.js` at tag r156 (last release with the class); the deprecation of `LightProbe` is from `src/lights/LightProbe.js` at tag r188.

## Related

- [LightProbe](./LightProbe.md)
- [AmbientLightProbe](./AmbientLightProbe.md)
- [HemisphereLight](./HemisphereLight.md)
