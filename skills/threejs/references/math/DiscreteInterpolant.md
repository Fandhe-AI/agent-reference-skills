# DiscreteInterpolant

Interpolant that evaluates to the sample value at the position preceding the parameter. Extends `Interpolant`.

## Signature / Usage

```js
const interpolant = new THREE.DiscreteInterpolant(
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

- Source: https://threejs.org/docs/pages/DiscreteInterpolant.html (three.js r188, `src/math/interpolants/DiscreteInterpolant.js`; JSDoc from tag r188 / commit ef8cc64)

## Related

- [Interpolant](./Interpolant.md)
- [LinearInterpolant](./LinearInterpolant.md)
