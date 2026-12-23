# Deprecated APIs

HIP APIs flagged for deprecation because they can produce errors or unexpected results, along with their recommended replacements.

## Signature / Usage

```cpp
HIP_DEPRECATED("use hipHostMalloc instead")
hipError_t hipMallocHost(void** ptr, size_t size);
HIP_DEPRECATED("use hipHostMalloc instead")
hipError_t hipMemAllocHost(void** ptr, size_t size);
hipError_t hipHostAlloc(void** ptr, size_t size, unsigned int flags);
```

## Options / Props

| Deprecated since | Function(s) | Replacement / reason |
| --- | --- | --- |
| ROCm 1.9.0 | `hipCtxCreate()`, `hipCtxDestroy()`, `hipCtxSetCurrent()`, and 18 other context-management functions | Use `hipSetDevice()` and stream-based APIs instead |
| ROCm 3.0.0 | `hipProfilerStart()`, `hipProfilerStop()` | Use `roctracer` or `rocTX` for profiling |
| ROCm 3.1.0 | `hipMallocHost()`, `hipMemAllocHost()` | Replaced by `hipHostAlloc()` (docs); the header deprecation message names `hipHostMalloc()` |
| ROCm 3.8.0 | `hipBindTexture()`, `hipBindTexture2D()`, `hipBindTextureToArray()`, `hipMemcpyToArray()`, `hipMemcpyFromArray()`, `hipUnbindTexture()`, `hipGetTextureAlignmentOffset()` | The official list names no replacement. For the texture functions, see the texture object APIs in `texture-surface.md` |
| ROCm 4.3.0 | 14 texture-reference functions, e.g. `hipTexRefGetAddress()`, `hipTexRefSetAddress2D()`, `hipTexRefSetBorderColor()` | Superseded by texture object APIs |
| ROCm 5.3.0 | 10 texture-reference functions, e.g. `hipGetTextureReference()`, `hipTexRefSetAddressMode()`, `hipTexRefSetArray()`, `hipTexRefSetFormat()` | Superseded by texture object APIs |
| ROCm 5.7.0 | `hipBindTextureToMipmappedArray()` | Superseded by texture object APIs |
| ROCm 6.1.0 | `hipTexRefGetBorderColor()`, `hipTexRefGetArray()` | Superseded by texture object APIs |

## Notes

- The official deprecated API list for HIP 7.17.0 ends at ROCm 6.1.0. Behavior, signature, struct, and error-code changes that came with HIP 7.0 (for example `hipGetLastError` semantics with `hipExtGetLastError` for the prior behavior, `hipRTC` symbols removed from the HIP runtime library so applications must link `hipRTC` explicitly, `HIP_MEMSET_NODE_PARAMS` removed in favor of `hipMemsetParams`) are documented on the separate "HIP API 7.0 changes" page (`hip-7-changes`)
- `hipHccModuleLaunchKernel()` is not on the official list but is marked `HIP_DEPRECATED("use hipExtModuleLaunchKernel instead")` in `hip_ext.h`.
- Texture-reference (`hipTexRef*`) APIs are broadly superseded by the texture object API; prefer `hipCreateTextureObject` (see `texture-surface.md`) in new code.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/deprecated_api_list.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h and https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_ext.h
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/hip-7-changes.html

## Related

- [texture-surface.md](./texture-surface.md)
- [module-context-management.md](./module-context-management.md)
- [error-handling.md](./error-handling.md)
