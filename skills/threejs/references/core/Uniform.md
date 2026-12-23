# Uniform

Represents a single global shader variable passed to `ShaderMaterial` shader programs.

> **Compatibility:** WebGLRenderer with `ShaderMaterial` only.

## Signature / Usage

```js
const material = new THREE.ShaderMaterial({
  uniforms: {
    time: new THREE.Uniform(0.0),
    resolution: new THREE.Uniform(new THREE.Vector2(800, 600)),
  },
  vertexShader: `...`,
  fragmentShader: `...`,
});

// Update each frame
material.uniforms.time.value += delta;
```

## Constructor

```js
new Uniform(value: any)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `value` | any | The uniform's current value |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `clone()` | Uniform | Deep clone (calls `value.clone()` if available) |

## Notes

- The shorthand object literal `{ value: ... }` is also accepted by `ShaderMaterial.uniforms`; `new Uniform(...)` is equivalent but more explicit.
- `name`, `boundary`, `index`, `itemSize`, `offset`, `getValue()` and `setValue()` belong to the same-named class on the WebGPU side, not to `THREE.Uniform`, which only has `value` and `clone()`.
- Source: https://threejs.org/docs/pages/Uniform.html (three.js r188, `src/core/Uniform.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [UniformsGroup](./UniformsGroup.md)
