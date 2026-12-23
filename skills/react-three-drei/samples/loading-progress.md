---
source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/progress-use-progress.mdx
---

# Loading progress

Show the loading progress of suspended models, inside the scene or as an overlay on top of the canvas.

Inside the scene, as the Suspense fallback:

```jsx
function Loader() {
  const { active, progress, errors, item, loaded, total } = useProgress()
  return <Html center>{progress} % loaded</Html>
}

return (
  <Suspense fallback={<Loader />}>
    <AsyncModels />
  </Suspense>
)
```

As an overlay on top of the canvas:

```jsx
<Canvas>
  <Suspense fallback={null}>
    <AsyncModels />
  </Suspense>
</Canvas>
<Loader />
```

## Notes

- `AsyncModels` stands for your own component that suspends, for instance one that calls `useGLTF`.
- `Html` and `Loader` are web only; they are not exported from `@react-three/drei/native`.
- `Loader` renders DOM elements, so it goes next to `<Canvas>`, not inside it.
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/progress-use-progress.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/loader.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Progress / useProgress](../references/loaders/progress-use-progress.md)
- [Loader](../references/loaders/loader.md)
- [Gltf / useGLTF](../references/loaders/gltf-use-gltf.md)
