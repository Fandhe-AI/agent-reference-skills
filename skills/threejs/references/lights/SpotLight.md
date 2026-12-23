# SpotLight

Emits light from a single point in a cone shape, like a stage spotlight. Can cast shadows.

## Signature / Usage

```js
const spotLight = new THREE.SpotLight(0xffffff);
spotLight.position.set(100, 1000, 100);
spotLight.castShadow = true;
scene.add(spotLight);
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | `number \| Color \| string` | `0xffffff` | The light's color |
| `intensity` | `number` | `1` | Strength in candela (cd) |
| `distance` | `number` | `0` | Maximum range; `0` = no limit |
| `angle` | `number` | `Math.PI/3` | Max angle of cone dispersion (≤ `Math.PI/2`) |
| `penumbra` | `number` | `0` | Fraction of cone edge softened [0, 1] |
| `decay` | `number` | `2` | The exponent of the light's distance falloff |

## Properties

| Name | Type | Description |
|------|------|-------------|
| `.angle` | `number` | Max cone angle in radians |
| `.decay` | `number` | The exponent of the light's distance falloff (`1 / distance^decay`) |
| `.distance` | `number` | Cutoff range; `0` = infinite |
| `.isSpotLight` | `boolean` (readonly) | Always `true`; use for type testing |
| `.map` | `Texture` | A texture projected from the light that multiplies its color. The projection uses the shadow camera's frustum (see `SpotLightShadow.focus`) and works whether or not `castShadow` is enabled |
| `.penumbra` | `number` | Cone edge softness [0, 1] |
| `.power` | `number` | Luminous power in lumens (lm); updating also changes `.intensity` |
| `.shadow` | `SpotLightShadow` | Shadow configuration |
| `.target` | `Object3D` | The point the spotlight aims at; must be added to scene to change position |

## Notes

- Direction is computed from `.position` to `.target.position`.
- Add the target to the scene to reposition it: `scene.add(spotLight.target)`.
- The default `decay` of `2` gives physically correct inverse-square falloff and should not be changed in context of physically-correct rendering.
- Source: https://threejs.org/docs/pages/SpotLight.html (three.js r188, `src/lights/SpotLight.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Light](./Light.md)
- [PointLight](./PointLight.md)
- [DirectionalLight](./DirectionalLight.md)
- [SpotLightHelper](../helpers/SpotLightHelper.md)
