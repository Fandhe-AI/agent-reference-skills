# Device Memory

Core functions to allocate linear/pitched/3D device memory and copy data between host and device.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/explicit_memory.hip (`HIP_CHECK` is the error-check macro defined there)

```cpp
int a, b, c;
int *d_a, *d_b, *d_c;

// Setup input values.
a = 1;
b = 2;

// Allocate device copies of a, b and c.
HIP_CHECK(hipMalloc(&d_a, sizeof(*d_a)));
HIP_CHECK(hipMalloc(&d_b, sizeof(*d_b)));
HIP_CHECK(hipMalloc(&d_c, sizeof(*d_c)));

// Copy input values to device.
HIP_CHECK(hipMemcpy(d_a, &a, sizeof(*d_a), hipMemcpyHostToDevice));
HIP_CHECK(hipMemcpy(d_b, &b, sizeof(*d_b), hipMemcpyHostToDevice));

// Launch add() kernel on GPU.
add<<<1, 1>>>(d_a, d_b, d_c);

// Copy the result back to the host.
HIP_CHECK(hipMemcpy(&c, d_c, sizeof(*d_c), hipMemcpyDeviceToHost));

// Cleanup allocated memory.
HIP_CHECK(hipFree(d_a));
HIP_CHECK(hipFree(d_b));
HIP_CHECK(hipFree(d_c));

// Prints the result.
std::cout << a << " + " << b << " = " << c << std::endl;
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipMalloc(void** ptr, size_t size)` | Allocates linear global (device) memory |
| `hipFree(void* ptr)` | Deallocates device memory allocated via `hipMalloc`; cannot free memory allocated from within a kernel. Performs an implicit `hipDeviceSynchronize()` |
| `hipMemcpy(void* dst, const void* src, size_t sizeBytes, hipMemcpyKind kind)` | Blocking copy between host/device using a direction kind (`hipMemcpyHostToDevice`, `hipMemcpyDeviceToHost`, `hipMemcpyDeviceToDevice`, `hipMemcpyDefault`) |
| `hipMemcpyToSymbol(...)` / `hipMemcpyFromSymbol(...)` | Copies data to/from a `__constant__`/`__device__` global symbol |
| `hipMemset(void* dst, int value, size_t sizeBytes)` | Fills device memory with a byte value |
| `hipMallocPitch(void** ptr, size_t* pitch, size_t width, size_t height)` | Allocates 2D memory with row padding for coalesced access, returning the row pitch |
| `hipMalloc3D(hipPitchedPtr* pitchedDevPtr, hipExtent extent)` | Allocates 3D memory with pitch, described by a `hipExtent` |
| `hipMallocArray(...)` / `hipMalloc3DArray(...)` | Allocates `hipArray_t` memory used for texture operations; `hipMallocArray` takes only width and height (1D/2D), `hipMalloc3DArray` takes a `hipExtent` |
| `hipCreateTextureObject(...)` | Creates a texture object for cached, read-only memory access with addressing/filtering modes |
| `hipCreateSurfaceObject(...)` | Creates a surface object, a read-write counterpart to texture objects |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Unlike unified memory, device memory must be explicitly copied to/from the host; see `unified-memory.md` for the managed-memory alternative.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/device_memory.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h

## Related

- [host-memory.md](./host-memory.md)
- [memory-management.md](./memory-management.md)
- [texture-surface.md](./texture-surface.md)
