---
source: https://drei.docs.pmnd.rs/misc/use-cursor
---

# useCursor

A small hook that sets the css body cursor according to the hover state of a mesh, so that you can give the user visual feedback when the mouse enters a shape. Arguments 1 and 2 determine the style, the defaults are: onPointerOver = 'pointer', onPointerOut = 'auto'.

## Signature / Usage

```jsx
const [hovered, set] = useState()
useCursor(hovered, /*'pointer', 'auto', document.body*/)
return (
  <mesh onPointerOver={() => set(true)} onPointerOut={() => set(false)}>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| hovered | `boolean` | required | Hover state |
| onPointerOver | `string` | `'pointer'` | Cursor while hovered |
| onPointerOut | `string` | `'auto'` | Cursor after hovering |
| container | `HTMLElement` | `document.body` | Element whose cursor is set |

## Notes

- The example elides its closing tag, as published.
- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The effect depends only on `hovered`, so changing the other arguments while the mesh is hovered has no effect until the next change of `hovered`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/useCursor.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-cursor.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
