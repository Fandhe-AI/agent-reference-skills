---
source: https://drei.docs.pmnd.rs/abstractions/decal
---

# Decal

Abstraction around Three's `DecalGeometry`. It will use the its parent `mesh` as the decal surface by default.

The decal box has to intersect the surface, otherwise it will not be visible. if you do not specifiy a rotation it will look at the parents center point. You can also pass a single number as the rotation which allows you to spin it.

## Signature / Usage

```js
<mesh>
  <sphereGeometry />
  <meshBasicMaterial />
  <Decal
    debug // Makes "bounding box" of the decal visible
    position={[0, 0, 0]} // Position of the decal
    rotation={[0, 0, 0]} // Rotation of the decal (can be a vector or a degree in radians)
    scale={1} // Scale of the decal
  >
    <meshBasicMaterial
      map={texture}
      polygonOffset
      polygonOffsetFactor={-1} // The material should take precedence over the original
    />
  </Decal>
</mesh>
```

If you do not specify a material it will create a transparent meshBasicMaterial with a polygonOffsetFactor of -10.

```jsx
<mesh>
  <sphereGeometry />
  <meshBasicMaterial />
  <Decal map={texture} />
</mesh>
```

If declarative composition is not possible, use the `mesh` prop to define the surface the decal must attach to.

```js
<Decal mesh={ref}>
  <meshBasicMaterial map={texture} polygonOffset polygonOffsetFactor={-1} />
</Decal>
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| debug | `boolean` | — | Makes the "bounding box" of the decal visible |
| mesh | `React.RefObject<THREE.Mesh>` | parent mesh | Surface the decal attaches to |
| position | `Vector3` | — | Position of the decal |
| rotation | `Euler \| number` | — | Rotation of the decal; if omitted, the decal is oriented from the closest vertex normal, and a number additionally spins it |
| scale | `Vector3` | — | Scale of the decal |
| map | `THREE.Texture` | — | Texture for the default material |
| polygonOffsetFactor | `number` | `-10` | Polygon offset factor of the decal material |
| depthTest | `boolean` | `false` | Depth test of the decal material |

Other `mesh` props are passed through.

## Notes

- The prose says that a decal without a `rotation` looks at the center point of the parent. In v10.7.9 `Decal.tsx` instead finds the vertex of the surface geometry closest to `position` and orients the decal along the normal of that vertex. A numeric `rotation` is applied on top of that orientation.
- The component throws if neither the parent nor the `mesh` ref is a `THREE.Mesh`.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/Decal.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/abstractions/decal.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
