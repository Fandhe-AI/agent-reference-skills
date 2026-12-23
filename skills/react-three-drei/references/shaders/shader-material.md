---
source: https://drei.docs.pmnd.rs/shaders/shader-material
---

# shaderMaterial

Creates a THREE.ShaderMaterial for you with easier handling of uniforms, which are automatically declared as setter/getters on the object and allowed as constructor arguments.

## Signature / Usage

Adapted (not in the official docs): uniforms are assigned after construction because constructor arguments do not set them.

```jsx
import { extend } from '@react-three/fiber'

const ColorShiftMaterial = shaderMaterial(
  { time: 0, color: new THREE.Color(0.2, 0.0, 0.1) },
  // vertex shader
  /*glsl*/`
    varying vec2 vUv;
    void main() {
      vUv = uv;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
    }
  `,
  // fragment shader
  /*glsl*/`
    uniform float time;
    uniform vec3 color;
    varying vec2 vUv;
    void main() {
      gl_FragColor.rgba = vec4(0.5 + 0.3 * sin(vUv.yxx + time) + color, 1.0);
    }
  `
)

// declaratively
extend({ ColorShiftMaterial })
...
<mesh>
  <colorShiftMaterial color="hotpink" time={1} />
</mesh>

// imperatively, all uniforms are available as setter/getters
const material = new ColorShiftMaterial()
material.color = new THREE.Color("hotpink")
material.time = 1
```

`shaderMaterial` attaches a unique `key` property to the prototype class. If you wire it to Reacts own `key` property, you can enable hot-reload.

```jsx
import { ColorShiftMaterial } from './ColorShiftMaterial'

extend({ ColorShiftMaterial })

// in your component
<colorShiftMaterial key={ColorShiftMaterial.key} color="hotpink" time={1} />
```

## Options / Props

`shaderMaterial(uniforms, vertexShader, fragmentShader, onInit?)` returns a material class.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| uniforms | `object` | required | Uniform names and initial values |
| vertexShader | `string` | required | Vertex shader source |
| fragmentShader | `string` | required | Fragment shader source |
| onInit | `(material?) => void` | — | Called at the end of the constructor with the new material |

## Notes

- The official docs say uniforms are allowed as constructor arguments. In v10.7.9 the constructor passes the arguments to `THREE.ShaderMaterial` before the uniform setters are defined, so `Material.setValues` warns that the name is not a property of `THREE.ShaderMaterial` and skips it. Arguments that `ShaderMaterial` already has, such as `transparent`, still apply.
- Props on the JSX element are applied after construction, so `<colorShiftMaterial color="hotpink" />` works.
- `key` is a static property of the returned class.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/shaderMaterial.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/shaders/shader-material.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ScreenQuad](../shapes/screen-quad.md)
- [ComputedAttribute](../abstractions/computed-attribute.md)
