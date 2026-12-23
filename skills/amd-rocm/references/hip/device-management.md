# Device Management

Functions to select the current device per thread, query device properties/attributes/limits, reset device state, and configure device memory pools.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/device_enumeration.cpp (`HIP_CHECK` is the error-check macro defined there; abridged)

```cpp
int deviceCount;
HIP_CHECK(hipGetDeviceCount(&deviceCount));
std::cout << "Number of devices: " << deviceCount << std::endl;

for (int deviceId = 0; deviceId < deviceCount; ++deviceId)
{
    hipDeviceProp_t deviceProp;
    HIP_CHECK(hipGetDeviceProperties(&deviceProp, deviceId));
    std::cout << "Device " << deviceId << std::endl << " Properties:" << std::endl;
    std::cout << "  Name: " << deviceProp.name << std::endl;
}
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipGetDeviceCount(int* count)` | Returns the number of compute-capable devices |
| `hipSetDevice(int deviceId)` | Sets the default device for subsequent HIP API calls from this thread; `deviceId` must be in `[0, hipGetDeviceCount()-1]` |
| `hipGetDevice(int* deviceId)` | Returns the current default device for this thread |
| `hipDeviceSynchronize()` | Blocks the host thread until all commands on the current device complete |
| `hipDeviceReset()` | Discards device state, deleting all associated streams, memory allocations, and events |
| `hipGetDeviceProperties(hipDeviceProp_t* prop, int deviceId)` | Populates a struct with device properties (the header lists a bug that HIP-Clang always returns 0 for `maxThreadsPerMultiProcessor`, `regsPerBlock`, and `l2CacheSize`, but the implementation fills them; see Notes) |
| `hipDeviceGetAttribute(int* pi, hipDeviceAttribute_t attr, int deviceId)` | Queries a single device attribute |
| `hipChooseDevice(int* device, const hipDeviceProp_t* prop)` | Selects a device matching the given property criteria |
| `hipDeviceGetDefaultMemPool` / `hipDeviceSetMemPool` | Get/set the device's default memory pool (Beta); used with `hipMallocAsync` |
| `hipDeviceSetCacheConfig` / `hipDeviceGetCacheConfig` | Cache configuration hints (not supported on AMD hardware) |
| `hipDeviceGetLimit` / `hipDeviceSetLimit` | Query/set resource limits such as stack size and heap allocation |
| `hipExtGetLinkTypeAndHopCount(int device1, int device2, uint32_t* linktype, uint32_t* hopcount)` | Queries link type and hop count between two devices |
| `hipDeviceGetLuid(char* luid, unsigned int* deviceNodeMask, hipDevice_t device)` | Returns an 8-byte locally unique identifier (LUID) and device node mask that allow the device to be matched with graphics APIs; the LUID is only valid on Windows, other platforms return `hipErrorNotSupported` and leave the outputs unmodified |
| `hipInitDevice(int device, unsigned int deviceFlags, unsigned int flags)` | Initializes runtime state for the device without making it current for the calling thread (unlike `hipSetDevice`); `flags` must be 0 or `hipInitDeviceFlagsAreValid`, and `deviceFlags` (same values as `hipSetDeviceFlags`) is applied only with `hipInitDeviceFlagsAreValid` |

## Notes

- `hipDeviceGetLuid` and `hipInitDevice` are new in HIP 7.16.0 (ROCm Core SDK 10.1.0); the device attribute `hipDeviceAttributeHostAllocDmaBufSupported` (device supports host-allocated DMABuf buffer sharing) is now supported
- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- IPC functions for sharing memory handles/events across processes (`hipIpc*`) are also part of this module.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/device_management.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h
- The `@bug` entries of `hipGetDeviceProperties` in the header do not match the therock-10.2 implementation, which sets `maxThreadsPerMultiProcessor`, `regsPerBlock`, and `l2CacheSize` from the device information (`maxThreadsPerCU_`, `availableRegistersPerCU_`, `l2CacheSize_`). `hipDeviceGetAttribute` reads the same values. Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/src/hip_device.cpp and https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/src/hip_device_runtime.cpp

## Related

- [device-properties-cdna.md](./device-properties-cdna.md)
- [initialization-version.md](./initialization-version.md)
- [multi-device-peer-to-peer.md](./multi-device-peer-to-peer.md)
- [stream-ordered-allocator.md](./stream-ordered-allocator.md)
