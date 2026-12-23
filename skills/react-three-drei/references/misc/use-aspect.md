---
source: https://drei.docs.pmnd.rs/misc/use-aspect
---

# useAspect

This hook calculates aspect ratios (for now only what in css would be `image-size: cover` is supported). You can use it to make an image fill the screen. It is responsive and adapts to viewport resize. Just give the hook the image bounds in pixels. It returns an array: `[width, height, 1]`.

## Signature / Usage

```jsx
const scale = useAspect(
  1024,                     // Pixel-width
  512,                      // Pixel-height
  1                         // Optional scaling factor
)
return (
  <mesh scale={scale}>
    <planeGeometry />
    <meshBasicMaterial map={imageTexture} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| width | `number` | required | Pixel width |
| height | `number` | required | Pixel height |
| factor | `number` | `1` | Scaling factor |

## Notes

- The example elides its closing tags, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useAspect.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-aspect.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
