---
source: https://drei.docs.pmnd.rs/misc/use-context-bridge
---

# useContextBridge

Allows you to forward contexts provided above the `<Canvas />` to be consumed from within the `<Canvas />` normally

## Signature / Usage

Adapted (not in the official docs): the comment-only `return ( )` in `Scene` returns an element.

```jsx
function SceneWrapper() {
  // bridge any number of contexts
  // Note: These contexts must be provided by something above this SceneWrapper component
  //       You cannot render the providers for these contexts inside this component
  const ContextBridge = useContextBridge(ThemeContext, GreetingContext)
  return (
    <Canvas>
      <ContextBridge>
        <Scene />
      </ContextBridge>
    </Canvas>
  )
}

function Scene() {
  // we can now consume a context within the Canvas
  const theme = React.useContext(ThemeContext)
  const greeting = React.useContext(GreetingContext)
  return <mesh />
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| ...contexts | `React.Context<any>[]` | required | Contexts to bridge; returns a provider component |

## Notes

- The bridge component is created once; it reads the latest context values from a ref.
- The published `Scene` returns parentheses that contain only a comment, which is a syntax error; it returns `<mesh />` instead.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useContextBridge.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/use-context-bridge.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
