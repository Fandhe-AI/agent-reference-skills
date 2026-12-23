---
source: https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/Spotlight.stories.tsx
---

# Volumetric spotlights

Two colored volumetric spotlights that share one depth buffer, so their cones fade where they meet the geometry.

Adapted (not in the official docs): the import comes from `@react-three/drei`, and the story's arguments are written inline.

```tsx
import { Plane, SpotLight, useDepthBuffer } from '@react-three/drei'

function SpotLightScene() {
  const depthBuffer = useDepthBuffer({ size: 256 })

  return (
    <>
      <SpotLight depthBuffer={depthBuffer} position={[3, 2, 0]} color="#ff005b" penumbra={0.5} intensity={0.5} angle={0.5} castShadow />
      <SpotLight depthBuffer={depthBuffer} position={[-3, 2, 0]} color="#0EEC82" penumbra={0.5} intensity={0.5} angle={0.5} castShadow />

      <mesh position-y={0.5} castShadow>
        <boxGeometry />
        <meshPhongMaterial />
      </mesh>

      <Plane receiveShadow rotation-x={-Math.PI / 2} args={[100, 100]}>
        <meshPhongMaterial />
      </Plane>
    </>
  )
}
```

## Notes

- Render `<SpotLightScene />` inside `<Canvas shadows>`; the story uses the camera position `[-5, 5, 5]`.
- `useDepthBuffer` renders the scene once more on every frame by default; see its `frames` option for static scenes.
- Adapted: the story imports from `../../src`, which exists only in the Drei repository, and receives `penumbra`, `intensity`, `angle` and `castShadow` through Storybook.
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/Spotlight.stories.tsx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [SpotLight](../references/staging/spot-light.md)
- [useDepthBuffer](../references/misc/use-depth-buffer.md)
