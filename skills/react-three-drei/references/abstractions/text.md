---
source: https://drei.docs.pmnd.rs/abstractions/text
---

# Text

Hi-quality text rendering w/ signed distance fields (SDF) and antialiasing, using [troika-3d-text](https://github.com/protectwise/troika/tree/master/packages/troika-3d-text). All of troikas props are valid! Text is suspense-based!

## Signature / Usage

```jsx
<Text color="black" anchorX="center" anchorY="middle">
  hello world!
</Text>
```

Text will suspend while loading the font data, but in order to completely avoid FOUC you can pass the characters it needs to render.

```jsx
<Text font={fontUrl} characters="abcdefghijklmnopqrstuvwxyz0123456789!">
  hello world!
</Text>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| children | `React.ReactNode` | required | Strings and numbers become the text; other elements are rendered as children |
| characters | `string` | — | Characters to preload |
| font | `string` | — | Font URL |
| fontSize | `number` | `1` | Font size |
| color | `ReactThreeFiber.Color` | — | Text color |
| anchorX | `number \| 'left' \| 'center' \| 'right'` | `'center'` | Horizontal anchor |
| anchorY | `number \| 'top' \| 'top-baseline' \| 'middle' \| 'bottom-baseline' \| 'bottom'` | `'middle'` | Vertical anchor |
| maxWidth | `number` | — | Maximum line width |
| lineHeight | `number` | — | Line height |
| letterSpacing | `number` | — | Letter spacing |
| textAlign | `'left' \| 'right' \| 'center' \| 'justify'` | — | Alignment |
| sdfGlyphSize | `number` | `64` | SDF glyph size |
| onSync | `(troika: any) => void` | — | Called after the text has synced |

All of troika's props are valid; the table lists the common ones.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Text.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/text.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
