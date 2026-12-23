# Hardware Features by Architecture

Which HIP-visible hardware features are available depends on the target GPU architecture family (RDNA1-3 for Radeon, CDNA1-3 for Instinct).

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/simple_device_query.cpp

```cpp
int deviceCount;
if (hipGetDeviceCount(&deviceCount) == hipSuccess)
{
    for (int i = 0; i < deviceCount; ++i)
    {
        hipDeviceProp_t prop;
        if (hipGetDeviceProperties(&prop, i) == hipSuccess)
            std::cout << "Device" << i << prop.name << std::endl;
    }
}
```

## Options / Props

| Feature | Support |
| --- | --- |
| Atomics on 32/64-bit integers (global/shared memory) | All architectures (RDNA1-3, CDNA1-3) |
| Warp vote functions, memory fences, sync functions, surface functions | All architectures |
| Float16 half-precision ops, packed 16-bit float math | All architectures |
| On-chip ECC | All architectures |
| 3D grid, up to 2^32-1 total threads (grid dimension x up to 2^32-1; y and z up to 2^16-1; see `occupancy.md` for the per-dimension limit on `gridDim x blockDim`) | All architectures |
| Atomic floating-point add (32/64-bit, global/shared) | RDNA2+/CDNA2+ only |
| Bfloat16 | CDNA1+ and RDNA3 only |
| 8-bit floating-point types, TensorFloat32 | CDNA3 only |
| Packed 32-bit float math | CDNA2, CDNA3 only |
| Matrix Cores (MFMA) | CDNA1, CDNA2, CDNA3 only |
| Wavefront size | CDNA: 64; RDNA: 32 (the compiler option `mwavefrontsize64` is not supported by the HIP runtime) |

## Notes

- The official table covers only RDNA1-3 and CDNA1-3, so "only" above compares those architectures. It says nothing about CDNA4 or RDNA4; for example, `low-precision-types.md` lists FP8 support for them.
- Always check `hipDeviceProp_t` (including its `arch` feature flags) or `hipDeviceGetAttribute` at runtime rather than assuming a feature is present, since support varies by architecture generation (see `hardware-implementation.md`).
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hardware_features.html

## Related

- [hardware-implementation.md](./hardware-implementation.md)
- [cooperative-groups.md](./cooperative-groups.md)
- [math-api.md](./math-api.md)
