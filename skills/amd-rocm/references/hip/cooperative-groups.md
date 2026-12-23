# Cooperative Groups

C++ types and functions that let kernels express and synchronize thread groups explicitly (sub-warp tiles up to whole-grid and multi-device groups) instead of relying only on implicit block/warp scope.

## Signature / Usage

Snippet taken from https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/cooperative_groups/main.hip (abridged to the group construction). The comment about 16 threads refers to the official sample, which instantiates the kernel with `PartitionSize` 16.

```cpp
#include <hip/hip_cooperative_groups.h>
#include <hip/hip_runtime.h>

using namespace cooperative_groups;

template <unsigned int PartitionSize>
__global__ void vector_reduce_kernel(const unsigned int *d_vector,
                                     unsigned int *d_block_reduced_vector,
                                     unsigned int *d_partition_reduced_vector) {
  // threadBlockGroup consists of all threads in the block
  thread_block thread_block_group = this_thread_block();

  // Every custom_partition group consists of 16 threads
  thread_block_tile<PartitionSize> custom_partition =
      tiled_partition<PartitionSize>(thread_block_group);
}
```

## Options / Props

| Type / Function | Description |
| --- | --- |
| `thread_group` | Base type of all cooperative group types, holding group type and size |
| `thread_block` | Group of threads within the same launching work-group (block) |
| `grid_group` | Group spanning all work-groups in a single-device kernel launch (requires `hipLaunchCooperativeKernel`) |
| `multi_grid_group` | Group spanning work-groups across multiple devices (requires `hipLaunchCooperativeKernelMultiDevice`). The official docs mark multi-grid as deprecated since ROCm 5.0 |
| `thread_block_tile<N>` | Statically sized tile for sub-wavefront operations; `N` must be a power of 2 and not larger than the wavefront size |
| `coalesced_group` | Groups all currently active (converged) lanes into a new group |
| `this_thread_block()` / `this_grid()` / `this_multi_grid()` | Constructs the corresponding cooperative group handle |
| `cluster_group` / `this_cluster()` | Group of thread blocks (up to 15) that execute together on the device |
| `coalesced_threads()` | Constructs a `coalesced_group` from currently active lanes |
| `tiled_partition<N>(g)` | Partitions a parent group into row-major tiles of size `N` |
| `binary_partition(g, pred)` | Splits a `coalesced_group` or `thread_block_tile` into two subgroups by a boolean predicate |
| `sync(g)` / `g.sync()` | Blocks all threads in the group at a synchronization point |
| `g.barrier_arrive()` / `g.barrier_wait(std::move(token))` | Split barrier on `thread_block`, `grid_group`, and `cluster_group`: work that does not depend on other threads can run between the two calls. Read other threads' results only after `barrier_wait` |
| `thread_rank(g)` | Returns the calling thread's rank within `[0, num_threads())` |
| `group_size(g)` | Returns the total number of threads in the group |
| `is_valid(g)` | Validates group construction constraints |
| `inclusive_scan(group, val, op)` / `inclusive_scan(group, val)` | Inclusive scan over a `coalesced_group` or `thread_block_tile` with an optional binary operator (default is summation); defined in `cooperative_groups/hip_scan.h`; each thread contributes its own `val`; all threads of the group are expected to participate (behaviour is undefined if a thread does not participate) (added in ROCm 10.0.0, CUDA parity) |
| `exclusive_scan(group, val, op)` / `exclusive_scan(group, val)` | Exclusive scan, same parameters and participation requirement as `inclusive_scan`; the value returned for the first active lane is platform-dependent (on AMD the identity of the operation, for example 0 for `plus`) |
| `hipLaunchCooperativeKernel(...)` | Launches a kernel enabling grid-wide cooperation/synchronization on one device |
| `hipLaunchCooperativeKernelMultiDevice(...)` | Launches a cooperative kernel spanning multiple devices |
| `hipModuleLaunchCooperativeKernel(...)` | Module-API variant of a cooperative kernel launch |

## Notes

- This is the AMD HIP API (`hip*` prefix), not the CUDA runtime API (`cuda*` prefix). HIP and CUDA are source-portable but not source-identical; see `porting-cuda-to-hip.md` and `hipify.md`. CUDA equivalents are covered by the separate `nvidia-cuda` skill.
- The official docs phrase the scan participation requirement as "each thread contributing the same per-thread value"; `val` is the calling thread's own input.
- HIP 7.17.0 (ROCm Core SDK 10.2.0) fixed `cooperative_groups::exclusive_scan` with element type `bool` (identity value for the first active lane; no unintended `bool` to `int` conversion).
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html
- Grid- and multi-grid-level groups require launching via the cooperative-launch functions, not the `<<<>>>` syntax.
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_runtime_api/cooperative_groups.html
- Source: https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/reference/hip_runtime_api/modules/cooperative_groups_reference.html

## Related

- [cpp-language-extensions.md](./cpp-language-extensions.md)
- [execution-control-launch.md](./execution-control-launch.md)
- [multi-device-peer-to-peer.md](./multi-device-peer-to-peer.md)
