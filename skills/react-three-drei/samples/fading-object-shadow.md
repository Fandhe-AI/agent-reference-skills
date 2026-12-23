---
source: https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/ShadowAlpha.stories.tsx
---

# Fading object with a matching shadow

Animate the opacity of a material and let the shadow fade with it.

Adapted (not in the official docs): the import comes from `@react-three/drei`, and the story's empty arguments are removed.

```tsx
import * as React from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferGeometry, MeshStandardMaterial, type Mesh } from 'three'
import { Icosahedron, Plane, ShadowAlpha } from '@react-three/drei'

function ShadowAlphaScene() {
  const mesh = React.useRef<Mesh<BufferGeometry, MeshStandardMaterial>>(null!)

  useFrame(({ clock }) => {
    const time = clock.elapsedTime
    mesh.current.material.opacity = Math.sin(time * 2) * 0.5 + 0.5
  })

  return (
    <>
      <Icosahedron castShadow ref={mesh} args={[1, 2]} position-y={2}>
        <meshStandardMaterial color="lightblue" transparent />
        <ShadowAlpha />
      </Icosahedron>

      <Plane receiveShadow args={[4, 4]} rotation={[-Math.PI / 2, 0, 0]}>
        <meshStandardMaterial color="white" />
      </Plane>

      <directionalLight castShadow position={[10, 40, 10]} />
      <ambientLight intensity={0.5 * Math.PI} />
    </>
  )
}
```

## Notes

- Render `<ShadowAlphaScene />` inside `<Canvas shadows>`.
- The opacity is changed on the material through a ref in `useFrame`, without React state.
- Adapted: the story imports from `../../src`, which exists only in the Drei repository.
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/.storybook/stories/ShadowAlpha.stories.tsx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [ShadowAlpha](../references/staging/shadow-alpha.md)
