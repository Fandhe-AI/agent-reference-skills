# Precision Support

Data-type / precision support matrix for HIP C++ scalar types across CDNA1-4 and RDNA2-4 architectures. Use this to decide which reduced-precision types (fp8/fp6/fp4) are available on a given target before writing kernels or selecting a matrix-multiply library backend.

## Signature / Usage

Snippet taken from https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/low_fp_types.html

```cpp
__device__ __hip_fp8_storage_t d_convert_float_to_fp8(
  float in,
  __hip_fp8_interpretation_t interpret,
  __hip_saturation_t sat) {
  return __hip_cvt_float_to_fp8(in, sat, interpret);
}
```

## Options / Props

| HIP C++ Type | CDNA1 | CDNA2 | CDNA3 | CDNA4 | RDNA2 | RDNA3 | RDNA4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| int8_t, uint8_t | Y | Y | Y | Y | Y | Y | Y |
| int16_t, uint16_t | Y | Y | Y | Y | Y | Y | Y |
| int32_t, uint32_t | Y | Y | Y | Y | Y | Y | Y |
| int64_t, uint64_t | Y | Y | Y | Y | Y | Y | Y |
| `__hip_fp4_e2m1` | N | N | N | Y | N | N | N |
| `__hip_fp6_e2m3` | N | N | N | Y | N | N | N |
| `__hip_fp6_e3m2` | N | N | N | Y | N | N | N |
| `__hip_fp8_e4m3_fnuz` | N | N | Y | N | N | N | N |
| `__hip_fp8_e5m2_fnuz` | N | N | Y | N | N | N | N |
| `__hip_fp8_e4m3` | N | N | N | Y | N | N | Y |
| `__hip_fp8_e5m2` | N | N | N | Y | N | N | Y |
| half (float16) | Y | Y | Y | Y | Y | Y | Y |
| bfloat16 | Y | Y | Y | Y | Y | Y | Y |
| float (float32) | Y | Y | Y | Y | Y | Y | Y |
| double (float64) | Y | Y | Y | Y | Y | Y | Y |

## Notes

- Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/precision-support.html
- Y means the type is supported natively or through hardware emulation; emulated types can run below full instruction throughput. For example, 64-bit integer operations might need several instructions on the 32-bit integer ALUs, while 16-bit integer operations run on them at full rate. The table merges compute-unit and matrix-core support: fp4, fp6 and fp8 are supported by matrix cores only, not by the compute units' regular arithmetic. On a gfx94x GPU, `__hip_cvt_float_to_fp8` produces the `_fnuz` type
- In `amd_hip_fp8.h` the fp8 constructors are guarded by target. In gfx942 device code the OCP types have host-only constructors; in gfx950, gfx1170, gfx1171, gfx1200, gfx1201 and gfx1250 device code the `_fnuz` types do. On the other targets, such as gfx90a or RDNA2, both variants keep `__host__ __device__` constructors, which convert in software. Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/include/hip/amd_detail/amd_hip_fp8.h
- CDNA3 (MI300 series) only supports the `_fnuz` fp8 variants natively (finite values and NaN only: no infinity and no signed zero; NaN is encoded as negative zero); CDNA4 (MI350 series) switches to the standard `e4m3`/`e5m2` encodings and adds fp4/fp6, matching the newer OCP micro-scaling formats.
- RDNA4 supports fp8 (`e4m3`/`e5m2`, non-`_fnuz`) on its matrix cores; RDNA2 and RDNA3 support no fp4, fp6 or fp8 type.
- Integer types (int8-int64) and the fp16, bf16, fp32 and fp64 types are supported across every listed generation; only the reduced-precision fp4/fp6/fp8 matrix types vary.
- `tensorfloat32` has no HIP C++ type. The official table lists it as an internal matrix-core type on CDNA3 and CDNA4, and hipBLASLt offers it as an internal compute type only. On CDNA4 it is not a hardware format: the CDNA 4 white paper says it is supported through software emulation using BF16. Source: https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/white-papers/amd-cdna-4-architecture-whitepaper.pdf
- The types and support levels here describe AMD CDNA/RDNA hardware and are distinct from NVIDIA tensor core precision support, which is defined per compute capability.

## Related

- [cdna-architecture.md](./cdna-architecture.md)
- [mi300-microarchitecture.md](./mi300-microarchitecture.md)
- [gpu-arch-specs.md](./gpu-arch-specs.md)
