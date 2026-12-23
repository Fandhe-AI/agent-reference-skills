---
source: https://drei.docs.pmnd.rs/abstractions/computed-attribute
---

# ComputedAttribute

Create and attach an attribute declaratively.

## Signature / Usage

Adapted (not in the official docs): pass a typed array to `THREE.BufferAttribute`.

```tsx
<sphereGeometry>
  <ComputedAttribute
    // attribute will be added to the geometry with this name
    name="my-attribute-name"
    compute={(geometry) => {
      // ...someLogic;
      return new THREE.BufferAttribute(new Float32Array([1, 2, 3]), 1)
    }}
    // you can pass any BufferAttribute prop to this component, eg.
    usage={THREE.StaticReadUsage}
  />
</sphereGeometry>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| name | `string` | required | Attribute name added to the geometry |
| compute | `(geometry: BufferGeometry) => BufferAttribute` | required | Called with the parent geometry; returns the attribute to copy |

Other `bufferAttribute` props (except `args`) are passed through, for example `usage`.

## Notes

- The example is adapted: the published snippet passes a plain array to `new THREE.BufferAttribute`, and three.js throws a `TypeError` for arrays that are not typed arrays. A `Float32Array` is passed instead.
- Use it only as a child of a `BufferGeometry`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/ComputedAttribute.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/computed-attribute.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)

## Related

- [Sampler](./sampler.md)
