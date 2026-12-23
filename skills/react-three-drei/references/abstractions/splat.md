---
source: https://drei.docs.pmnd.rs/abstractions/splat
---

# Splat

A declarative abstraction around [antimatter15/splat](https://github.com/antimatter15/splat). It supports re-use, multiple splats with correct depth sorting, splats can move and behave as a regular object3d's, supports alphahash & alphatest, and stream-loading.

## Signature / Usage

```jsx
<Splat src="https://huggingface.co/cakewalk/splat-data/resolve/main/nike.splat" />
```

In order to depth sort multiple splats correectly you can either use alphaTest, for instance with a low value. But keep in mind that this can show a slight outline under some viewing conditions.

```jsx
<Splat alphaTest={0.1} src="foo.splat" />
<Splat alphaTest={0.1} src="bar.splat" />
```

You can also use alphaHash, but this can be slower and create some noise, you would typically get rid of the noise in postprocessing with a TAA pass. You don't have to use alphaHash on all splats.

```jsx
<Splat alphaHash src="foo.splat" />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| src | `string` | required | URL of a `*.splat` file; `*.ply` is not supported |
| toneMapped | `boolean` | `false` | Whether to use tone mapping |
| alphaTest | `number` | `0` | Alpha test value |
| alphaHash | `boolean` | `false` | Whether to use alpha hashing |
| chunkSize | `number` | `25000` | Chunk size for lazy loading, prevents choking the worker |

Other `mesh` props are passed through.

## Notes

- Suspends while loading; wrap it in `<Suspense>`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Splat.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/splat.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
