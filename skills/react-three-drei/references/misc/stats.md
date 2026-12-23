---
source: https://drei.docs.pmnd.rs/misc/stats
---

# Stats

Adds [stats](https://github.com/mrdoob/stats.js/) to document.body. It takes over the render-loop!

## Signature / Usage

```jsx
<Stats showPanel={0} className="stats" {...props} />
```

You can choose to mount Stats to a different DOM Element - for example, for custom styling:

Adapted (not in the official docs): `parent={node}` replaces the undefined `parent` variable.

```jsx
const node = useRef(document.createElement('div'))

useEffect(() => {
  node.current.id = 'test'
  document.body.appendChild(node.current)

  return () => document.body.removeChild(node.current)
}, [])

return <Stats parent={node} />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| showPanel | `number` | `0` | Panel to show |
| className | `string` | — | Classes added to the panel element |
| parent | `React.RefObject<HTMLElement>` | `document.body` | Element the panel is appended to |

## Notes

- In the implementation the panel is updated with `addEffect` / `addAfterEffect` around each frame.
- The published custom-element example ends with `parent={parent}`, but it declares no `parent`; the element it creates is held by `node`, so the example passes `parent={node}`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Stats.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/stats.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [StatsGl](./stats-gl.md)
