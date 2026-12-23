---
source: https://drei.docs.pmnd.rs/misc/example
---

# Example

A "counter" example.

## Signature / Usage

```tsx
<Example font="/Inter_Bold.json" />
```

Ref-api:

```tsx
const api = useRef<ExampleApi>()

<Example ref={api} font="/Inter_Bold.json" />
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| font | `string` | required | Text font to use |
| color | `Color` | `'#cbcbcb'` | Text color |
| debug | `boolean` | `false` | Use a wireframe normal material |
| bevelSize | `number` | `0.04` | Text bevel size |

### ExampleApi

| Name | Type | Description |
| --- | --- | --- |
| incr | `(x?: number) => void` | Add `x` (default 1) to the counter |
| decr | `(x?: number) => void` | Subtract `x` (default 1) from the counter |

## Notes

- The component exists solely for [`CONTRIBUTING`](https://github.com/pmndrs/drei/blob/v10.7.9/CONTRIBUTING.md) purposes.
- With React 19 types `useRef` needs an argument; the ref example is kept as published.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Example.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/misc/example.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
