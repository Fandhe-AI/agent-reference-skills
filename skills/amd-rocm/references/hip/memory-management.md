# Memory Management Overview

HIP exposes several memory models: explicit host/device allocations copied via `hipMemcpy`, host-pinned memory for faster transfer, unified (managed) memory shared between host and device, low-level virtual memory control, and a stream-ordered allocator backed by memory pools.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/dynamic_unified_memory.hip (`HIP_CHECK` is the error-check macro defined there)

```cpp
int *a, *b, *c;

// Allocate memory for a, b and c that is accessible to both device and host codes.
HIP_CHECK(hipMallocManaged(&a, sizeof(*a)));
HIP_CHECK(hipMallocManaged(&b, sizeof(*b)));
HIP_CHECK(hipMallocManaged(&c, sizeof(*c)));

// Setup input values.
*a = 1;
*b = 2;

// Launch add() kernel on GPU.
add<<<1, 1>>>(a, b, c);

// Wait for GPU to finish before accessing on host.
HIP_CHECK(hipDeviceSynchronize());
```

## Options / Props

| Model | Covered by | Summary |
| --- | --- | --- |
| Host memory | `host-memory.md` | Pinned/page-locked allocations (`hipHostMalloc`, `hipHostRegister`) for faster host↔device transfer |
| Device memory | `device-memory.md` | Linear/pitched/3D allocation (`hipMalloc`, `hipMallocPitch`, `hipMalloc3D`) and explicit `hipMemcpy` |
| Unified memory | `unified-memory.md` | `hipMallocManaged` single-pointer allocation, migration hints (`hipMemAdvise`, `hipMemPrefetchAsync`) |
| Virtual memory | `virtual-memory.md` | Low-level address reservation and mapping (`hipMemAddressReserve`, `hipMemCreate`, `hipMemMap`) |
| Stream-ordered allocator | `stream-ordered-allocator.md` | `hipMallocAsync`/`hipFreeAsync` against explicit memory pools |
| Texture/surface | `texture-surface.md` | Cached read-only (texture) and read-write (surface) array access, including mipmaps |
| Graphics/external interop | `interop.md` | Registering and mapping OpenGL/external resources for device access |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Unified memory shares one pointer between host and device instead of explicit copies. The stream-ordered allocator frees memory in stream order, whereas `hipFree` performs an implicit `hipDeviceSynchronize()`. Since HIP 7.0 that wait does not apply to memory allocated with `hipMallocAsync` or `hipMallocFromPoolAsync`. Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/hip-7-changes.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management.html

## Related

- [host-memory.md](./host-memory.md)
- [device-memory.md](./device-memory.md)
- [unified-memory.md](./unified-memory.md)
- [stream-ordered-allocator.md](./stream-ordered-allocator.md)
