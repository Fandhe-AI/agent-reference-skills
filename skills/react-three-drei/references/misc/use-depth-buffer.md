---
source: https://drei.docs.pmnd.rs/misc/use-depth-buffer
---

# useDepthBuffer

Renders the scene into a depth-buffer. Often effects depend on it and this allows you to render a single buffer and share it, which minimizes the performance impact. It returns the buffer's `depthTexture`.

Since this is a rather expensive effect you can limit the amount of frames it renders when your objects are static. For instance making it render only once by setting `frames: 1`.

## Signature / Usage

```jsx
const depthBuffer = useDepthBuffer({
  size: 256, // Size of the FBO, 256 by default
  frames: Infinity, // How many frames it renders, Infinity by default
})
return <SomethingThatNeedsADepthBuffer depthBuffer={depthBuffer} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| size | `number` | `256` | Size of the FBO; `0` uses the canvas size times dpr |
| frames | `number` | `Infinity` | How many frames it renders after each render of the component (see Notes) |

## Notes

- The frame counter is a local variable, so it starts again at 0 whenever the component using the hook re-renders; `frames: 1` then renders the scene once more.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useDepthBuffer.ts>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-depth-buffer.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useFBO](./fbo-use-fbo.md)
