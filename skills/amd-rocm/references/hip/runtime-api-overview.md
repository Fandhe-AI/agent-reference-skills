# Runtime API Overview

The HIP runtime API groups functionality into modules covering initialization, device/context/module management, memory, streams, events, execution control, and interop, exposed through the `hip*` C API.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/host_code_feature_identification.hip

```cpp
int deviceCount;
HIP_CHECK(hipGetDeviceCount(&deviceCount));

int device = 0; // Query first available GPU. Can be replaced with any
                // integer up to, not including, deviceCount
hipDeviceProp_t deviceProp;
HIP_CHECK(hipGetDeviceProperties(&deviceProp, device));
```

## Options / Props

| Module group | Covers |
| --- | --- |
| Initialization and version | `hipInit`, driver/runtime version queries |
| Device management | Device selection, properties, attributes, limits |
| Error handling | Error codes and string conversion |
| Stream management | Asynchronous command queues |
| Event management | Timing and cross-stream synchronization markers |
| Execution control | Kernel launch, occupancy, launch bounds |
| Memory management | Host/device/unified/virtual memory, stream-ordered allocator |
| Module and context management | Loading compiled code objects, context stack |
| Execution context management | Green contexts (`hipGreenCtx*`) (see `execution-context.md`) |
| Graph management | Recording and replaying operation DAGs |
| Peer-to-peer / multi-device | Cross-GPU memory access |
| Interop | External resource, OpenGL, graphics interoperability |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api_reference.html

## Related

- [initialization-version.md](./initialization-version.md)
- [device-management.md](./device-management.md)
- [error-handling.md](./error-handling.md)
