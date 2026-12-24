# Virtual Memory Management

Low-level API to reserve virtual address ranges, create physical memory handles independently, and map/unmap/share them explicitly.

## Signature / Usage

Adapted (not in the official docs): the official steps joined into one sequence, with the access flag spelled as in the header (see Notes); `padded_size` is declared here. `ptr` (`void*`), `size` (the requested size in bytes), `currentDev` (the device id) and `ROUND_UP` (rounds up to a multiple of the granularity) come from your own code

```cpp
size_t granularity = 0;
hipMemGenericAllocationHandle_t allocHandle;
hipMemAllocationProp prop = {};
prop.type = hipMemAllocationTypePinned;
prop.location.type = hipMemLocationTypeDevice;
prop.location.id = currentDev;
hipMemGetAllocationGranularity(&granularity, &prop, hipMemAllocationGranularityMinimum);
size_t padded_size = ROUND_UP(size, granularity);
hipMemCreate(&allocHandle, padded_size, &prop, 0);

hipMemAddressReserve(&ptr, padded_size, 0, 0, 0);
hipMemMap(ptr, padded_size, 0, allocHandle, 0);

hipMemAccessDesc accessDesc = {};
accessDesc.location.type = hipMemLocationTypeDevice;
accessDesc.location.id = currentDev;
accessDesc.flags = hipMemAccessFlagsProtReadWrite;
hipMemSetAccess(ptr, padded_size, &accessDesc, 1);
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipMemAddressReserve(...)` | Reserves a virtual address range with specified alignment and optional starting address |
| `hipMemAddressFree(...)` | Frees an address range reservation made via `hipMemAddressReserve` |
| `hipMemCreate(...)` | Creates a memory handle for an allocation described by given properties and size |
| `hipMemRelease(...)` | Releases a previously created memory handle |
| `hipMemMap(...)` | Maps an allocation handle onto a reserved virtual address range |
| `hipMemUnmap(...)` | Unmaps memory over a given address range |
| `hipMemSetAccess(...)` | Sets access flags for each location in a descriptor over a given virtual address range |
| `hipMemGetAccess(...)` | Gets the access flags set for a given location and pointer |
| `hipMemExportToShareableHandle(...)` | Exports an allocation to a requested shareable handle type (for IPC) |
| `hipMemImportFromShareableHandle(...)` | Imports an allocation from a shareable handle type |
| `hipMemGetAllocationPropertiesFromHandle(...)` | Retrieves the property structure of a given allocation handle |
| `hipMemRetainAllocationHandle(...)` | Returns the allocation handle of the backing memory given an address |
| `hipMemGetAllocationGranularity(...)` | Calculates the minimal or recommended allocation granularity |
| `hipMemMapArrayAsync(...)` | Maps or unmaps subregions of sparse HIP arrays/mipmapped arrays |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Implemented on Linux; under development on Windows.
- Corrected from the official docs: the page writes `hipMemAccessFlagsProtReadwrite` in this step, but the enum in the header is `hipMemAccessFlagsProtReadWrite`. Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h
- Mapped memory is not accessible until `hipMemSetAccess` is called. Sizes must be a multiple of the allocation granularity; otherwise `hipMemCreate` returns `hipErrorOutOfMemory` even when enough physical memory is free.
- Check `hipDeviceAttributeVirtualMemoryManagementSupported` first.
- HIP 7.17.0 (ROCm Core SDK 10.2.0): `hipMemGetAllocationPropertiesFromHandle` reports `hipMemLocationTypeHost` for host-backed allocations imported through `hipMemImportFromShareableHandle` (previously always device memory) and the owning device for device-backed ones; `hipMemGetHandleForAddressRange` accepts `hipMemRangeFlagDmaBufMappingTypePcie`, matching CUDA.
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- Host-NUMA allocations (listed in the HIP changelog for both 7.15.0 and 7.16.0; the header comment of `hipMemCreate` still mentions only device and host locations): `hipMemCreate` and the rest of the VMM lifecycle (create, reserve, map, set access, teardown) accept `hipMemLocationTypeHostNuma` (= 3; `id` is the host NUMA node id) and `hipMemLocationTypeHostNumaCurrent` (= 4; the host NUMA node closest to the current thread's CPU, `id` ignored) in `hipMemLocation`. They allocate pinned memory backed by real host memory on the chosen NUMA node instead of a GPU-pool substitute, on Linux systems with NUMA-capable, VMM-capable GPUs; the stated use case includes collective-communication libraries such as RCCL
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/memory_management/virtual_memory.html

## Related

- [unified-memory.md](./unified-memory.md)
- [stream-ordered-allocator.md](./stream-ordered-allocator.md)
- [multi-device-peer-to-peer.md](./multi-device-peer-to-peer.md)
