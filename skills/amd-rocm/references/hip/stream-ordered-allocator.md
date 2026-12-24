# Stream-Ordered Memory Allocator

Asynchronous memory allocation/free operations that are ordered relative to other work in a stream, backed by explicit memory pools.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/stream_ordered_memory_allocation.hip (`HIP_CHECK` is the error-check macro defined there; abridged)

```cpp
// Stream 0.
constexpr hipStream_t streamId = 0;

// Allocate memory with stream ordered semantics.
constexpr std::size_t numElements = 1024;
int* devData;
HIP_CHECK(hipMallocAsync(reinterpret_cast<void**>(&devData), numElements * sizeof(*devData), streamId));

// Launch the kernel to perform computation.
dim3 blockSize(256);
dim3 gridSize((numElements + blockSize.x - 1) / blockSize.x);
myKernel<<<gridSize, blockSize>>>(devData, numElements);
// Free memory with stream ordered semantics.
HIP_CHECK(hipFreeAsync(devData, streamId));
// Synchronize to ensure completion.
HIP_CHECK(hipDeviceSynchronize());
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipMallocAsync(void** dev_ptr, size_t size, hipStream_t stream)` | Inserts an allocation into the stream; the returned pointer must not be accessed until the operation completes in-order |
| `hipMallocFromPoolAsync(void** dev_ptr, size_t size, hipMemPool_t mem_pool, hipStream_t stream)` | Allocates from an explicit memory pool, ordered on the given stream |
| `hipFreeAsync(void* dev_ptr, hipStream_t stream)` | Inserts a free into the stream; accessing the memory from work launched after this call is undefined behavior |
| `hipMemPoolCreate(hipMemPool_t* mem_pool, const hipMemPoolProps* pool_props)` | Creates a custom memory pool, controlling backing device and IPC capability; accessible by default only from the device it is allocated on |
| `hipMemPoolDestroy(hipMemPool_t mem_pool)` | Destroys a memory pool |
| `hipMemPoolSetAttribute(...)` / `hipMemPoolGetAttribute(...)` | Sets/queries pool attributes such as release threshold and reuse policy |
| `hipMemPoolExportToShareableHandle(...)` / `hipMemPoolImportFromShareableHandle(...)` | Shares a memory pool across processes (IPC) |
| `hipMemPoolExportPointer(...)` / `hipMemPoolImportPointer(...)` | Shares a single pool allocation across processes |
| `hipMemGetDefaultMemPool(hipMemPool_t* memPool, hipMemLocation* location, hipMemAllocationType type)` | Returns the default memory pool for a given location and allocation type; currently only `hipMemLocationTypeDevice` is supported for `location`, and only `hipMemAllocationTypePinned` and `hipMemAllocationTypeManaged` for `type`. Added in ROCm 10.0.0 for CUDA parity |

## Notes

- IPC memory pools: use a device pointer to share a specific allocation, or a shareable handle when the importing process needs to allocate from the shared pool independently. `hipMemPoolExportPointer()` produces a serializable `hipMemPoolPtrExportData` struct that can be written to any IPC channel (for example a named pipe). The shareable handle is a POSIX file descriptor, which is process-local: transfer it with `SCM_RIGHTS` over a Unix domain socket rather than writing its integer value to a pipe
- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- This API is implemented on Linux and under development on Windows; the header marks the allocator and pool functions as Beta.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/stream_ordered_allocator.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h

## Related

- [device-memory.md](./device-memory.md)
- [device-management.md](./device-management.md)
- [asynchronous-execution.md](./asynchronous-execution.md)
