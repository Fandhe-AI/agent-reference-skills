---
source: https://drei.docs.pmnd.rs/controls/scroll-controls
---

# ScrollControls

Scroll controls create an HTML scroll container in front of the canvas. Everything you drop into the `<Scroll>` component will be affected.

You can listen and react to scroll with the `useScroll` hook which gives you useful data like the current scroll `offset`, `delta` and functions for range finding: `range`, `curve` and `visible`. The latter functions are especially useful if you want to react to the scroll offset, for instance if you wanted to fade things in and out if they are in or out of view.

## Signature / Usage

Adapted (not in the official docs): place the later pages at negative y and position their headings absolutely.

```jsx
;<ScrollControls pages={3} damping={0.1}>
  {/* Canvas contents in here will *not* scroll, but receive useScroll! */}
  <SomeModel />
  <Scroll>
    {/* Canvas contents in here will scroll along */}
    <Foo position={[0, 0, 0]} />
    <Foo position={[0, -viewport.height, 0]} />
    <Foo position={[0, -viewport.height * 2, 0]} />
  </Scroll>
  <Scroll html>
    {/* DOM contents in here will scroll along */}
    <h1>html in here (optional)</h1>
    <h1 style={{ position: 'absolute', top: '100vh' }}>second page</h1>
    <h1 style={{ position: 'absolute', top: '200vh' }}>third page</h1>
  </Scroll>
</ScrollControls>

function Foo(props) {
  const ref = useRef()
  const data = useScroll()
  useFrame(() => {
    // data.offset = current scroll position, between 0 and 1, dampened
    // data.delta = current delta, between 0 and 1, dampened

    // Will be 0 when the scrollbar is at the starting position,
    // then increase to 1 until 1 / 3 of the scroll distance is reached
    const a = data.range(0, 1 / 3)
    // Will start increasing when 1 / 3 of the scroll distance is reached,
    // and reach 1 when it reaches 2 / 3rds.
    const b = data.range(1 / 3, 1 / 3)
    // Same as above but with a margin of 0.1 on both ends
    const c = data.range(1 / 3, 1 / 3, 0.1)
    // Will move between 0-1-0 for the selected range
    const d = data.curve(1 / 3, 1 / 3)
    // Same as above, but with a margin of 0.1 on both ends
    const e = data.curve(1 / 3, 1 / 3, 0.1)
    // Returns true if the offset is in range and false if it isn't
    const f = data.visible(2 / 3, 1 / 3)
    // The visible function can also receive a margin
    const g = data.visible(2 / 3, 1 / 3, 0.1)
  })
  return <mesh ref={ref} {...props} />
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| eps | `number` | `0.00001` | Precision |
| horizontal | `boolean` | `false` | Horizontal scroll (vertical by default) |
| infinite | `boolean` | `false` | Infinite scroll (experimental!) |
| pages | `number` | `1` | Defines the length of the scroll area, each page is height:100% |
| distance | `number` | `1` | A factor that increases scroll bar travel |
| damping | `number` | `0.25` | Friction in seconds |
| maxSpeed | `number` | `Infinity` | Clamps the maximum speed |
| prepend | `boolean` | `false` | If true attaches the scroll container before the canvas |
| enabled | `boolean` | `true` | Enable or disable scroll handling |
| style | `React.CSSProperties` | `{}` | Style of the scroll container |
| children | `React.ReactNode` | required | Contents |

### Scroll and useScroll

| Name | Type | Description |
| --- | --- | --- |
| `<Scroll>` `html` | `boolean` | Scroll DOM contents instead of canvas contents |
| `<Scroll>` `style` | `React.CSSProperties` | Only with `html` |
| offset | `number` | Current scroll position, between 0 and 1, damped |
| delta | `number` | Current delta, damped |
| range | `(from, distance, margin?) => number` | 0 to 1 over the range |
| curve | `(from, distance, margin?) => number` | 0 to 1 to 0 over the range |
| visible | `(from, distance, margin?) => boolean` | Whether the offset is in the range |

## Notes

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The published type comment gives `0.2` as the default of `damping`; in v10.7.9 the default is `0.25`.
- `SomeModel`, `Foo` and `viewport` in the example come from your own code (`viewport` is from `useThree`).
- The example is adapted: `<Scroll>` moves canvas contents only upward as you scroll (`group.position.y = height * (pages - 1) * offset`, unless `infinite`), so later pages belong at negative y; the published positive y values stay above the view. `top` has no effect on a statically positioned `<h1>`, so the second and third headings set `position: 'absolute'`.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/ScrollControls.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/controls/scroll-controls.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [MotionPathControls](./motion-path-controls.md)
- [PresentationControls](./presentation-controls.md)
