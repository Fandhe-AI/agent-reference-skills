---
source: https://drei.docs.pmnd.rs/portals/view
---

# View

Views use gl.scissor to cut the viewport into segments. You tie a view to a tracking div which then controls the position and bounds of the viewport. This allows you to have multiple views with a single, performant canvas. These views will follow their tracking elements, scroll along, resize, etc.

It is advisable to re-connect the event system to a parent that contains both the canvas and the html content.
This ensures that both are accessible/selectable and even allows you to mount controls or other deeper
integrations into your view.

## Signature / Usage

You can define as many views as you like, directly mix them into your dom graph, right where you want them to appear. `View` is an unstyled HTML DOM element (by default a div, and it takes the same properties as one). Use `View.Port` inside the canvas to output them. The canvas should ideally fill the entire screen with absolute positioning, underneath HTML or on top of it, as you prefer.

```jsx
return (
  <main ref={container}>
    <h1>Html content here</h1>
    <View style={{ width: 200, height: 200 }}>
      <mesh geometry={foo} />
      <OrbitControls />
    </View>
    <View className="canvas-view">
      <mesh geometry={bar} />
      <CameraControls />
    </View>
    <Canvas eventSource={container}>
      <View.Port />
    </Canvas>
  </main>
)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| as | `string` | `'div'` | Root element type |
| id | `string` | — | CSS id prop |
| className | `string` | — | CSS classname prop |
| style | `React.CSSProperties` | — | CSS style prop |
| visible | `boolean` | `true` | If the view is visible or not |
| index | `number` | `1` | Views take over the render loop, optional render index |
| frames | `number` | `Infinity` | If you know your view is always at the same place set this to 1 to avoid needless getBoundingClientRect overhead |
| children | `React.ReactNode` | — | The scene to render, if you leave this undefined it will render the default scene |
| track | `React.RefObject<HTMLElement>` | — | Deprecated (use inline Views, see [drei#1784](https://github.com/pmndrs/drei/pull/1784)): the tracking element, the view will be cut according to its whereabouts |

`View.Port` is the static component that outputs the views inside the canvas.

## Notes

> Note that `@react-three/fiber` newer than `^8.1.0` is required for `View` to work correctly if the
> canvas/react three fiber root is not fullscreen. A warning will be logged if drei is used with older
> versions of `@react-three/fiber`.

- Web only: exported from `@react-three/drei`, not from `@react-three/drei/native`.
- The comparison for `frames` is `<=`, so `frames={1}` measures the element twice; the counter also restarts when the view re-renders (from reading the source, not run).
- A `View` placed inside the `Canvas` without `track` has no rectangle and draws nothing (from reading the source, not run).
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/web/View.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/portals/view.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Hud](./hud.md)
- [OrbitControls and other controls](../controls/introduction.md)
- [CameraControls](../controls/camera-controls.md)
