# AmbientLight

Globally illuminates all objects in the scene equally, with no direction. Cannot cast shadows.

## Signature / Usage

```js
const light = new THREE.AmbientLight(0x404040); // soft white light
scene.add(light);
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | `number \| Color \| string` | `0xffffff` | The light's color |
| `intensity` | `number` | `1` | The light's strength/intensity |

## Properties

| Name | Type | Description |
|------|------|-------------|
| `.isAmbientLight` | `boolean` (readonly) | Always `true`; use for type testing |

Inherits `.color` and `.intensity` from [Light](./Light.md).

## Notes

- Has no direction, so it cannot cast shadows.
- Affects all objects uniformly regardless of position or orientation.
- Migration (r187 → r188): `AmbientLight` and `HemisphereLight` now also add specular reflections to `MeshStandardMaterial` and `MeshPhysicalMaterial`. Without an environment map, metals no longer render black and rough surfaces get brighter at grazing angles. If a scene uses an environment map together with one of these lights as a fill, the fill now reflects too, so consider lowering its `intensity` (https://github.com/mrdoob/three.js/pull/35580).
- Source: https://threejs.org/docs/pages/AmbientLight.html (three.js r188, `src/lights/AmbientLight.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Light](./Light.md)
- [HemisphereLight](./HemisphereLight.md)
- [AmbientLightProbe](./AmbientLightProbe.md) (removed in r157)
