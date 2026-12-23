---
source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/progress-use-progress.mdx
---

# Loading progress

Show the loading progress of suspended models, inside the scene or as an overlay on top of the canvas.

Inside the scene, as the Suspense fallback.

Adapted (not in the official docs): the component is renamed from `Loader` to `SceneLoader`, the unused values are dropped, and the imports and a surrounding component are added.

```jsx
import { Suspense } from 'react'
import { Html, useProgress } from '@react-three/drei'

function SceneLoader() {
  const { progress } = useProgress()
  return <Html center>{progress} % loaded</Html>
}

function Scene() {
  return (
    <Suspense fallback={<SceneLoader />}>
      <AsyncModels />
    </Suspense>
  )
}
```

As an overlay on top of the canvas, with the `Loader` component of Drei.

Adapted (not in the official docs): the imports and a surrounding component are added.

```jsx
import { Suspense } from 'react'
import { Canvas } from '@react-three/fiber'
import { Loader } from '@react-three/drei'

function App() {
  return (
    <>
      <Canvas>
        <Suspense fallback={null}>
          <AsyncModels />
        </Suspense>
      </Canvas>
      <Loader />
    </>
  )
}
```

## Notes

- `AsyncModels` stands for your own component that suspends, for instance one that calls `useGLTF`.
- `Html` and `Loader` are web only; they are not exported from `@react-three/drei/native`.
- Adapted: the first example comes from the `useProgress` page and the second from the `Loader` page. The first page names its own component `Loader`, which would clash with the `Loader` that Drei exports.
- `SceneLoader` uses `Html`, so it works only inside `<Canvas>`. Drei's `Loader` renders DOM elements, so it goes next to `<Canvas>`, not inside it.
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/progress-use-progress.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/loader.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Progress / useProgress](../references/loaders/progress-use-progress.md)
- [Loader](../references/loaders/loader.md)
- [Gltf / useGLTF](../references/loaders/gltf-use-gltf.md)
