# QuaternionLinearInterpolant

Spherical linear unit quaternion interpolant (SLERP). Extends `Interpolant`.

## Signature / Usage

```js
const interpolant = new THREE.QuaternionLinearInterpolant(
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

- Source: https://threejs.org/docs/pages/QuaternionLinearInterpolant.html (three.js r188, `src/math/interpolants/QuaternionLinearInterpolant.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Interpolant](./Interpolant.md)
- [LinearInterpolant](./LinearInterpolant.md)
- [Quaternion](./Quaternion.md)
