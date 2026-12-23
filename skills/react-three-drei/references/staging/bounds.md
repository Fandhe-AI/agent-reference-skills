---
source: https://drei.docs.pmnd.rs/staging/bounds
---

# Bounds / useBounds

Calculates a boundary box and centers the camera accordingly. If you are using camera controls, make sure to pass them the `makeDefault` prop. `fit` fits the current view on first render. `clip` sets the cameras near/far planes. `observe` will trigger on window resize. To control the damping animation, use `maxDuration` to set the animation length in seconds, and `interpolateFunc` to define how the animation changes over time (should be an increasing function in [0, 1] interval, `interpolateFunc(0) === 0`, `interpolateFunc(1) === 1`).

## Signature / Usage

```jsx
const interpolateFunc = (t: number) => 1 - Math.exp(-5 * t) + 0.007 * t // Matches the default Bounds behavior
const interpolateFunc1 = (t: number) => -t * t * t + 2 * t * t          // Start smoothly, finish linearly
const interpolateFunc2 = (t: number) => -t * t * t + t * t + t          // Start linearly, finish smoothly

<Bounds fit clip observe margin={1.2} maxDuration={1} interpolateFunc={interpolateFunc}>
  <mesh />
</Bounds>
```

The Bounds component also acts as a context provider, use the `useBounds` hook to refresh the bounds, fit the camera, clip near/far planes, go to camera orientations or focus objects.

```jsx
function Foo() {
  const bounds = useBounds()
  useEffect(() => {
    // Calculate scene bounds
    bounds.refresh().clip().fit()

    // Or, focus a specific object or box3
    // bounds.refresh(ref.current).clip().fit()
    // bounds.refresh(new THREE.Box3()).clip().fit()

    // Or, move the camera to a specific position, and change its orientation
    // bounds.moveTo([0, 10, 10]).lookAt({ target: [5, 5, 0], up: [0, -1, 0] })

    // For orthographic cameras, reset has to be used to center the view (fit would only change its zoom to match the bounding box)
    // bounds.refresh().reset().clip().fit()
  }, [...])
}

<Bounds>
  <Foo />
</Bounds>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| maxDuration | `number` | `1.0` | Animation length in seconds |
| margin | `number` | `1.2` | Factor applied to the fitting distance (or zoom) |
| observe | `boolean` | — | Refresh again when the canvas size, the camera, the controls, `fit` or `clip` change |
| fit | `boolean` | — | Fit the view on first render |
| clip | `boolean` | — | Set the near/far planes on first render |
| interpolateFunc | `(t: number) => number` | `(t) => 1 - Math.exp(-5 * t) + 0.007 * t` | Easing of the animation |
| onFit | `(data: SizeProps) => void` | — | Called by `fit()`, for orthographic cameras only (see Notes) |

### useBounds

Every method except `getSize` returns the api, so calls can be chained.

| Name | Type | Description |
| --- | --- | --- |
| getSize | `() => SizeProps` | Returns `box`, `size`, `center` and the fitting `distance` |
| refresh | `(object?: THREE.Object3D \| THREE.Box3) => BoundsApi` | Recalculates bounds, since this can be expensive only call it when you know the view has changed |
| reset | `() => BoundsApi` | Centers the view |
| moveTo | `(position: THREE.Vector3 \| [number, number, number]) => BoundsApi` | Changes the camera position |
| lookAt | `({ target, up }) => BoundsApi` | Changes the camera orientation, with respect to the up-vector, if specified |
| clip | `() => BoundsApi` | Sets the cameras near/far planes |
| fit | `() => BoundsApi` | Centers the view for non-orthographic cameras (same as `reset`) or zooms the view for orthographic cameras |
| to | `({ position, target }) => BoundsApi` | Deprecated, use `moveTo` and `lookAt` instead |

## Notes

- `onFit` is not in the published text. In v10.7.9 it is called only in the orthographic branch of `fit()`; for other cameras `fit()` returns `reset()` before reaching it.
- The props type extends `group`, but no `group` props are applied; wrap `Bounds` in a `<group>` to transform it.
- `clip` also sets `maxDistance` of the default controls to ten times the fitting distance.
- The `[...]` dependency list in the `useBounds` example is a placeholder, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Bounds.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/staging/bounds.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Center](./center.md)
- [Stage](./stage.md)
- [CameraControls](../controls/camera-controls.md)
