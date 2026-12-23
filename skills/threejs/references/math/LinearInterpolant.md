# LinearInterpolant

A basic linear interpolant. Extends `Interpolant`.

## Signature / Usage

```js
const interpolant = new THREE.LinearInterpolant(
  parameterPositions, // TypedArray
  sampleValues,       // TypedArray
  sampleSize,         // number
  resultBuffer        // TypedArray
);
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| parameterPositions | TypedArray | The ascending parameter positions of the samples, e.g. keyframe times. |
| sampleValues | TypedArray | The sample values. |
| sampleSize | number | The sample size. |
| resultBuffer | TypedArray | The result buffer. |

## Notes

- Source: https://threejs.org/docs/pages/LinearInterpolant.html (three.js r188, `src/math/interpolants/LinearInterpolant.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Interpolant](./Interpolant.md)
- [QuaternionLinearInterpolant](./QuaternionLinearInterpolant.md)
- [CubicInterpolant](./CubicInterpolant.md)
- [DiscreteInterpolant](./DiscreteInterpolant.md)
