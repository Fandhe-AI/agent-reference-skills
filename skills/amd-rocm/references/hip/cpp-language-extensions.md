# C++ Language Extensions

HIP extends C++ with GPU-specific built-in variables, function/memory-space qualifiers, vector types, warp intrinsics, and atomics for device code.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/extern_shared_memory.hip

```cpp
extern __shared__ int shared_array[];
__global__ void kernel()
{
    // initialize shared memory
    shared_array[threadIdx.x] = threadIdx.x;
    // use shared memory - synchronize to make sure, that all threads of the
    // block see all changes to shared memory
    __syncthreads();
}
```

## Options / Props

| Category | Members |
| --- | --- |
| Built-in index variables | `threadIdx`, `blockIdx`, `blockDim`, `gridDim`, `warpSize` (64 on gfx9, 32 on gfx10 and later) |
| Function qualifiers | `__host__`, `__device__`, `__global__`, `__noinline__`, `__forceinline__`, `__launch_bounds__` |
| Memory space qualifiers | `__device__`, `__constant__`, `__shared__`, `__managed__`, `__restrict__` |
| Vector types | `char`/`uchar`/`short`/`ushort`/`int`/`uint`/`long`/`ulong`/`longlong`/`ulonglong`/`float`/`double`, 1-4 component variants (e.g. `float3`); construct via `make_<type>()`, access via `.x/.y/.z/.w` |
| Warp vote/ballot | `__any()`, `__all()`, `__ballot()`, `__activemask()` |
| Warp shuffle | `__shfl()`, `__shfl_up()`, `__shfl_down()`, `__shfl_xor()` |
| Warp reduce/match | `__reduce_add_sync()`, `__reduce_min_sync()`, `__reduce_max_sync()`, `__reduce_and_sync()`, `__reduce_or_sync()`, `__reduce_xor_sync()`, `__match_any()`, `__match_all()` |
| Atomics | `atomicAdd`, `atomicSub`, `atomicMin`, `atomicMax`, `atomicExch`, `atomicCAS`, `atomicAnd`, `atomicOr`, `atomicXor`, `atomicInc`, `atomicDec` (the `_system` suffix selects system scope, except for `atomicInc` and `atomicDec`); `unsafeAtomicAdd`, `safeAtomicAdd` for floating point |
| Synchronization | `__syncthreads()` (block barrier), `__syncthreads_count()` / `__syncthreads_and()` / `__syncthreads_or()` (predicate forms), `__threadfence_block()`, `__threadfence()`, `__threadfence_system()` |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- Do not hardcode the warp size: use `warpSize` in device code, and query the device properties (`hipDeviceProp_t::warpSize` or `hipDeviceAttributeWarpSize`) in host code.
- Warp masks are 64-bit. The `_sync` variants of the warp vote, ballot, match, and shuffle functions were introduced as a preview in ROCm 6.2 and are enabled by default since ROCm 7.0, unless `HIP_DISABLE_WARP_SYNC_BUILTINS` is defined.
- Corrected from the official docs: the guide lists `atomicInc` and `atomicDec` with only an address argument; `amd_hip_atomic.h` declares `atomicInc(unsigned int* address, unsigned int val)` and `atomicDec(unsigned int* address, unsigned int val)`. The guide also says that all listed functions have a `_system` version, but the header declares none for these two.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_cpp_language_extensions.html
- Source: https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/include/hip/amd_detail/amd_hip_atomic.h

## Related

- [kernel-language-cpp-support.md](./kernel-language-cpp-support.md)
- [cooperative-groups.md](./cooperative-groups.md)
- [programming-model.md](./programming-model.md)
