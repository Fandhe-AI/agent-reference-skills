---
source: https://drei.docs.pmnd.rs/loaders/use-font
---

# useFont

Uses THREE.FontLoader to load a font and returns a `THREE.Font` object. It also accepts a JSON object as a parameter. You can use this to preload or share a font across multiple components.

## Signature / Usage

Adapted (not in the official docs): `Text3D` receives `font.data` instead of the `Font` instance.

```jsx
const font = useFont('/fonts/helvetiker_regular.typeface.json')
return <Text3D font={font.data} />
```

In order to preload you do this:

```jsx
useFont.preload('/fonts/helvetiker_regular.typeface.json')
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| font | `string \| FontData` | required | URL of a typeface JSON file, or the parsed JSON object |

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The `FontLoader` used here comes from `three-stdlib`; a string is loaded with `fetch`.
- The published example passes the returned `Font` instance to `Text3D`. In v10.7.9 `Text3D` takes a URL or the typeface JSON and calls `useFont` on it, so an instance would be parsed as if it were the JSON and drawing any text would fail; the instance keeps the JSON in `data`. Passing the same URL to `Text3D` also works and reuses the cached font. See <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Text3D.tsx>.
- `useFont.preload(font)` and `useFont.clear(font)` are also available.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/useFont.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/loaders/use-font.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Text3D](../abstractions/text3d.md)
