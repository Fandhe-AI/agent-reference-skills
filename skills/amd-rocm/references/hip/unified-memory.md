# Unified Memory

Managed memory allows a single pointer to be shared and accessed from both host and device, with the runtime handling migration.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/data_prefetching.hip (`HIP_CHECK` is the error-check macro defined there)

```cpp
int *a, *b, *c;
int deviceId;
HIP_CHECK(hipGetDevice(&deviceId)); // Get the current device ID

// Allocate memory for a, b and c that is accessible to both device and host codes.
HIP_CHECK(hipMallocManaged(&a, sizeof(*a)));
HIP_CHECK(hipMallocManaged(&b, sizeof(*b)));
HIP_CHECK(hipMallocManaged(&c, sizeof(*c)));

// Setup input values.
*a = 1;
*b = 2;

// Prefetch the data to the GPU device.
HIP_CHECK(hipMemPrefetchAsync(a, sizeof(*a), deviceId, 0));
HIP_CHECK(hipMemPrefetchAsync(b, sizeof(*b), deviceId, 0));
HIP_CHECK(hipMemPrefetchAsync(c, sizeof(*c), deviceId, 0));
// Launch add() kernel on GPU.
add<<<1, 1>>>(a, b, c);

// Prefetch the result back to the CPU.
HIP_CHECK(hipMemPrefetchAsync(c, sizeof(*c), hipCpuDeviceId, 0));

// Wait for the prefetch operations to complete.
HIP_CHECK(hipDeviceSynchronize());
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipMallocManaged(void** ptr, size_t size, unsigned int flags)` | Allocates memory accessible to both CPU and GPU through one pointer; falls back to host-allocation behavior on hardware without Heterogeneous Memory Management (HMM) |
| `hipMemPrefetchAsync(const void* dev_ptr, size_t count, int device, hipStream_t stream)` | Asynchronously migrates a managed memory range to the specified device |
| `hipMemPrefetchAsync_v2(...)` | Variant using a location struct instead of a raw device ID |
| `hipMemPrefetchBatchAsync(...)` | Prefetches multiple memory ranges in a single call |
| `hipMemDiscardBatchAsync(...)` | Asynchronously discards managed memory ranges, signaling the data can be reclaimed; reading a discarded range without a prior write/prefetch returns an indeterminate value. Linux only, requires XNACK, Beta |
| `hipMemAdvise(const void* dev_ptr, size_t count, hipMemoryAdvise advice, int device)` | Hints usage patterns (e.g. read-mostly, preferred location) to the runtime |
| `hipMemAdvise_v2(...)` | Variant using a location struct |
| `hipMemRangeGetAttribute(...)` | Queries a current attribute of a managed memory range |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- The header describes this API as implemented on Linux and under development on Windows. Page-fault migration requires XNACK (`HSA_XNACK=1`) on devices that support it.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/unified_memory.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h

## Related

- [device-memory.md](./device-memory.md)
- [virtual-memory.md](./virtual-memory.md)
