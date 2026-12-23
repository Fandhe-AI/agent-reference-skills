# Error Handling

Functions to retrieve, peek at, and translate HIP runtime error codes into human-readable strings.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/error_handling.hip (`HIP_CHECK` is the error-check macro defined there)

```cpp
// Launch add() kernel on GPU.
add<<<numOfBlocks, threadsPerBlock>>>(d_a, d_b, d_c, arraySize);
// Check the kernel launch
HIP_CHECK(hipGetLastError());
// Check for kernel execution error
HIP_CHECK(hipDeviceSynchronize());
```

## Options / Props

| Function | Description |
| --- | --- |
| `hipError_t hipGetLastError(void)` | Returns the last actual error from a runtime call on this thread and resets it to `hipSuccess`; since ROCm 7.0, `hipSuccess` and `hipErrorNotReady` do not overwrite a saved error |
| `hipError_t hipExtGetLastError(void)` | HIP-only function that keeps the pre-7.0 behavior of `hipGetLastError`: returns the result of the last call, even when that was `hipSuccess` |
| `hipError_t hipPeekAtLastError(void)` | Returns the last error without resetting the saved error code |
| `const char* hipGetErrorName(hipError_t hip_error)` | Converts an error code to its name string |
| `const char* hipGetErrorString(hipError_t hipError)` | Returns a descriptive message explaining the error |
| `hipError_t hipDrvGetErrorName(hipError_t hipError, const char** errorString)` | Driver-level error name retrieval via output parameter |
| `hipError_t hipDrvGetErrorString(hipError_t hipError, const char** errorString)` | Driver-level error message retrieval via output parameter |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Since exceptions are unavailable in device code (see `kernel-language-cpp-support.md`), host-side return-code checking is the primary error-handling mechanism.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/error_handling.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/hip-7-changes.html

## Related

- [debugging-logging.md](./debugging-logging.md)
- [deprecated-apis.md](./deprecated-apis.md)
