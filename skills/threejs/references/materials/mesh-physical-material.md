# MeshPhysicalMaterial

An extension of [MeshStandardMaterial](./mesh-standard-material.md) with advanced physically based properties: clearcoat, sheen, iridescence, transmission, anisotropy, and more.

## Signature / Usage

```js
const material = new THREE.MeshPhysicalMaterial({
  color: 0xffffff,
  metalness: 0.0,
  roughness: 0.0,
  transmission: 1.0,   // glass-like
  ior: 1.5,
  thickness: 0.5,
});
```

## Options / Props

### Anisotropy

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `anisotropy` | number | `0` | Anisotropy strength `[0,1]` |
| `anisotropyMap` | Texture | `null` | R/G = direction, B = strength in tangent space |
| `anisotropyRotation` | number | `0` | Rotation (radians CCW from tangent) |

### Clearcoat

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `clearcoat` | number | `0` | Clearcoat intensity `[0,1]` |
| `clearcoatMap` | Texture | `null` | Clearcoat mask (red channel) |
| `clearcoatRoughness` | number | `0` | Clearcoat layer roughness `[0,1]` |
| `clearcoatRoughnessMap` | Texture | `null` | Clearcoat roughness mask (green channel) |
| `clearcoatNormalMap` | Texture | `null` | Clearcoat layer normal map |
| `clearcoatNormalScale` | Vector2 | `(1,1)` | Clearcoat normal intensity `[0,1]` |

### Diffuse Roughness

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `diffuseRoughness` | number | `0` | Roughness of the diffuse layer `[0,1]`. `0` uses Lambertian diffuse reflection; values above `0` use the EON energy-preserving rough diffuse model |
| `diffuseRoughnessMap` | Texture | `null` | Red channel is multiplied against `diffuseRoughness` for per-pixel control; non-color data (`NoColorSpace`) |

### Iridescence

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `iridescence` | number | `0` | Iridescence intensity `[0,1]` |
| `iridescenceIOR` | number | `1.3` | Iridescence layer IOR `[1.0, 2.333]` |
| `iridescenceMap` | Texture | `null` | Iridescence mask (red channel) |
| `iridescenceThicknessMap` | Texture | `null` | Thickness map (green channel) |
| `iridescenceThicknessMinimum` | number | `100` | Minimum thickness of the iridescence layer in nanometers |
| `iridescenceThicknessMaximum` | number | `400` | Maximum thickness of the iridescence layer in nanometers; used as the thickness when no `iridescenceThicknessMap` is defined |
| `iridescenceThicknessRange` | number[] | `[100,400]` | Deprecated since r187. Getter/setter pair over `iridescenceThicknessMinimum` / `iridescenceThicknessMaximum` (warns once) |

### Transmission & Volume

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `transmission` | number | `0` | Optical transparency `[0,1]` |
| `transmissionMap` | Texture | `null` | Transmission mask (red channel) |
| `ior` | number | `1.5` | Index of refraction `[1.0, 2.333]` |
| `thickness` | number | `0` | Volume thickness in mesh coords (0 = thin-walled) |
| `thicknessMap` | Texture | `null` | Thickness map (green channel) |
| `attenuationColor` | Color | `(1,1,1)` | Color at attenuation distance |
| `attenuationDistance` | number | `Infinity` | Average distance before light interaction |
| `dispersion` | number | `0` | Chromatic aberration (≥ 0) |

### Specular / Reflectivity

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `reflectivity` | number | `0.5` | Reflectivity `[0,1]`; non-metallic only |
| `specularIntensity` | number | `1` | Specular reflection scale `[0,1]` |
| `specularIntensityMap` | Texture | `null` | Specular intensity mask (alpha channel) |
| `specularColor` | Color | `(1,1,1)` | Specular tint at normal incidence |
| `specularColorMap` | Texture | `null` | Specular color map (RGB channels) |

### Sheen

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `sheen` | number | `0` | Sheen intensity `[0,1]`. The sheen color is `sheenColor * sheen`, so `sheenColor` must be non-black for sheen to be visible |
| `sheenColor` | Color | `(0,0,0)` | Sheen tint, multiplied by `sheen`; set a non-black color for sheen to be visible |
| `sheenColorMap` | Texture | `null` | Sheen color map (RGB channels) |
| `sheenRoughness` | number | `1` | Sheen roughness `[0,1]` |
| `sheenRoughnessMap` | Texture | `null` | Sheen roughness map (alpha channel) |

### Retroreflection

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `retroreflectivity` | number | `0` | Strength of retroreflection `[0.0, 1.0]`. `1.0` evaluates the microfacet reflection with the view direction reflected about the surface normal, redirecting the specular lobe back toward the light source |

### Metadata

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `isMeshPhysicalMaterial` | boolean | `true` | Read-only type testing flag |

## Notes

- Inherits all `MeshStandardMaterial` properties (color, metalness, roughness, normalMap, etc.)
- Higher per-pixel cost than other materials; most advanced effects are disabled by default
- When `transmission > 0`, set `opacity = 1`
- `reflectivity` has no effect when `metalness = 1.0`
- Always provide an `envMap` for best results
- Map color spaces: color maps (`sheenColorMap`, `specularColorMap`) must be assigned a `colorSpace`, most set `SRGBColorSpace`. Non-color maps (`anisotropyMap`, `clearcoatMap`, `clearcoatNormalMap`, `clearcoatRoughnessMap`, `diffuseRoughnessMap`, `iridescenceMap`, `iridescenceThicknessMap`, `sheenRoughnessMap`, `specularIntensityMap`, `thicknessMap`, `transmissionMap`) use `NoColorSpace` (default)
- Inherits from [MeshStandardMaterial](./mesh-standard-material.md) → [Material](./material.md)
- `iridescenceThicknessMap`: `0.0` in the green channel gives `iridescenceThicknessMinimum`, `1.0` gives `iridescenceThicknessMaximum`, values in between interpolate linearly.
- Migration (r186 → r187): `iridescenceThicknessRange` is deprecated; use `iridescenceThicknessMinimum` and `iridescenceThicknessMaximum` (https://github.com/mrdoob/three.js/pull/35039). `diffuseRoughness` / `diffuseRoughnessMap` (EON rough diffuse BRDF) are new (https://github.com/mrdoob/three.js/pull/34379).
- Corrected from the JSDoc: `anisotropyRotation` default is `0` (the previous table said `1`).
- Source: https://threejs.org/docs/pages/MeshPhysicalMaterial.html (three.js r188, `src/materials/MeshPhysicalMaterial.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r187 → r188): multi-bounce ambient occlusion noticeably weakens occlusion on bright and metallic surfaces for all AO sources. To compensate with an `aoMap`, re-bake or darken the texture; with screen-space AO, increase the strength of the effect. Do not raise `aoMapIntensity` above `1`, its range is `[0,1]` and higher values produce artifacts in strongly occluded areas (https://github.com/mrdoob/three.js/pull/35586).
- Migration (r187 → r188): `AmbientLight` and `HemisphereLight` now also add specular reflections, so without an environment map metals no longer render black; consider lowering the `intensity` of a fill light used together with an environment map (https://github.com/mrdoob/three.js/pull/35580).

## Related

- [MeshStandardMaterial](./mesh-standard-material.md)
- [Material](./material.md)
- [MeshPhysicalNodeMaterial](./node-materials.md)
