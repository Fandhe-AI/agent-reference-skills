---
source: https://drei.docs.pmnd.rs/controls/presentation-controls
---

# PresentationControls

Semi-OrbitControls with spring-physics, polar zoom and snap-back, for presentational purposes. These controls do not turn the camera but will spin their contents. They will not suddenly come to rest when they reach limits like OrbitControls do, but rather smoothly anticipate stopping position.

## Signature / Usage

Adapted (not in the official docs): replace the removed `config` prop with `damping` and describe `snap`.

```jsx
<PresentationControls
  enabled={true} // the controls can be disabled by setting this to false
  global={false} // Spin globally or by dragging the model
  cursor={true} // Whether to toggle cursor style on drag
  snap={false} // Snap-back to center (a number sets the snap-back damping time)
  speed={1} // Speed factor
  zoom={1} // Zoom factor when half the polar-max is reached
  rotation={[0, 0, 0]} // Default rotation
  polar={[0, Math.PI / 2]} // Vertical limits
  azimuth={[-Infinity, Infinity]} // Horizontal limits
  damping={0.25} // Damping time of the movement
  domElement={events.connected} // The DOM element events for this controller will attach to
>
  <mesh />
</PresentationControls>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| enabled | `boolean` | `true` | The controls can be disabled by setting this to false |
| global | `boolean` | — | Spin globally or by dragging the model |
| cursor | `boolean` | `true` | Whether to toggle cursor style on drag |
| snap | `Boolean \| number` | — | Snap-back to center; a number is the damping time of the snap-back |
| speed | `number` | `1` | Speed factor |
| zoom | `number` | `1` | Zoom factor when half the polar-max is reached |
| rotation | `[number, number, number]` | `[0, 0, 0]` | Default rotation |
| polar | `[number, number]` | `[0, Math.PI / 2]` | Vertical limits |
| azimuth | `[number, number]` | `[-Infinity, Infinity]` | Horizontal limits |
| damping | `number` | `0.25` | Damping time of the movement |
| domElement | `HTMLElement` | `events.connected`, else `gl.domElement` | The DOM element events for this controller will attach to |

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The example is adapted: the published snippet passes `config={{ mass: 1, tension: 170, friction: 26 }}`, a prop that v10.7.9 does not have (`damping` replaces it), and describes `snap` as also accepting a spring config, while it accepts a boolean or a number.
- `events` in the example is the fiber state (`useThree((state) => state.events)`).
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/PresentationControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/controls/presentation-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Controls](./introduction.md)
- [ScrollControls](./scroll-controls.md)
