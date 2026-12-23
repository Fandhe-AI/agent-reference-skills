# Occupancy Tuning

Use `hipOccupancyMaxPotentialBlockSize` to have the runtime suggest a block size for a kernel, and `hipOccupancyMaxActiveBlocksPerMultiprocessor` to compare the resulting theoretical occupancy against a manually-chosen block size.

The kernel and the occupancy calculation:

```cpp
/// \brief Performs pair-wise multiplication of two vectors and stores the
/// result into a third vector
__global__ void pairwise_product_kernel(float *C, const float *A,
                                        const float *B,
                                        const unsigned int size) {
  const unsigned int global_thread_idx = blockDim.x * blockIdx.x + threadIdx.x;

  if (global_thread_idx < size) {
    C[global_thread_idx] = A[global_thread_idx] * B[global_thread_idx];
  }
}
```

```cpp
/// \brief Host function to calculate and print occupancy based on a given
/// block size and kernel function
void print_occupancy(const int block_size) {
  hipDeviceProp_t dev_prop;
  HIP_CHECK(hipGetDeviceProperties(&dev_prop, 0));

  if (dev_prop.maxThreadsPerMultiProcessor) {
    // Calculate Occupancy
    int num_blocks = 0;
    HIP_CHECK(hipOccupancyMaxActiveBlocksPerMultiprocessor(
        &num_blocks, pairwise_product_kernel, block_size, 0));
    std::cout << "Theoretical Occupancy is "
              << double_precision(static_cast<double>(num_blocks) * block_size /
                                      dev_prop.maxThreadsPerMultiProcessor *
                                      100,
                                  3)
              << "%" << std::endl;
  }
}
```

Asking for a block size and launching with it, from `deploy_kernel_automatic_parameters`:

```cpp
  int min_grid_size = 0;
  int block_size = 0;
  HIP_CHECK(hipOccupancyMaxPotentialBlockSize(&min_grid_size, &block_size,
                                              pairwise_product_kernel, 0, 0));
  std::cout << "\nAutomatic Configuation based on "
               "hipOccupancyMaxPotentialBlockSize \n";
  std::cout << "Suggested Block Size is " << block_size
            << ", Minimum Grid Size is " << min_grid_size << std::endl;

  // Round up the blocks in case size is not evenly divisible
  const unsigned int grid_size = (size + (block_size - 1)) / block_size;

  // Record the start event
  HIP_CHECK(hipEventRecord(start, nullptr));

  // Launch the kernel
  pairwise_product_kernel<<<dim3(grid_size), dim3(block_size), 0,
                            hipStreamDefault>>>(d_C, d_A, d_B, size);
```

## Notes

- The excerpts are verbatim. They leave out the includes, input setup, and result validation of the full file, and `HIP_CHECK` and `double_precision` come from the repository's `Common/` directory, so they do not compile on their own.
- `hipOccupancyMaxPotentialBlockSize` returns the block size for the maximum potential occupancy and the minimum grid size for it. The last two arguments are the dynamic shared memory per block and an upper limit for the block size (0 means no limit).
- The full sample times the kernel with a manual block size of 32 and with the suggested size.
- `hipDeviceGetAttribute` with `hipDeviceAttributeMaxThreadsPerMultiProcessor` returns the same limit: in therock-10.2 both calls take it from the same device information (`maxThreadsPerCU_`). The header still carries a `@bug` entry saying that HIP-Clang always returns 0 for `maxThreadsPerMultiProcessor`; the implementation has no such fixed 0, and the log output in the HIP documentation shows 2560. Keep the `if (dev_prop.maxThreadsPerMultiProcessor)` check, because the value is a divisor.
- This is the HIP API for AMD GPUs, not the CUDA API of the same shape; the CUDA equivalent (`cudaOccupancyMaxPotentialBlockSize`) has no dedicated samples page in the nvidia-cuda skill.
- Source: <https://github.com/ROCm/rocm-examples/blob/therock-10.2/HIP-Basic/occupancy/main.hip> (MIT License)
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/include/hip/hip_runtime_api.h>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/hip/docs/how-to/logging.rst>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/src/hip_device.cpp>
- Source: <https://github.com/ROCm/rocm-systems/blob/therock-10.2/projects/clr/hipamd/src/hip_device_runtime.cpp>
