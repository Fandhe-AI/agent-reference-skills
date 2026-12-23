# MeshStandardMaterial

Physically based rendering (PBR) material using the Metallic-Roughness workflow. Provides realistic results across all lighting scenarios.

## Signature / Usage

```js
const material = new THREE.MeshStandardMaterial({
  color: 0xffffff,
  metalness: 0.0,
  roughness: 1.0,
  map: colorTexture,
  envMap: pmremTexture,
});
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | Color | `(1,1,1)` | Diffuse color |
| `metalness` | number | `0` | Metal-like appearance: 0 = non-metallic, 1 = fully metallic |
| `roughness` | number | `1` | Surface roughness: 0 = mirror, 1 = fully diffuse |
| `map` | Texture | `null` | Color/diffuse map; modulated by `color` |
| `metalnessMap` | Texture | `null` | Metalness map (blue channel) |
| `roughnessMap` | Texture | `null` | Roughness map (green channel) |
| `alphaMap` | Texture | `null` | Grayscale opacity map |
| `aoMap` | Texture | `null` | Ambient occlusion map (red channel; `0` fully occludes ambient light, `1` does not); uses `uv` by default, set `Texture.channel` to use a different set of UVs |
| `aoMapIntensity` | number | `1` | AO intensity `[0,1]` |
| `bumpMap` | Texture | `null` | Bump map; ignored if `normalMap` set |
| `bumpScale` | number | `1` | Bump intensity `[0,1]` |
| `normalMap` | Texture | `null` | Normal map |
| `normalMapType` | Constant | `TangentSpaceNormalMap` | `TangentSpaceNormalMap` or `ObjectSpaceNormalMap` |
| `normalScale` | Vector2 | `(1,1)` | Normal map influence `[0,1]`. Only affects tangent space normal maps. |
| `displacementMap` | Texture | `null` | Vertex displacement texture |
| `displacementScale` | number | `1` | Displacement intensity |
| `displacementBias` | number | `0` | Displacement offset |
| `emissive` | Color | `(0,0,0)` | Emissive color, unaffected by lighting |
| `emissiveIntensity` | number | `1` | Emissive brightness |
| `emissiveMap` | Texture | `null` | Emissive map |
| `envMap` | Texture | `null` | Environment map (pre-process with `PMREMGenerator`) |
| `envMapIntensity` | number | `1` | Environment map scale. Only applies to `envMap`; with `Scene.environment`, `Scene.environmentIntensity` is used instead |
| `envMapRotation` | Euler | `(0,0,0)` | Environment map rotation in radians. Only applies to `envMap`; with `Scene.environment`, `Scene.environmentRotation` is used instead |
| `lightMap` | Texture | `null` | Baked light map; uses `uv` by default, set `Texture.channel` to use a different set of UVs |
| `lightMapIntensity` | number | `1` | Baked light intensity |
| `flatShading` | boolean | `false` | Enable flat shading |
| `fog` | boolean | `true` | Affected by fog |
| `wireframe` | boolean | `false` | Render as wireframe |
| `wireframeLinecap` | string | `'round'` | Wireframe end style (SVGRenderer only) |
| `wireframeLinejoin` | string | `'round'` | Wireframe joint style (SVGRenderer only) |
| `wireframeLinewidth` | number | `1` | Wireframe thickness (SVGRenderer only) |
| `isMeshStandardMaterial` | boolean | `true` | Read-only type testing flag |

## Notes

- Map color spaces (r186 docs): `map` and `emissiveMap` are color data, most set `SRGBColorSpace`; `envMap` and `lightMap` are luminance / pre-baked illuminance data, most set `LinearSRGBColorSpace` with float formats such as `.exr` / `.hdr`; `alphaMap`, `aoMap`, `bumpMap`, `displacementMap`, `metalnessMap`, `normalMap` and `roughnessMap` are non-color data and use `NoColorSpace` (default).
- `displacementMap` repositions vertices: pair it with a matching normal map, since the renderer cannot recompute surface normals from the displaced vertices.

- More expensive per-pixel than `MeshLambertMaterial` or `MeshPhongMaterial`
- Always specify an `envMap` for physically correct results
- Base class for [MeshPhysicalMaterial](./mesh-physical-material.md)
- Inherits all properties from [Material](./material.md)
- Corrected from the JSDoc: `displacementScale` default is `1` (the r186 JSDoc said `0`; the constructor has always set `1`).
- Source: https://threejs.org/docs/pages/MeshStandardMaterial.html (three.js r188, `src/materials/MeshStandardMaterial.js`; JSDoc from tag r188 / commit ef8cc64)
- Migration (r187 → r188): multi-bounce ambient occlusion noticeably weakens occlusion on bright and metallic surfaces for all AO sources. To compensate with an `aoMap`, re-bake or darken the texture; with screen-space AO, increase the strength of the effect. Do not raise `aoMapIntensity` above `1`, its range is `[0,1]` and higher values produce artifacts in strongly occluded areas (https://github.com/mrdoob/three.js/pull/35586).
- Migration (r187 → r188): `AmbientLight` and `HemisphereLight` now also add specular reflections, so without an environment map metals no longer render black; consider lowering the `intensity` of a fill light used together with an environment map (https://github.com/mrdoob/three.js/pull/35580).

## Related

- [Material](./material.md)
- [MeshPhysicalMaterial](./mesh-physical-material.md)
- [MeshPhongMaterial](./mesh-phong-material.md)
- [MeshStandardNodeMaterial](./node-materials.md)
