---
source: https://drei.docs.pmnd.rs/modifiers/curve-modifier
---

# CurveModifier

Given a curve will replace the children of this component with a mesh that move along said curve calling the property `moveAlongCurve` or modifying the `uniforms.pathOffset` value on the passed ref. Uses [three's Curve Modifier](https://threejs.org/examples/#webgl_modifier_curve)

## Signature / Usage

```tsx
const curveRef = useRef<CurveModifierRef>()
const scroll = useScroll()

const curve = React.useMemo(() => new THREE.CatmullRomCurve3([...handlePos], true, 'centripetal'), [handlePos])

useFrame(() => {
  if (curveRef.current) {
    // Move continuously along the curve
    curveRef.current.moveAlongCurve(0.001)

    // Move along the curve using the scrollbar
    curveRef.current.uniforms.pathOffset.value = scroll.offset
  }
})

return (
  <CurveModifier ref={curveRef} curve={curve}>
    <mesh>
      <boxGeometry args={[10, 10]} />
    </mesh>
  </CurveModifier>
)
```

### Reference api

```tsx
type CurveModifierRef = {
  curveArray: Curve<any>[];
  curveLengthArray: number[];
  object3D: TMesh;
  splineTexure: DataTexture;
  uniforms: CurveModifierUniforms;
  updateCurve<TCurve extends Curve<any>>(index: number, curve: TCurve): void;
  moveAlongCurve(amount: number): void;
}

type CurveModifierUniforms = {
  spineTexture: IUniform<DataTexture>;
  pathOffset: INumericUniform;
  pathSegment: INumericUniform;
  spineOffset: INumericUniform;
  spineLength: INumericUniform;
  flow: INumericUniform;
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| children | `React.ReactElement` (mesh) | required | The mesh to bend |
| curve | `THREE.Curve<THREE.Vector3>` | — | Curve to follow |

The `ref` receives a `Flow` instance from `three-stdlib`.

## Notes

- The example shows both ways of moving. The `pathOffset` assignment overwrites what `moveAlongCurve` just added, so use one of them.
- `splineTexure` is spelled this way in the published type.
- With React 19 types `useRef` needs an argument; the example is kept as published.
- The `Flow` instance is created again whenever the `children` element changes, but the curve is applied only when `curve` changes. With inline children, a re-render of the parent therefore gives a new instance without the curve and with `pathOffset` reset. Keep the child element stable (for example with `useMemo`), or call `updateCurve(0, curve)` on the ref again. Read from the source, not run.
- The underlying three.js class API belongs to the `threejs` skill; `Canvas`, `useFrame` and `useThree` belong to the `react-three-fiber` skill.
- Implementation checked against: <https://github.com/pmndrs/drei/blob/v10.7.9/src/core/CurveModifier.tsx>
- Source: https://github.com/pmndrs/drei/blob/v10.7.9/docs/modifiers/curve-modifier.mdx (v10.7.9, commit 66b9bda, retrieved 2026-12-23)
