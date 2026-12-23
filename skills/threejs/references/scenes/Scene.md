# Scene

A container that holds all 3D objects, lights, fog, and background settings to be rendered. Inherits from `Object3D`.

## Signature / Usage

```js
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x000000);
scene.add(mesh);
renderer.render(scene, camera);
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `background` | `Color \| Texture \| null` | `null` | Scene background — accepts a uniform color, flat texture, cube texture, or equirectangular texture with `mapping` set to `EquirectangularReflectionMapping` (skybox) |
| `backgroundBlurriness` | `number` | `0` | Blurriness of the background (0–1). Only affects environment maps assigned to `background` |
| `backgroundIntensity` | `number` | `1` | Attenuates background texture color |
| `backgroundRotation` | `Euler` | `(0,0,0)` | Rotation of background in radians (environment maps only) |
| `environment` | `Texture \| null` | `null` | Environment map used for image-based lighting of `MeshStandardMaterial` and `MeshPhysicalMaterial` (with `WebGLRenderer` also `MeshLambertMaterial` and `MeshPhongMaterial`); cannot overwrite an existing `envMap` material property |
| `environmentIntensity` | `number` | `1` | Attenuates the environment map color. Materials lit by the scene environment use this value instead of their own `envMapIntensity`, which only applies to a material's own `envMap` |
| `environmentRotation` | `Euler` | `(0,0,0)` | Rotation of the environment map in radians. Only influences materials lit by `environment`, which use this value instead of their own `envMapRotation` |
| `fog` | `Fog \| FogExp2 \| null` | `null` | Fog definition affecting all rendered objects |
| `isScene` | `boolean` (readonly) | `true` | Type-testing flag |
| `overrideMaterial` | `Material \| null` | `null` | Forces all objects to render with this material; excluded per-object via `Material#allowOverride = false` |

## Notes

- Scene inherits all `Object3D` methods such as `add()`, `remove()`, and `getObjectByName()`.
- Since r184, the rotation of background and environment maps (`backgroundRotation` / `environmentRotation`) is aligned with how 3D objects are rotated (https://github.com/mrdoob/three.js/pull/33077, https://github.com/mrdoob/three.js/pull/33232).
- Setting `environment` does not override a material's own `envMap` property.
- Migration (r186 → r187): `copy()` now resets `background`, `environment`, `fog` and `overrideMaterial` to `null` when the source has none, instead of keeping the target's previous values (https://github.com/mrdoob/three.js/pull/34691).
- Source: https://threejs.org/docs/pages/Scene.html (three.js r188, `src/scenes/Scene.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Fog](./Fog.md)
- [FogExp2](./FogExp2.md)
