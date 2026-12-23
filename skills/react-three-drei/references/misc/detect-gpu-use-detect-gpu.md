---
source: https://drei.docs.pmnd.rs/misc/detect-gpu-use-detect-gpu
---

# DetectGPU / useDetectGPU

This hook uses [DetectGPU by @TimvanScherpenzeel](https://github.com/TimvanScherpenzeel/detect-gpu), wrapped into suspense, to determine what tier should be assigned to the user's GPU.

This hook CAN be used outside the @react-three/fiber `Canvas`.

## Signature / Usage

Adapted (not in the official docs): the braces around the returned expression are removed, the elements are closed and `<Canvas>...</Canvas>` is written as `<Canvas />`.

```jsx
function App() {
  const GPUTier = useDetectGPU()
  // show a fallback for mobile or lowest tier GPUs
  return GPUTier.tier === 0 || GPUTier.isMobile ? <Fallback /> : <Canvas />
}

<Suspense fallback={null}>
  <App />
</Suspense>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| props | `GetGPUTier` | — | Hook argument: options of `detect-gpu`'s `getGPUTier` |
| children | `(result) => React.ReactNode` | — | `DetectGPU`: render function; its other props are the options |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The result is cached under one key, so the options of the first call apply.
- `detect-gpu` 5.0.56 fetches its benchmark data from `unpkg.com` unless `benchmarksURL` is given.
- The published example does not parse: the `return (`, the `{` inside it, the `App` function and `<Suspense>` are never closed. The braces are removed and the elements are closed.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/DetectGPU.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/detect-gpu-use-detect-gpu.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
