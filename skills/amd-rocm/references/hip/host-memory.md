# Host Memory

Functions to allocate pinned (page-locked) host memory and register existing host allocations for faster host↔device transfer.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/pinned_host_memory.cpp (`HIP_CHECK` is the error-check macro defined there)

```cpp
const int element_number = 100;

int *host_input, *host_output;
// Host allocation
HIP_CHECK(hipHostMalloc(&host_input, element_number * sizeof(int)));
HIP_CHECK(hipHostMalloc(&host_output, element_number * sizeof(int)));

// Host data preparation
for (int i = 0; i < element_number; i++)
{
    host_input[i] = i;
}
std::memset(host_output, 0, element_number * sizeof(int));

int *device_input, *device_output;

// Device allocation
HIP_CHECK(hipMalloc(&device_input,  element_number * sizeof(int)));
HIP_CHECK(hipMalloc(&device_output, element_number * sizeof(int)));

// Device data preparation
HIP_CHECK(hipMemcpy(device_input, host_input, element_number * sizeof(int), hipMemcpyHostToDevice));
HIP_CHECK(hipMemset(device_output, 0, element_number * sizeof(int)));

// Run the kernel
// ...

HIP_CHECK(hipMemcpy(device_input, host_input, element_number * sizeof(int), hipMemcpyHostToDevice));

// Free host memory
HIP_CHECK(hipFreeHost(host_input));
HIP_CHECK(hipFreeHost(host_output));

// Free device memory
HIP_CHECK(hipFree(device_input));
HIP_CHECK(hipFree(device_output));
```

## Options / Props

| Function / Flag | Description |
| --- | --- |
| `hipHostMalloc(void** ptr, size_t size, unsigned int flags)` | Allocates pinned (page-locked) host memory; improves host↔device transfer bandwidth versus pageable memory |
| `hipFreeHost(void* ptr)` | Deallocates memory allocated with `hipHostMalloc` |
| `hipHostRegister(void* hostPtr, size_t sizeBytes, unsigned int flags)` | Page-locks an existing host allocation in place |
| `hipHostUnregister(void* hostPtr)` | Unregisters host memory previously pinned with `hipHostRegister` |
| `hipHostGetDevicePointer(void** devPtr, void* hstPtr, unsigned int flags)` | Retrieves the device-accessible pointer for host memory allocated with `hipHostMallocMapped` |
| `hipHostMallocPortable` | Flag: memory is accessible/pinned across all contexts |
| `hipHostMallocMapped` | Flag: enables device kernel access to the host allocation |
| `hipHostMallocNumaUser` | Flag: follows the user-specified NUMA policy instead of the runtime default (implemented on Linux, under development on Windows) |
| `hipHostMallocWriteCombined` | Flag: optimizes the allocation for host-to-device transfer |
| `hipHostMallocCoherent` / `hipHostMallocNonCoherent` | Flags controlling host/device memory coherence behavior; mutually exclusive. `hipHostMallocMapped` makes the memory fine-grained and `hipHostMallocNonCoherent` is then ignored |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Pinned memory is a limited system resource; over-allocating it can degrade overall system performance.
- HIP 7.16.0 (ROCm Core SDK 10.1.0): the `hipExtHostRegisterCoarseGrained` flag (0x8, "Coarse Grained host memory lock") passed to `hipHostRegister` is now honored on Windows for APUs with unified memory. Fine-grain (uncached) is the default on Windows, and coarse-grain applies only when the flag is set explicitly; previously Windows always treated registered memory as coarse-grain. This gives device kernels correct results for atomic operations on host-pinned memory. Source: https://rocm.docs.amd.com/en/docs-10.1.0/about/release-notes.html
- The copy after `// Run the kernel` in the official example is again `host_input` to `device_input`; the example never copies `device_output` to `host_output`.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/host_memory.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/coherence_control.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h

## Related

- [device-memory.md](./device-memory.md)
- [asynchronous-execution.md](./asynchronous-execution.md)
- [unified-memory.md](./unified-memory.md)
