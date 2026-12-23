---
source: https://drei.docs.pmnd.rs/performances/adaptive-dpr
---

# AdaptiveDpr

Drop this component into your scene and it will cut the pixel-ratio on regress according to the canvas's performance min/max settings. This allows you to temporarily reduce visual quality in exchange for more performance, for instance when the camera moves (look into drei's controls regress flag). Optionally, you can set the canvas to a pixelated filter, which would be even faster.

## Signature / Usage

```jsx
<AdaptiveDpr pixelated />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| pixelated | `boolean` | — | Set the canvas `image-rendering` to `pixelated` while regressing |

## Notes

- The pixel ratio is set to `state.performance.current * state.viewport.initialDpr`; it changes only when something regresses the canvas performance.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AdaptiveDpr.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/adaptive-dpr.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [AdaptiveEvents](./adaptive-events.md)
- [PerformanceMonitor](./performance-monitor.md)
