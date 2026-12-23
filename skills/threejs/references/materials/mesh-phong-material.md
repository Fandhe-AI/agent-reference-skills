# MeshPhongMaterial

A non-physically based material using the Blinn-Phong shading model. Supports specular highlights and is more performant than PBR alternatives.

## Signature / Usage

```js
const material = new THREE.MeshPhongMaterial({
  color: 0x049ef4,
  specular: 0x222222,
  shininess: 50,
});
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | Color | `(1,1,1)` | Diffuse color |
| `specular` | Color | `0x111111` | Specular highlight color |
| `shininess` | number | `30` | Specular sharpness (higher = sharper) |
| `map` | Texture | `null` | Color/diffuse map; may include alpha |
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
| `envMap` | Texture | `null` | Environment map |
| `envMapIntensity` | number | `1` | Scales the diffuse image-based lighting of the environment map. `WebGLRenderer` only, with a PMREM `envMap`; does not affect the reflection blended in via `combine`. With `Scene.environment`, `Scene.environmentIntensity` is used instead |
| `envMapRotation` | Euler | `(0,0,0)` | Environment map rotation in radians. Only applies to `envMap`; with `Scene.environment`, `Scene.environmentRotation` is used instead |
| `combine` | Constant | `MultiplyOperation` | How surface color combines with env map |
| `reflectivity` | number | `1` | Env map effect strength `[0,1]` |
| `refractionRatio` | number | `0.98` | IOR ratio for refraction mapping |
| `lightMap` | Texture | `null` | Baked light map; uses `uv` by default, set `Texture.channel` to use a different set of UVs |
| `lightMapIntensity` | number | `1` | Baked light intensity |
| `specularMap` | Texture | `null` | Red channel is a scalar strength affecting both how much the specular highlight contributes and how much of the environment map reflection blended in via `combine` affects the surface |
| `flatShading` | boolean | `false` | Enable flat shading |
| `fog` | boolean | `true` | Affected by fog |
| `wireframe` | boolean | `false` | Render as wireframe |
| `wireframeLinecap` | string | `'round'` | Wireframe end style (SVGRenderer only) |
| `wireframeLinejoin` | string | `'round'` | Wireframe joint style (SVGRenderer only) |
| `wireframeLinewidth` | number | `1` | Wireframe thickness (SVGRenderer only) |
| `isMeshPhongMaterial` | boolean | `true` | Read-only type testing flag |

## Notes

- Map color spaces (r186 docs): `map`, `emissiveMap` and `specularMap` use `SRGBColorSpace`; `envMap` and `lightMap` use `LinearSRGBColorSpace`; `alphaMap`, `aoMap`, `bumpMap`, `displacementMap` and `normalMap` use `NoColorSpace` (default).
- `displacementMap` repositions vertices: pair it with a matching normal map, since the renderer cannot recompute surface normals from the displaced vertices.

- Non-physically based (Blinn-Phong); faster than `MeshStandardMaterial`/`MeshPhysicalMaterial`
- Uses per-fragment shading
- Inherits all properties from [Material](./material.md)
- Corrected from the JSDoc: `displacementScale` default is `1` (the r186 JSDoc said `0`; the constructor has always set `1`).
- Source: https://threejs.org/docs/pages/MeshPhongMaterial.html (three.js r188, `src/materials/MeshPhongMaterial.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Material](./material.md)
- [MeshLambertMaterial](./mesh-lambert-material.md)
- [MeshStandardMaterial](./mesh-standard-material.md)
- [MeshToonMaterial](./mesh-toon-material.md)
