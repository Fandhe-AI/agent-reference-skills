# Cooperative Groups Reduction

Use `cooperative_groups::thread_block` and `tiled_partition<>()` to express a reduction generically over a whole block or over sub-block tiles, without hard-coding warp-level shuffles.

The reduction helper and the kernel:

```cpp
/// \brief Summation of `unsigned int val`'s in `thread_group g` using shared
/// memory `x`
__device__ unsigned int reduce_sum(thread_group g, unsigned int *x,
                                   unsigned int val) {
  // Rank of this thread in the group
  const unsigned int group_thread_id = g.thread_rank();

  // We start with half the group size as active threads
  // Every iteration the number of active threads halves, until we processed all
  // values
  for (unsigned int i = g.size() / 2; i > 0; i /= 2) {
    // Store value for this thread in a shared, temporary array
    x[group_thread_id] = val;

    // Synchronize all threads in the group
    g.sync();

    // If our thread is still active, sum with its counterpart in the other half
    if (group_thread_id < i) {
      val += x[group_thread_id + i];
    }

    // Synchronize all threads in the group
    g.sync();
  }

  // Only the first thread returns a valid value
  if (g.thread_rank() == 0)
    return val;
  else
    return 0;
}
```

```cpp
/// \brief A vector reduction kernel showcasing the use of cooperative groups.
/// - First we showcase the use of threadBlockGroup.
/// - Second we showcase the use of `tiled_partition<>()`.
/// \param partition_size The number of elements in a cooperative group's
/// tiled_partition.
template <unsigned int PartitionSize>
__global__ void vector_reduce_kernel(const unsigned int *d_vector,
                                     unsigned int *d_block_reduced_vector,
                                     unsigned int *d_partition_reduced_vector) {
  // threadBlockGroup consists of all threads in the block
  thread_block thread_block_group = this_thread_block();

  // Workspace array in shared memory required for reduction
  __shared__ unsigned int workspace[2048];

  unsigned int output;

  // Input to reduce
  const unsigned int input = d_vector[thread_block_group.thread_rank()];

  // Perform reduction
  output = reduce_sum(thread_block_group, workspace, input);

  // Only the first thread returns a valid value
  if (thread_block_group.thread_rank() == 0) {
    d_block_reduced_vector[0] = output;
  }

  // Every custom_partition group consists of 16 threads
  thread_block_tile<PartitionSize> custom_partition =
      tiled_partition<PartitionSize>(thread_block_group);

  // To make sure every partition has its own piece of shared memory it can work
  // with
  const unsigned int group_offset =
      thread_block_group.thread_rank() - custom_partition.thread_rank();

  // Perform reduction
  output = reduce_sum(custom_partition, &workspace[group_offset], input);

  // Only the first thread in each partition returns a valid value
  if (custom_partition.thread_rank() == 0) {
    const unsigned int partition_id =
        thread_block_group.thread_rank() / PartitionSize;
    d_partition_reduced_vector[partition_id] = output;
  }
  return;
}
```

Launching the kernel from `main()`:

```cpp
  void *params[] = {&d_vector, &d_block_reduced, &d_partition_reduced};
  // Launching kernel from host.
  HIP_CHECK(hipLaunchCooperativeKernel(
      vector_reduce_kernel<partition_size>, dim3(num_blocks),
      dim3(threads_per_block), params, 0, hipStreamDefault));

  // Check if the kernel launch was successful.
  HIP_CHECK(hipGetLastError());
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` comes from the repository's `Common/` directory, so they do not compile on their own.
- `reduce_sum` takes the `thread_group` base type, so the same function serves the whole `thread_block` and a `tiled_partition<PartitionSize>` tile; `size()`, `thread_rank()`, and `sync()` refer to whichever group was passed.
- `reduce_sum` starts at `g.size() / 2` and halves each step, so it only adds every value when the group size is a power of two. The sample launches one 64-thread block with 16-thread tiles.
- The tile size of `tiled_partition` must be a power of two and not larger than the warp (wavefront) size.
- `workspace` holds 2048 elements and is indexed by thread rank; `group_offset` gives each tile its own part of it.
- On AMD platforms the full sample first checks `hipDeviceAttributeCooperativeLaunch` and exits if the device does not support it.
- This is the HIP API (`hip/hip_cooperative_groups.h`) for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent is covered by the separate nvidia-cuda skill's `cooperative-groups-reduction.md`.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/cooperative_groups/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/hip_runtime_api/cooperative_groups.rst>
