# MeshLambertMaterial

A non-shiny material using Lambertian reflectance — no specular highlights. Good balance of performance and quality for matte surfaces such as untreated wood or stone.

## Signature / Usage

```js
const material = new THREE.MeshLambertMaterial({
  color: 0x8888ff,
  emissive: 0x000000,
  map: colorTexture,
});
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `color` | Color | `(1,1,1)` | Material color |
| `map` | Texture | `null` | Color/diffuse map; may include alpha channel |
| `alphaMap` | Texture | `null` | Grayscale opacity map |
| `aoMap` | Texture | `null` | Ambient occlusion map (red channel; `0` fully occludes ambient light, `1` does not); uses `uv` by default, set `Texture.channel` to use a different set of UVs |
| `aoMapIntensity` | number | `1` | AO intensity `[0,1]` |
| `bumpMap` | Texture | `null` | Bump map for perceived depth; ignored if `normalMap` set |
| `bumpScale` | number | `1` | Bump intensity `[0,1]` |
| `normalMap` | Texture | `null` | Normal map; does not change actual geometry |
| `normalMapType` | Constant | `TangentSpaceNormalMap` | `TangentSpaceNormalMap` or `ObjectSpaceNormalMap` |
| `normalScale` | Vector2 | `(1,1)` | Normal map influence `[0,1]`. Only affects tangent space normal maps. |
| `displacementMap` | Texture | `null` | Vertex displacement; displaced vertices cast shadows |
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
| `specularMap` | Texture | `null` | Red channel is a scalar strength affecting how much of the environment map reflection blended in via `combine` affects the surface |
| `flatShading` | boolean | `false` | Enable flat shading |
| `fog` | boolean | `true` | Affected by fog |
| `wireframe` | boolean | `false` | Render as wireframe |
| `wireframeLinecap` | string | `'round'` | Wireframe end style (SVGRenderer only) |
| `wireframeLinejoin` | string | `'round'` | Wireframe joint style (SVGRenderer only) |
| `wireframeLinewidth` | number | `1` | Wireframe thickness (SVGRenderer only) |
| `isMeshLambertMaterial` | boolean | `true` | Read-only type testing flag |

## Notes

- Map color spaces (r186 docs): `map`, `emissiveMap` and `specularMap` use `SRGBColorSpace`; `envMap` and `lightMap` use `LinearSRGBColorSpace`; `alphaMap`, `aoMap`, `bumpMap`, `displacementMap` and `normalMap` use `NoColorSpace` (default).
- `displacementMap` repositions vertices: pair it with a matching normal map, since the renderer cannot recompute surface normals from the displaced vertices.

- Non-physically based; better performance than `MeshPhongMaterial` or `MeshStandardMaterial`
- Does not produce specular highlights
- Inherits all properties from [Material](./material.md)
- Corrected from the JSDoc: `displacementScale` default is `1` (the r186 JSDoc said `0`; the constructor has always set `1`).
- Source: https://threejs.org/docs/pages/MeshLambertMaterial.html (three.js r188, `src/materials/MeshLambertMaterial.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Material](./material.md)
- [MeshBasicMaterial](./mesh-basic-material.md)
- [MeshPhongMaterial](./mesh-phong-material.md)
- [MeshStandardMaterial](./mesh-standard-material.md)
