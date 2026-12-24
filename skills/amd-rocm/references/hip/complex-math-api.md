# Complex Math API

Built-in complex number types and functions for single (float) and double precision, available on both host and device. A complex number is `z = x + yi`.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/complex_math.hip

```cpp
__global__ void computeDFT(const float* input, hipFloatComplex* output, const int N)
{
    int k = blockIdx.x * blockDim.x + threadIdx.x;
    if (k >= N) return;

    hipFloatComplex sum = make_hipFloatComplex(0.0f, 0.0f);

    for (int n = 0; n < N; n++)
    {
        float angle = -2.0f * M_PI * k * n / N;
        hipFloatComplex w = make_hipFloatComplex(cosf(angle), sinf(angle));
        hipFloatComplex x = make_hipFloatComplex(input[n], 0.0f);
        sum = hipCaddf(sum, hipCmulf(x, w));
    }

    output[k] = sum;
}
```

## Options / Props

Types:

| Type | Description |
| --- | --- |
| `hipFloatComplex` | Single-precision complex (`hipComplex` is an alias) |
| `hipDoubleComplex` | Double-precision complex |

Functions (single / double):

| Category | Single precision | Double precision |
| --- | --- | --- |
| Construction | `make_hipFloatComplex(float a, float b)` (alias `make_hipComplex`) | `make_hipDoubleComplex(double a, double b)` |
| Real part | `float hipCrealf(hipFloatComplex z)` | `double hipCreal(hipDoubleComplex z)` |
| Imaginary part | `float hipCimagf(hipFloatComplex z)` | `double hipCimag(hipDoubleComplex z)` |
| Add | `hipCaddf(p, q)` | `hipCadd(p, q)` |
| Subtract | `hipCsubf(p, q)` | `hipCsub(p, q)` |
| Multiply | `hipCmulf(p, q)` | `hipCmul(p, q)` |
| Divide | `hipCdivf(p, q)` | `hipCdiv(p, q)` |
| Fused multiply-add | `hipCfmaf(hipComplex p, hipComplex q, hipComplex r)` | `hipCfma(p, q, r)` |
| Conjugate | `hipConjf(z)` | `hipConj(z)` |
| Magnitude | `float hipCabsf(z)` | `double hipCabs(z)` |
| Squared magnitude | `float hipCsqabsf(z)` | `double hipCsqabs(z)` |

Conversion: `hipFloatComplex hipComplexDoubleToFloat(hipDoubleComplex z)`, `hipDoubleComplex hipComplexFloatToDouble(hipFloatComplex z)`.

## Notes

- Small vector constructors for `hipComplex` / `hipFloatComplex` initialization (like `float2`, `int4`) changed. Code that relied on a single value initializing all components of a vector or complex type may need updating.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/complex_math_api.html

## Related

- [math-api.md](./math-api.md)
- [low-precision-types.md](./low-precision-types.md)
