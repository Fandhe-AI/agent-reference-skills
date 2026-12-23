---
source: https://drei.docs.pmnd.rs/misc/cycle-raycast
---

# CycleRaycast

This component allows you to cycle through all objects underneath the cursor with optional visual feedback. This can be useful for non-trivial selection, CAD data, housing, everything that has layers. It does this by changing the raycasters filter function and then refreshing the raycaster.

For this to work properly your event handler have to call `event.stopPropagation()`, for instance in `onPointerOver` or `onClick`, only one element can be selective for cycling to make sense.

## Signature / Usage

```jsx
<CycleRaycast
  preventDefault={true} // Call event.preventDefault() (default: true)
  scroll={true} // Wheel events (default: true)
  keyCode={9} // Keyboard events (default: 9 [Tab])
  onChanged={(objects, cycle) => console.log(objects, cycle)} // Optional onChanged event
/>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| preventDefault | `boolean` | `true` | Call `event.preventDefault()` |
| scroll | `boolean` | `true` | Cycle with wheel events |
| keyCode | `number` | `9` | Key code for keyboard cycling (Tab) |
| onChanged | `(hits: THREE.Intersection[], cycle: number) => null` | — | Called when the intersections or the cycle change |
| portal | `React.RefObject<HTMLElement>` | — | Target checked before `onChanged` is called; defaults to the canvas parent |

## Notes

- `portal` is not listed on the published page.
- Wheel and key listeners are added to `document`.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- `onChanged` and `portal` are not dependencies of the effect that uses them, so a later `onChanged` function is ignored until another prop changes; read changing values through a ref.
- When nothing is under the cursor any more, `onChanged` receives an empty array and `NaN` as `cycle` (a modulo by zero).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/CycleRaycast.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/cycle-raycast.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
