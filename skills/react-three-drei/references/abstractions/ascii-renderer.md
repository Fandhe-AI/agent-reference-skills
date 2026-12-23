---
source: https://drei.docs.pmnd.rs/abstractions/ascii-renderer
---

# AsciiRenderer

Abstraction of three's [AsciiEffect](https://threejs.org/examples/?q=as#webgl_effects_ascii). It creates a DOM layer on top of the canvas and renders the scene as ascii characters.

## Signature / Usage

```jsx
<Canvas>
  <AsciiRenderer />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| renderIndex | `number` | `1` | Render index (`useFrame` priority) |
| bgColor | `string` | `black` | CSS background color (can be `"transparent"`) |
| fgColor | `string` | `white` | CSS character color |
| characters | `string` | `' .:-+*=%@#'` | Characters |
| invert | `boolean` | `true` | Invert character |
| color | `boolean` | `false` | Colorize output (very expensive!) |
| resolution | `number` | `0.15` | Level of detail |

## Notes

- The example elides the closing `</Canvas>` tag, as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/AsciiRenderer.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/ascii-renderer.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
