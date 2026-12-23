---
source: https://drei.docs.pmnd.rs/misc/stats-gl
---

# StatsGl

Adds [stats-gl](https://github.com/RenaudRohlinger/stats-gl/) to document.body. It takes over the render-loop!

## Signature / Usage

```jsx
<StatsGl className="stats" {...props} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| className | `string` | — | Classes added to the panel element |
| id | `string` | — | Id of the panel element |
| parent | `React.RefObject<HTMLElement>` | `document.body` | Element the panel is appended to |

Other props are passed to the `stats-gl` constructor when the panel is created; later changes have no effect. A `ref` receives the panel element.

## Notes

- Drei 10.7.9 depends on `stats-gl` `^2.2.8`; take option types from the 2.x line.
- The component hooks in with `addAfterEffect` and removes the panel element's `style` attribute.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/StatsGl.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/stats-gl.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Stats](./stats.md)
