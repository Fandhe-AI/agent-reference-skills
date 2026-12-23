# Hardware Implementation

Describes how HIP's logical execution model (threads/warps/blocks/grids) maps onto AMD GPU compute units, across the CDNA (Instinct) and RDNA (Radeon) architecture families.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/warp_size_reduction.hip

```cpp
int deviceId = 0;
int warpSizeHost;
HIP_CHECK(hipDeviceGetAttribute(&warpSizeHost, hipDeviceAttributeWarpSize, deviceId));
```

## Options / Props

| Trait | CDNA (Instinct) | RDNA (Radeon) |
| --- | --- | --- |
| Warp/wavefront size | 64 threads | 32 threads (Wave32 is the primary execution mode) |
| SIMD layout per CU | 4 SIMD units, 16 FP32 ALUs each (64 ALUs/CU) | 2 SIMD units per CU, 32 wide each; two CUs form a work group processor (WGP) |
| Specialized units | Matrix fused multiply-add (MFMA), accumulation VGPRs (AGPRs) | — |
| Cache hierarchy | L1 (per-CU) + L2 (device-wide coherence point) | L0, L1, L2 three-level hierarchy |
| LDS bandwidth | CDNA, CDNA 2, CDNA 3: 32 banks, 128 bytes/cycle; CDNA 4: 64 banks, 256 bytes/cycle | RDNA 2, RDNA 3, RDNA 4: 64 banks, 256 bytes/cycle |

## Notes

- Context switching between resident warps on a CU is single-cycle with zero overhead, since all warp contexts remain resident.
- L2 cache is the coherence point for all GPU memory accesses; software-managed fences/atomics synchronize at this level.
- Warp size (`hipDeviceProp_t::warpSize`) must be queried at runtime rather than assumed, since it differs between CDNA and RDNA.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/understand/hardware_implementation.html

## Related

- [programming-model.md](./programming-model.md)
- [device-management.md](./device-management.md)
- [performance-guidelines.md](./performance-guidelines.md)
