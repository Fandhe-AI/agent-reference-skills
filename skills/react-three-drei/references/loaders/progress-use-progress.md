---
source: https://drei.docs.pmnd.rs/loaders/progress-use-progress
---

# Progress / useProgress

A convenience hook that wraps `THREE.DefaultLoadingManager`'s progress status.

## Signature / Usage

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

If you don't want your progress component to re-render on all changes you can be specific as to what you need, for instance if the component is supposed to collect errors only. Look into [zustand](https://github.com/react-spring/zustand) for more info about selectors.

```jsx
const errors = useProgress((state) => state.errors)
```

Note that your loading component does not have to be a suspense fallback. You can use it anywhere, even in your dom tree, for instance for overlays.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| active | `boolean` | Whether something is loading |
| progress | `number` | Percentage of the items added since the last time everything had loaded |
| item | `string` | Last item reported by the loading manager |
| loaded | `number` | Loaded item count |
| total | `number` | Total item count |
| errors | `string[]` | Items that failed |

A `Progress` component passes the same object to its `children` function.

## Notes

- The store assigns the `onStart`, `onLoad`, `onError` and `onProgress` handlers of `THREE.DefaultLoadingManager`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Progress.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/progress-use-progress.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Loader](./loader.md)
- [Html](../misc/html.md)
