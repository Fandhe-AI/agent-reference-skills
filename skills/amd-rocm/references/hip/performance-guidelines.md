# Performance Guidelines

Guidance for tuning HIP kernel occupancy, memory coalescing, control-flow divergence, and asynchronous stream overlap.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/tools/example_codes/launch_bounds.hip

```cpp
__global__
__launch_bounds__(512, 4) // This kernel requires at most 512 threads per block and at least 4 warps per execution unit.
void example_kernel(float * const a, const unsigned int N)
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

| Guideline | Recommendation |
| --- | --- |
| Occupancy | Reduce per-thread register usage and per-block shared memory to allow more resident warps/blocks per compute unit |
| Block size | Use a multiple of the warp size (64 on AMD Instinct/CDNA, 32 on Radeon/RDNA); 128-256 threads/block typically gives good occupancy |
| Launch bounds | `__launch_bounds__(MAX_THREADS_PER_BLOCK, MIN_WARPS_PER_EXECUTION_UNIT)` guides register allocation; launching with a larger block returns an error |
| Memory coalescing | Have consecutive threads in a warp access consecutive addresses; use naturally aligned types (`float2`, `float4`); pad 2D arrays to warp-size row alignment |
| Control-flow divergence | Keep warp-uniform branches; the hardware serializes both sides of a divergent branch, wasting cycles; use predication when divergence is unavoidable |
| Asynchronous streams | Use multiple streams to overlap kernel execution with memory transfers; synchronize only where a true data dependency exists |
| Profiling | `rocprofv3` (command-line kernel/bandwidth profiling), ROCprof Compute Viewer (GUI counter analysis), AMD SMI (GPU utilization/thermal monitoring) |

## Notes

- Profile with `rocprofv3` before optimizing occupancy to identify the actual limiting resource (registers, LDS, or block count).
- Corrected from the official docs: a comment in the performance guidelines describes the second `__launch_bounds__` argument as blocks per CU; the C++ language extensions page and `launch_bounds.hip` define it as the minimum warps per execution unit.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/performance_guidelines.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_cpp_language_extensions.html

## Related

- [hardware-implementation.md](./hardware-implementation.md)
- [occupancy.md](./occupancy.md)
- [asynchronous-execution.md](./asynchronous-execution.md)
