# Math API

Device-callable math functions grouped into standard (accuracy-prioritized) functions, fast-but-lower-precision intrinsics, and integer bit-manipulation intrinsics.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/math.hip

```cpp
__global__ void test_sin(float* out, int n)
{
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n)
    {
        float x = -M_PI + (2.0f * M_PI * i) / (n - 1);
        out[i] = sinf(x);
    }
}
```

## Options / Props

| Category | Examples | Notes |
| --- | --- | --- |
| Standard functions | `sinf()`, `cosf()`, `sqrtf()`, `logf()`, `fma()`, `fabs()`, `isnan()`, `isinf()`, `copysign()`, `frexp()`, `ldexp()`, `hypot()`, `pow()` | Prioritize accuracy; most show a maximum error of 0-2 ULP versus the C++ standard library (up to 6 ULP) over the tested ranges |
| Fast intrinsics | `__sinf()`, `__cosf()`, `__expf()` | Device-only fast approximations trading precision for speed; 0-18 ULP maximum error in the official table, depending on the function |
| Integer intrinsics | `__clz()` (count leading zeros), `__popc()` (population count), `__funnelshift_l()` | Bit-manipulation and specialized integer operations |

## Notes

- ULP (units in the last place) is the absolute difference between a HIP math function's result and the corresponding standard-library function's result; check the official per-function ULP table before relying on an intrinsic in numerically sensitive code.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/math_api.html

## Related

- [complex-math-api.md](./complex-math-api.md)
- [low-precision-types.md](./low-precision-types.md)
- [cpp-language-extensions.md](./cpp-language-extensions.md)
- [kernel-language-cpp-support.md](./kernel-language-cpp-support.md)
