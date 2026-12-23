# Execution Control and Kernel Launch

Functions for launching kernels (beyond the `<<<>>>` syntax) and querying/setting per-function launch attributes.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/load_module.cpp

```cpp
// Create buffer for kernel arguments
std::vector<void*> argBuffer{reinterpret_cast<void*>(d_A), reinterpret_cast<void*>(d_B)};
std::size_t arg_size_bytes = argBuffer.size() * sizeof(void*);

// Create configuration passed to the kernel as arguments
void* config[] = {HIP_LAUNCH_PARAM_BUFFER_POINTER, argBuffer.data(),
                  HIP_LAUNCH_PARAM_BUFFER_SIZE, &arg_size_bytes,
                  HIP_LAUNCH_PARAM_END};

int threads_per_block = 128;
int blocks = (elements + threads_per_block - 1) / threads_per_block;

// Actually launch kernel
HIP_CHECK(hipModuleLaunchKernel(Function, blocks, 1, 1, threads_per_block, 1, 1, 0, 0, NULL, config));
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipLaunchKernelEx` | Launches a kernel using a specified launch configuration structure; forwards kernel arguments variadically |
| `hipExtLaunchKernel` | Launches a kernel from a function pointer, with arguments and shared memory, on a stream |
| `hipExtLaunchKernelGGL` | Templated launcher accepting grid/block dimensions, shared memory, stream, and variadic kernel arguments |
| `hipExtLaunchMultiKernelMultiDevice` | Launches kernels across multiple devices, guaranteeing all listed kernels dispatch on their respective streams before any other enqueued work runs |
| `hipModuleLaunchKernel` | Standard driver-API kernel launch with explicit grid/block dimensions and parameter array |
| `hipExtModuleLaunchKernel` | Driver-API launch with explicit grid/block/shared-memory and optional event-based timing |
| `hipHccModuleLaunchKernel` | Deprecated in the header; use `hipExtModuleLaunchKernel` |
| `hipLaunchKernelExC` | Like `hipLaunchKernelEx` but accepts a generic function pointer |
| `hipDrvLaunchKernelEx` | Driver-API launcher using HIP function objects with a configuration structure |
| `hipFuncSetAttribute` / `hipFuncGetAttribute` / `hipFuncGetAttributes` | Set/query function-level launch attributes |
| `hipFuncSetCacheConfig` / `hipFuncSetSharedMemConfig` | Configure per-function cache/shared-memory behavior |
| `hipKernelSetAttribute` / `hipKernelGetFunction` | Manage kernel-specific settings and retrieve a function handle |
| `hipKernelSetAttributeForDevice` | Sets a device-wide attribute for a kernel on a specific device (HIP 7.17.0) |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Prefer `hipExtModuleLaunchKernel` over `hipHccModuleLaunchKernel`, which `hip_ext.h` marks as deprecated.
- `hipKernelSetAttributeForDevice` is new in HIP 7.17.0 (ROCm Core SDK 10.2.0); `hipLaunchKernel` now validates kernel handles and returns an error for invalid or unloaded handles instead of crashing.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/execution_control.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_ext.h
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html

## Related

- [module-context-management.md](./module-context-management.md)
- [occupancy.md](./occupancy.md)
- [programming-model.md](./programming-model.md)
