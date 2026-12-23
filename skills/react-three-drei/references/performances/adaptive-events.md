---
source: https://drei.docs.pmnd.rs/performances/adaptive-events
---

# AdaptiveEvents

Drop this component into your scene and it will switch off the raycaster while the system is in regress.

## Signature / Usage

```jsx
<AdaptiveEvents />
```

## Notes

- The component takes no props. It sets the events `enabled` flag to `state.performance.current === 1` and restores the previous value on unmount.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AdaptiveEvents.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/performances/adaptive-events.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [AdaptiveDpr](./adaptive-dpr.md)
