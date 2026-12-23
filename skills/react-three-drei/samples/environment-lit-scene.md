---
source: https://github.com/pmndrs/drei/blob/v10.7.9/test/e2e/App.tsx
---

# Environment-lit scene

A complete app: a metallic sphere that reflects an environment map, with camera controls.

Adapted (not in the official docs): the test-only logging, ready event and lint comment are removed.

```tsx
'use client'

import { Suspense } from 'react'
import { Canvas } from '@react-three/fiber'
import { Sphere, Environment, CameraControls } from '@react-three/drei'

function App() {
  return (
    <Canvas camera={{ position: [1, 1, 1] }} style={{ width: 300, height: 150, background: 'white' }}>
      <Suspense fallback={null}>
        <Scene />
      </Suspense>
    </Canvas>
  )
}

function Scene() {
  return (
    <>
      <Sphere>
        <meshStandardMaterial roughness={0} metalness={1} />
      </Sphere>
      <Environment preset="city" />
      <CameraControls />
    </>
  )
}

export default App
```

To self host the environment map instead of using a preset, load it from `@pmndrs/assets`:

```jsx
import { suspend } from 'suspend-react'
const city = import('@pmndrs/assets/hdri/city.exr').then((module) => module.default)

<Environment files={suspend(city)} />
```

## Notes

- `preset` is not meant to be used in production environments and may fail as it relies on CDNs. Use the second snippet, or `files` with a file you host.
- `Environment` suspends while loading, hence the `<Suspense>` boundary. `suspend` also suspends, so call it inside a component below that boundary.
- `'use client'` is only needed with React Server Components, for instance the Next.js app router.
- Adapted: the source is the end-to-end test app of Drei; only code that serves the test run was removed.
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/test/e2e/App.tsx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/environment.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Environment](../references/staging/environment.md)
- [CameraControls](../references/controls/camera-controls.md)
