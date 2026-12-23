---
source: https://drei.docs.pmnd.rs/abstractions/text3d
---

# Text3D

Render 3D text using ThreeJS's `TextGeometry`.

Text3D will suspend while loading the font data. Text3D requires fonts in JSON format generated through [typeface.json](http://gero3.github.io/facetype.js), either as a path to a JSON file or a JSON object. If you face display issues try checking "Reverse font direction" in the typeface tool.

## Signature / Usage

```jsx
<Text3D font={fontUrl} {...textOptions}>
  Hello world!
  <meshNormalMaterial />
</Text3D>
```

You can use any material. `textOptions` are options you'd pass to the `TextGeometry` constructor. Find more information about available options [here](https://threejs.org/docs/index.html?q=textg#examples/en/geometries/TextGeometry).

You can align the text using the [`<Center>`](../staging/center.md) component.

Adapted (not in the official docs): pass the required `font` prop.

```jsx
<Center top left>
  <Text3D font={fontUrl}>hello</Text3D>
</Center>
```

It adds three properties that do not exist in the original `TextGeometry`, `lineHeight`, `letterSpacing` and smooth. LetterSpacing is a factor that is `1` by default. LineHeight is in threejs units and `0` by default. Smooth merges vertices with a tolerance and calls computeVertexNormals.

Adapted (not in the official docs): pass the required `font` prop.

```jsx
<Text3D font={fontUrl} smooth={1} lineHeight={0.5} letterSpacing={-0.025}>{`hello\nworld`}</Text3D>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| font | `FontData \| string` | required | Path to a typeface JSON file, or the JSON object |
| smooth | `number` | — | Merges vertices with this tolerance and calls `computeVertexNormals` |
| letterSpacing | `number` | `0` | Extra space added after each character, in three.js units |
| lineHeight | `number` | `1` | Multiplier applied to the line height of the font |
| size | `number` | `1` | `TextGeometry` option |
| height | `number` | `0.2` | `TextGeometry` option |
| curveSegments | `number` | `8` | `TextGeometry` option |
| bevelEnabled | `boolean` | `false` | `TextGeometry` option |
| bevelThickness | `number` | `0.1` | `TextGeometry` option |
| bevelSize | `number` | `0.01` | `TextGeometry` option |
| bevelOffset | `number` | `0` | `TextGeometry` option |
| bevelSegments | `number` | `4` | `TextGeometry` option |

Other `mesh` props are passed through.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The defaults above differ from the prose: in v10.7.9 `letterSpacing` defaults to `0` and `lineHeight` to `1`, the reverse of what the text states.
- The units in the prose are also reversed. `createPaths` in three-stdlib 2.36.1 moves down by `line_height * options.lineHeight` at each line break (a factor) and adds `options.letterSpacing` to the advance of each character (three.js units).
- Adapted: the official `<Center>` and `smooth` examples omit `font`. It is a required prop in `Text3D.tsx`, and the component cannot build the text geometry without font data.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Text3D.tsx>
- Implementation checked against: <https://registry.npmjs.org/three-stdlib/-/three-stdlib-2.36.1.tgz> (`loaders/FontLoader.js`, `geometries/TextGeometry.js`, retrieved 2026-12-23)
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/text3d.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Text](./text.md)
- [Center](../staging/center.md)
