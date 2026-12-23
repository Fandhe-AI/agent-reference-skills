---
source: https://drei.docs.pmnd.rs/loaders/loader
---

# Loader

A quick and easy loading overlay component that you can drop on top of your canvas. It's intended to "hide" the whole app, so if you have multiple suspense wrappers in your application, you should use multiple loaders. It will show an animated loadingbar and a percentage.

## Signature / Usage

```jsx
<Canvas>
  <Suspense fallback={null}>
    <AsyncModels />
  </Suspense>
</Canvas>
<Loader />
```

You can override styles, too.

Adapted (not in the official docs): the `{...name}` attribute values are written as `{name}` and the element is self-closed.

```jsx
<Loader
  containerStyles={container} // Flex layout styles
  innerStyles={inner} // Inner container styles
  barStyles={bar} // Loading-bar styles
  dataStyles={data} // Text styles
  dataInterpolation={(p) => `Loading ${p.toFixed(2)}%`} // Text
  initialState={(active) => active} // Initial black out state
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| containerStyles | `CSSProperties` | — | Merged over the full-size flex container |
| innerStyles | `CSSProperties` | — | Merged over the inner container |
| barStyles | `CSSProperties` | — | Merged over the loading bar |
| dataStyles | `CSSProperties` | — | Merged over the text |
| dataInterpolation | `(p: number) => string` | ``(p) => `Loading ${p.toFixed(2)}%` `` | Progress text |
| initialState | `(active: boolean) => boolean` | `(active) => active` | Initial shown state |

## Notes

- It renders DOM elements: place it next to `<Canvas>`, not inside it. Progress comes from `useProgress`.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The published override example writes `containerStyles={...container}` (and the same for the other style props), which is not valid JSX, and leaves `<Loader>` unclosed; the values are written as `{container}` and the element is self-closed.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/Loader.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/loader.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [useProgress](./progress-use-progress.md)
