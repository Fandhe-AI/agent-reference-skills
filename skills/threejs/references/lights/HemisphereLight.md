# HemisphereLight

A light positioned above the scene that fades from a sky color (top) to a ground color (bottom). Cannot cast shadows.

## Signature / Usage

```js
const light = new THREE.HemisphereLight(0xffffbb, 0x080820, 1);
scene.add(light);
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `skyColor` | `number \| Color \| string` | `0xffffff` | Color from the upper hemisphere |
| `groundColor` | `number \| Color \| string` | `0xffffff` | Color from the lower hemisphere |
| `intensity` | `number` | `1` | The light's strength/intensity |

## Properties

| Name | Type | Description |
|------|------|-------------|
| `.groundColor` | `Color` | The light's ground color |
| `.isHemisphereLight` | `boolean` (readonly) | Always `true`; use for type testing |

Inherits `.color` (sky color) and `.intensity` from [Light](./Light.md).

## Notes

- Cannot cast shadows.
- Useful for outdoor scenes as a natural-looking ambient fill without harsh directionality.
- Migration (r187 → r188): `AmbientLight` and `HemisphereLight` now also add specular reflections to `MeshStandardMaterial` and `MeshPhysicalMaterial`. Without an environment map, metals no longer render black and rough surfaces get brighter at grazing angles. If a scene uses an environment map together with one of these lights as a fill, the fill now reflects too, so consider lowering its `intensity` (https://github.com/mrdoob/three.js/pull/35580).
- Source: https://threejs.org/docs/pages/HemisphereLight.html (three.js r188, `src/lights/HemisphereLight.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Light](./Light.md)
- [AmbientLight](./AmbientLight.md)
- [HemisphereLightProbe](./HemisphereLightProbe.md) (removed in r157)
- [HemisphereLightHelper](../helpers/HemisphereLightHelper.md)
