# Kernel Language C++ Support

Describes which C++ standard features are usable inside `__device__`/`__global__` code, and which are restricted or unsupported by the GPU execution model.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/calling_global_functions.hip

```cpp
// Rounds a value up to the next multiple.
// This function is available in host and device code.
__host__ __device__ constexpr int round_up_to_nearest_multiple(int number, int multiple)
{
    return (number + multiple - 1)/multiple;
}
__global__ void example_kernel(float * const a, const unsigned int N)
{
    // Initialize array.
    init_array(a, N);
    // Perform additional work:
    // - work with the array
    // - use the array in a different kernel
    // - ...
}
```

## Options / Props

| Feature | Device-code support |
| --- | --- |
| C++11 / C++14 / C++17 | Fully supported |
| C++20 | Most language features supported, with restrictions; coroutines not available |
| `constexpr` | Full support; implicitly `__host__ __device__` |
| Lambdas | Supported, implicitly `__host__ __device__`; capturing by reference across host/device execution contexts is undefined behavior |
| Virtual functions | Supported within a single execution context; calling across host/device boundary is undefined behavior |
| Classes | Supported, but memory-space qualifiers (`__host__`, `__device__`, `__managed__`, `__shared__`, `__constant__`) cannot be applied to member variables |
| Exceptions | Not available (no hardware support); device code must use return codes for error handling |
| Standard library | Severely limited; only `constexpr`-qualified functions are compiled for device by default. libhipcxx (3.0.2 in ROCm Core SDK 10.2.0) provides opt-in, heterogeneous Standard Library features (atomics, type traits, containers) usable in device code; see [libhipcxx](../rocm-stack/libhipcxx.md) |
| `std::function` | Not supported (polymorphic function wrapper) |

## Notes

- The official comment and function name in the example are misleading: `(number + multiple - 1)/multiple` returns the rounded-up quotient, not a multiple. The official example uses the result as the number of blocks.
- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/kernel_language_cpp_support.html
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html

## Related

- [cpp-language-extensions.md](./cpp-language-extensions.md)
- [error-handling.md](./error-handling.md)
