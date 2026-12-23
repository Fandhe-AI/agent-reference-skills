---
source: https://drei.docs.pmnd.rs/abstractions/image
---

# Image

A shader-based image component with auto-cover (similar to css/background: cover).

## Signature / Usage

```jsx
function Foo() {
  const ref = useRef()
  useFrame(() => {
    ref.current.material.radius = ... // between 0 and 1
    ref.current.material.zoom = ... // 1 and higher
    ref.current.material.grayscale = ... // between 0 and 1
    ref.current.material.color.set(...) // mix-in color
  })
  return <Image ref={ref} url="/file.jpg" />
}
```

To make the material transparent:

```jsx
<Image url="/file.jpg" transparent opacity={0.5} />
```

You can have custom planes, for instance a rounded-corner plane.

```jsx
import { extend } from '@react-three/fiber'
import { Image } from '@react-three/drei'
import { easing, geometry } from 'maath'

extend({ RoundedPlaneGeometry: geometry.RoundedPlaneGeometry })

<Image url="/file.jpg">
  <roundedPlaneGeometry args={[1, 2, 0.15]} />
</Image>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| url | `string` | — | Image URL to load (give exactly one of `url` or `texture`) |
| texture | `THREE.Texture` | — | Already loaded texture (give exactly one of `url` or `texture`) |
| segments | `number` | `1` | Plane segments |
| scale | `number \| [number, number]` | `1` | Plane scale |
| color | `Color` | — | Mix-in color |
| zoom | `number` | `1` | 1 and higher |
| radius | `number` | `0` | Between 0 and 1 |
| grayscale | `number` | `0` | Between 0 and 1 |
| toneMapped | `boolean` | — | Material tone mapping |
| transparent | `boolean` | — | Material transparency |
| opacity | `number` | `1` | Material opacity |
| side | `THREE.Side` | — | Material side |

Other `mesh` props are passed through.

## Notes

- The published props type omits `url` and `texture`; the implementation requires one of the two and throws `<Image /> requires a url or texture` otherwise.
- `<Image url>` loads the texture with `useTexture`, so it suspends while loading.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Image.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/image.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
