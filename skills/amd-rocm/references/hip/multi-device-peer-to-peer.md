# Multi-Device and Peer-to-Peer Access

Functions to query and enable direct memory access between GPUs, and to copy memory between peer devices without staging through the host.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/p2p_memory_access.hip (`HIP_CHECK` is the error-check macro defined there; abridged)

```cpp
// Enable peer access to the memory (allocated and future) on the peer device.
// Ensure the device is active before enabling peer access.
HIP_CHECK(hipSetDevice(deviceId0));
HIP_CHECK(hipDeviceEnablePeerAccess(deviceId1, 0));

HIP_CHECK(hipSetDevice(deviceId1));
HIP_CHECK(hipDeviceEnablePeerAccess(deviceId0, 0));
// Use peer-to-peer access
HIP_CHECK(hipSetDevice(deviceId0));

// Now device 0 can access memory allocated on device 1
HIP_CHECK(hipMemcpy(deviceData0, deviceData1, size, hipMemcpyDeviceToDevice));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipDeviceCanAccessPeer(int* canAccessPeer, int deviceId, int peerDeviceId)` | Returns whether `deviceId` can directly access `peerDeviceId`'s memory (`0` if `deviceId == peerDeviceId`, since a device is not a peer of itself) |
| `hipDeviceEnablePeerAccess(int peerDeviceId, unsigned int flags)` | Enables direct access from the current device to a peer device (`flags` must be `0`; returns `hipErrorPeerAccessAlreadyEnabled` if already enabled); on success, all of the peer's memory allocations map into the current device's address space |
| `hipDeviceDisablePeerAccess(int peerDeviceId)` | Disables previously enabled peer access; returns `hipErrorPeerAccessNotEnabled` if access was not enabled |
| `hipMemcpyPeer(void* dst, int dstDevice, const void* src, int srcDevice, size_t sizeBytes)` | Synchronous copy between two peer-accessible devices |
| `hipMemcpyPeerAsync(void* dst, int dstDevice, const void* src, int srcDevice, size_t sizeBytes, hipStream_t stream)` | Asynchronous peer-to-peer copy on a stream |
| `hipExtGetLinkTypeAndHopCount(...)` | Queries the interconnect link type and hop count between two devices (see `device-management.md`) |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Without peer access, `hipMemcpy` between devices still works but goes through a staging buffer in host memory. Check `hipDeviceCanAccessPeer` before enabling peer access.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/multi_device.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/peer_to_peer_device_memory_access.html

## Related

- [device-management.md](./device-management.md)
- [cooperative-groups.md](./cooperative-groups.md)
- [virtual-memory.md](./virtual-memory.md)
